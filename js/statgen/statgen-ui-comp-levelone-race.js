import {StatGenUiRenderLevelOneEntityBase} from "./statgen-ui-comp-levelone-entitybase.js";

export class StatGenUiRenderLevelOneRace extends StatGenUiRenderLevelOneEntityBase {
	_title = "Species";
	_titleShort = "Species";
	_propIxEntity = "common_ixRace";
	_propIxAbilityScoreSet = "common_ixAbilityScoreSetRace";
	_propData = "_races";
	_propModalFilter = "_modalFilterRaces";
	_propIsPreview = "common_isPreviewRace";
	_propEntity = "race";
	_page = UrlUtil.PG_RACES;
	_propChoiceMetasFrom = "common_raceChoiceMetasFrom";
	_propChoiceWeighted = "common_raceChoiceMetasWeighted";

	render () {
		const out = super.render();

		const {stgTashasControls, dispTashas} = this._getPtsTashas();

		out.stgSel.vee.appends(stgTashasControls);

		out.dispTashas = dispTashas;

		return out;
	}

	_pb_getAbilityList () {
		return this._parent._pb_getRaceAbilityList();
	}

	_pb_getAbility () {
		return this._parent._pb_getRaceAbility();
	}

	_bindAdditionalHooks_hkIxEntity (hkIxEntity) {
		this._parent._addHookBase("common_isTashas", hkIxEntity);
		this._parent._addHookBase("common_isAllowTashasRules", hkIxEntity);
	}

	_bindAdditionalHooks_hkSetValuesSelAbilitySet (hkSetValuesSelAbilitySet) {
		this._parent._addHookBase("common_isTashas", hkSetValuesSelAbilitySet);
		this._parent._addHookBase("common_isAllowTashasRules", hkSetValuesSelAbilitySet);
	}

	_getHrPreviewMeta () {
		const out = super._getHrPreviewMeta();
		const {hkPreview} = out;
		this._parent._addHookBase("common_isShowTashasRules", hkPreview);
		this._parent._addHookBase("common_isAllowTashasRules", hkPreview);
		return out;
	}

	_getHkPreview ({hrPreview}) {
		return () => hrPreview.vee.toggle(this._parent._state[this._propIsPreview] && this._parent._state.common_isShowTashasRules && this._parent._state.common_isAllowTashasRules);
	}

	_getPtsTashas () {
		return {stgTashasControls: veT`<div class="ve-hidden"></div>`, dispTashas: veT`<div class="ve-hidden"></div>`};

	}
}
