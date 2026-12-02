import {StatGenUi} from "./statgen/statgen-ui.js";
import {VetoolsConfig} from "./utils-config/utils-config-config.js";
import {UtilsEntityBackground} from "./utils/utils-entity-background.js";
import {UtilsEntityRace} from "./utils/utils-entity-race.js";

class StatGenPage {
	constructor () {
		this._statGenUi = null;
		this._isIgnoreHashChanges = false;
	}

	async pInit () {
		await Promise.all([
			PrereleaseUtil.pInit(),
			BrewUtil2.pInit(),
		]);
		await ExcludeUtil.pInitialise();
		const [races, backgrounds, feats] = await Promise.all([
			await this._pLoadRaces(),
			await this._pLoadBackgrounds(),
			await this._pLoadFeats(),
		]);

		this._statGenUi = new StatGenUi({
			races,
			backgrounds,
			feats,
			tabMetasAdditional: this._getAdditionalTabMetas(),
		});
		await this._statGenUi.pInit();
		this._statGenUi.addHookActiveTag(() => this._setHashFromTab());
		const savedStateDebounced = MiscUtil.throttle(this._pDoSaveState.bind(this), 100);
		this._statGenUi.addHookAll("state", () => savedStateDebounced());

		window.addEventListener("hashchange", () => this._handleHashChange());
		const setStateFromHash = this._handleHashChange();

		if (!setStateFromHash) {
			const savedState = await StorageUtil.pGetForPage(StatGenPage._STORAGE_KEY_STATE);
			if (savedState != null) this._statGenUi.setStateFrom(savedState);
		}

		this._statGenUi.render(veEs(`#statgen-main`));

		window.dispatchEvent(new Event("toolsLoaded"));
	}

	_getAdditionalTabMetas () {
		return [
			new TabUiUtil.TabMeta({
				type: "buttons",
				buttons: [
					{
						html: `<span class="glyphicon glyphicon-download"></span>`,
						title: "Save to File",
						pFnClick: () => {
							DataUtil.userDownload("statgen", this._statGenUi.getSaveableState(), {fileType: "statgen"});
						},
					},
				],
			}),
			new TabUiUtil.TabMeta({
				type: "buttons",
				buttons: [
					{
						html: `<span class="glyphicon glyphicon-refresh"></span>`,
						title: "Reset All",
						type: "danger",
						pFnClick: async () => {
							if (!await InputUiUtil.pGetUserBoolean({
								title: "Reset All",
								htmlDescription: `<div>This will reset all inputs in all tabs.<br>Are you sure?</div>`,
							})) return;

							this._statGenUi.doResetAll();
						},
					},
				],
			}),
		];
	}

	async _pDoSaveState () {
		const statGenState = this._statGenUi.getSaveableState();
		await StorageUtil.pSetForPage(StatGenPage._STORAGE_KEY_STATE, statGenState);
	}

	async _pLoadRaces () {
		const cpyRaces = MiscUtil.copyFast(
			[
				...(await DataLoader.pCacheAndGetAllSite(UrlUtil.PG_RACES)),
			]
				.filter(it => {
					const hash = UrlUtil.URL_TO_HASH_BUILDER[UrlUtil.PG_RACES](it);
					return !ExcludeUtil.isExcluded(hash, "race", it.source);
				}),
		);

		const styleHint = VetoolsConfig.get("styleSwitcher", "style");
		cpyRaces.forEach(ent => UtilsEntityRace.mutMigrateForVersion(ent, {styleHint}));

		return cpyRaces;
	}

	async _pLoadBackgrounds () {
		const cpyBackgrounds = MiscUtil.copyFast(
			[
				...(await DataLoader.pCacheAndGetAllSite(UrlUtil.PG_BACKGROUNDS)),
			]
				.filter(it => {
					const hash = UrlUtil.URL_TO_HASH_BUILDER[UrlUtil.PG_BACKGROUNDS](it);
					return !ExcludeUtil.isExcluded(hash, "background", it.source);
				}),
		);

		const styleHint = VetoolsConfig.get("styleSwitcher", "style");
		cpyBackgrounds.forEach(ent => UtilsEntityBackground.mutMigrateForVersion(ent, {styleHint}));

		return cpyBackgrounds;
	}

	async _pLoadFeats () {
		return [
			...(await DataLoader.pCacheAndGetAllSite(UrlUtil.PG_FEATS)),
		]
			.filter(it => {
				const hash = UrlUtil.URL_TO_HASH_BUILDER[UrlUtil.PG_FEATS](it);
				return !ExcludeUtil.isExcluded(hash, "feat", it.source);
			});
	}

	_setTabFromHash (tabName) {
		this._isIgnoreHashChanges = true;
		const ixTab = this._statGenUi.MODES.indexOf(tabName);
		this._statGenUi.ixActiveTab = ~ixTab ? ixTab : 0;
		this._isIgnoreHashChanges = false;
	}

	_setHashFromTab () {
		this._isIgnoreHashChanges = true;
		window.location.hash = this._statGenUi.MODES[this._statGenUi.ixActiveTab];
		this._isIgnoreHashChanges = false;
	}

	_handleHashChange () {
		if (this._isIgnoreHashChanges) return false;

		const hash = (window.location.hash.slice(1) || "").trim();
		const [mode, state] = (hash.split(HASH_PART_SEP) || [""])
			// State part is case-sensitive
			.map((it, i) => i === 0 ? it.toLowerCase() : it);

		if (!this._statGenUi.MODES.includes(mode)) {
			this._doSilentHashChange(this._statGenUi.MODES[0]);
			window.history.replaceState(
				{},
				document.title,
				`${location.origin}${location.pathname}#${this._statGenUi.MODES[0]}`,
			);
			return this._handleHashChange();
		}

		this._setTabFromHash(mode);
		if (!state || !state.trim()) return false;

		this._doSilentHashChange(mode);

		return false; // Public preview does not import untrusted URL state.
	}

	_doSilentHashChange (mode) {
		window.history.replaceState(
			{},
			document.title,
			`${location.origin}${location.pathname}#${mode}`,
		);
	}
}
StatGenPage._STORAGE_KEY_STATE = "5rtool-srd-state-v1";

const statGenPage = new StatGenPage();
window.addEventListener("load", () => statGenPage.pInit());
globalThis.dbg_statGenPage = statGenPage;
