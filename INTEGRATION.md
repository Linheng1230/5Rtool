# 5Rtool × D&D character creator

Decision: separate applications, coordinated rules identities, direct navigation. Character creator remains the primary player entry; 5Rtool remains the reference and DM toolkit. Do not combine repositories, duplicate character state, or embed the whole app in an iframe.

## Responsibilities
- Character creator: character state, creation, level progression, character sheet, cloud sharing, GM roster.
- 5Rtool: source browsing, searchable rule references, bestiary, encounters, loot, DM tools.
- Shared contract: edition + entity type + source + native canonical name; map to existing creator stable IDs, not display labels. Official rules and errata adjudicate differences. Existing canonical creator translation is a reusable input, not independent authority.
- Public deployment may only contain material authorized for redistribution. Private native archives and image assets remain outside public repositories and Pages. A link does not transfer character data or private rule content.

## Shared rules authority (user-approved 2026-12-02)
- Verified official rules for the selected edition, including applicable official errata, are authoritative. Neither 5etools nor the creator's existing runtime, community translations, imported archives or AI-generated text can override them. A source reproducing official material is not itself proof of official provenance.
- Use verified official Traditional Chinese terminology when available for that edition. Otherwise reuse the existing approved Taiwan Traditional Chinese canonical glossary, retaining English identity and explicit source/edition. Translation is a presentation layer, not permission to change rule semantics. Unverified terms remain provisional; do not invent official status.
- Maintain one approved rules value and terminology mapping per edition + entity + source. Reuse the existing canonical producer and common reference index, not an independent second rulebook maintained by 5Rtool. Derived projections may differ in presentation, not mechanics.
- When sources conflict, check exact official text, version and errata, record evidence, then let the owning canonical producer apply the correction and propagate to both sites and other relevant consumers. Unresolved conflicts remain pending rather than silently overwriting either source. A matching name or school does not establish full semantic correctness.
- DLC-specific rules use their verified publisher/source and explicit campaign overrides only within that DLC. Do not label third-party or homebrew content as official D&D, or change base PHB/DMG/MM values to satisfy a DLC.
- Existing common source route: DND-Library / 50_RULES_REFERENCE / 5R_2024 / dc7-20261202 / README.md (reference index, not authority itself). Keep provenance and legal distribution boundaries independent of correctness.
- Acceptance: compare source version, stable IDs, mechanical values, approved glossary and consumer results; both sites must agree before marking shared-runtime integration complete.

## Implemented
5Rtool homepage links to the existing creator in a separate tab. Private 2014/2024 preview homepages share the same navigation. No creator-side code changes. Reverse link and entity deep links need coordination with creator owner before release.

## Current rule reconciliation handoff
Creator main 42f56d5e2adcf13fd8f60f58e09a5181c58b1fc4: its two deployed PHB spell data files matched that commit byte for byte on 2026-12-02. 391/391 PHB spell identities matched to the native 2024 source, including explicit aliases; native mechanical fields preserved. No 2014 identity substitution. Seven school discrepancies (native values supported by official 2024 spell descriptions):
- aura-of-vitality: V -> A
- flaming-sphere: V -> C
- glibness: T -> E
- mass-cure-wounds: V -> A
- planar-binding: C -> A
- stoneskin: A -> T
- wind-wall: E -> V

Official descriptions: https://www.dndbeyond.com/sources/dnd/br-2024/spell-descriptions
Aura of Vitality also appears in the 2024 class list: https://www.dndbeyond.com/sources/dnd/br-2024/character-classes
Flaming Sphere's spell description is Conjuration; printed/list metadata may conflict. Preserve explicit source provenance and do not silently resolve unrelated fields. The creator owner must review current HEAD and canonical producer, then propagate and verify filters and calculations. 5Rtool retains native schools; 384 matching translation overlays remain candidates, 7 pending. Full body semantics remain unverified. The private detailed identity map is excluded from publishing.

## Versioned spell link contract (v1)
- Public consumer URL: `https://linheng1230.github.io/5Rtool/rules-link.html?edition=2024&kind=spell&id=fire-bolt`. The stable ID is the creator ID, not a translated name. `bigbys-hand` resolves to the licensed SRD name Arcane Hand.
- Public resolver: 339 SRD 5.2.1 identities only, generated from a pinned canonical creator asset and the existing release allowlist. No mechanics, paid corpus, account information or character state are transferred.
- Private 2024 native resolver: `http://127.0.0.1:17824/rules-link.html?edition=2024&kind=spell&id=fire-bolt` (requires the local launcher). 391 XPHB identities, never published. Generate locally with `python -c "import build_rule_links as b; b.write_page(*b.create_private())"`.
- Unsupported edition, entity type, unknown ID or malformed/duplicate parameters fail closed with an explanation. Never silently redirect a 2014 or DLC request to 2024. Actual 2014 and DLC ID contracts remain pending.
- Do not enable arbitrary native JSON imports on the public github.io origin: creator and 5Rtool share that origin and thus browser security/storage boundaries. Keep native packs isolated in the existing loopback origins unless a safe isolation design is verified.

## Shared glossary projection (private 2024)
- Verified live creator glossary and magic-item name assets against revision `78a7eaa7428bf0eb2567735b553afb0d3898295c`; reuse names only, with exact source/edition and class-qualified subclass matching. Local candidate only, no publication of commercial data or private translations.
- Name overlays: 12/12 classes, 48/48 subclasses, 10/10 species, 16/16 backgrounds, 75/77 feats, 58/58 optional features, 9/123 PHB item records, 76/94 PHB base-item records and 435/584 DMG item records. The remaining records retain original names, not guessed translations. All native mechanical fields unchanged in the checked data arrays.
- Native lists, detail headings, subclass buttons and search consume the projected labels. 1,130 original search-index entries have bilingual labels, including 391 spells; all 17,530 index identities and non-label fields remain unchanged.
- Reproduce in the private candidate using `audit_shared_glossary.py`, `apply_shared_glossary.py`, `patch_native_glossary_search.py` and `qa_shared_glossary.py`. Inputs and reports remain under ignored private-data. Deterministic source mapping; no AI translation generated. The terminology projection is not an official translation or semantic validation of rules bodies.
- Browser evidence: 25/25 targeted label/search/detail checks, 32/32 native dual-edition regression, 5/5 private resolver checks. No JS exceptions or HTTP 404 in those runs. 2014 data unchanged.

## SRD backgrounds and pending terminology review
- Public background page uses the existing upstream renderer and exactly four SRD 5.2.1 records (Acolyte, Criminal, Sage, Soldier). Five rule fields per record are taken from the pinned CC BY 4.0 character-origins Markdown, with upstream metadata checked for matching ability and skill proficiencies. Names use the verified creator glossary. The headings and list ability/skill values are localized; detailed field values retain English. No PHB-only background prose, art or private data are included.
- `audit_remaining_terms.py` compares unmatched terms to explicit English original-name tags in the existing private reference. 54 DMG term candidates, 95 unresolved; no reliable exact-tag matches for 2 feats, 114 PHB item and 18 base-item gaps. Candidate file is private review-only, not a runtime producer. OpenCC is a deterministic script conversion, not official terminology verification.
- Public release retains the 339 SRD spell records and versioned resolver unchanged. Background category is searchable, but background-specific creator resolver, fully localized detailed content and cross-category item/feat hover links remain pending.

## SRD species and feats
- Public species/feat pages reuse the native renderer and exact source identities: 9 species and 17 feats from the pinned CC BY SRD 5.2.1 character-origins.md / feats.md, with approved creator names at 78a7eaa. Original prose comes from SRD Markdown, not the private PHB; species size/speed and feat category cross-checked with the native records. Three lineage tables retain the original cells. No private artwork, generated lineage variants or PHB-only prose published.
- Full source paragraphs remain English; label/list localization only. Native feat detail renderer skips re-generating the ability increase for these already complete SRD paragraphs. The raw filter metadata is retained; no independent mechanics database. Native generated variants and cross-category links are not enabled by this release.
- 26/26 new record names searchable and details verified by actual native UI (first source paragraph sampled); three lineage tables present, global search and reset checked, existing 40 checks retained. Full semantic review of all metadata is not asserted.

## SRD equipment and initial magic items
- 38 weapons and 13 armor/shield records cross-checked with the pinned SRD equipment table for price, weight, damage/mastery/properties or AC/strength/stealth as applicable. Nine weapon property and eight mastery definitions come from the licensed SRD text. Native data identity and renderer retained; no invented prices.
- Six representative magic items use pinned SRD English prose and previously verified creator names; rarity and attunement checked against SRD headings. 56/57 item names have shared Chinese labels (Chain Mail and Ring Mail use explicit glossary aliases); War Pick retains English pending canonical terminology. No private artwork or paid rule prose published. No generated magic variants or complete magic-item coverage asserted.
- Local automated QA: 229 checks including 57 item searches/details, selected mechanical details and existing regressions. This is not exhaustive semantic or manual visual UAT. Public item IDs retain XPHB/XDMG for native links, both displayed as SRD 5.2.1; reverse creator item resolver remains pending.

## Reuse-first batch localization (2026-12-03)
- Corrected the producer workflow: native data and verified official/canonical rules first; reuse existing approved terminology and Foundry translation references before requesting any new translation. Original English IDs, source, mechanics, and existing approved overlays are preserved.
- User-uploaded nine-file snapshot is in private Library `/DND/5R_2024/foundry-translation-upload-20261203`. The Windows machine's existing Golden snapshot differs from the upload; it was separately copied and hash-checked as a read-only input, not silently substituted or overwritten. Shared reference index identifies both versions. Exact upload bytes have not been copied to Windows.
- `reuse_foundry_translations.py` batches exact source-scoped, unique original-name matches. Derived labels are tagged with source file/hash; canonical labels win. Unresolved dynamic Foundry references and ambiguous class/monster feature contexts remain review-only. No macros execute. `render_foundry_references.py` adds clearly marked, escaped, collapsible reference text to private item/feat detail pages without replacing the native rules. `patch_native_glossary_search.py` rebuilds the search projection. Re-running the adapter replaces only its own derived fields.
- Private candidate: 430 added reference names (94 equipment, 336 monsters); 316 reference texts (299 equipment, 17 feats); 1,560 bilingual index rows, all 17,530 original index identities retained. 3,654 native records compared against untouched archive; seven negative conversion checks and 44 actual automated Chrome checks passed, no JS exceptions/HTTP404. Source snapshot and QA reports remain private.
- No new translation generation in this batch. The approved spell body overlays and unresolved official-school handoff are unchanged. This is not a claim that reference translations are all semantically verified, complete or licensed for republication.
- Public build remains the existing licensed 426-record release. Do not publish private source data or force manual reconstruction of each native page; use matched upstream functionality and batch projection, and verify legitimate distribution scope separately.

## Native tool restoration and contextual references (2026-12-03)
- `restore_native_tools.py` fixes grouped encounter/name tables incorrectly initializing unsupported book view, and adds nine local shortcuts without replacing upstream navigation. `audit_native_tools.py` opened 30 native routes; two initialization errors were fixed and retested. The card maker still has eight CSP-blocked remote requests; do not relax isolation to hide them.
- `reuse_native_context.py` reuses hash-verified local Golden journal and actor records. Exact chapter/section context yields 32 matched book references in PHB/DMG; 162 unmatched and 14 held of 208 evaluated pages, plus one held group. Unique actor/action matching yields 1,104 labels across 336 actors, including 16 readable reference bodies. These are collapsed reference panels, not replacement rules. Native English entries, identity, rolls and mechanical fields are unchanged against the archive. No new translation generation.
- `qa_native_restored_tools.py`: 30/30 local Chrome checks, including encounter/name rolls, loot roll/clear, native table roll, 27-point buy, DM screen create/reload/switch save slots, book chapter switch and actor references; zero JS exceptions/HTTP errors in that targeted run. Separate 44/44 Foundry reuse regression remains PASS. Not exhaustive coverage of all native tool operations.
- Private data stays on localhost. Public Pages remains 6604a59 (426 licensed records); no new public payload or creator changes.

## Class feature context and offline card maker (2026-12-03)
- `reuse_class_context.py` matches 148 of 592 native XPHB feature records (82 class, 66 subclass) using unique native name/edition identity plus matching class/subclass actor context from the hash-verified local Golden snapshot. 131 readable bodies remain explicitly marked references; 61 ambiguous native identities, 22 scope-held, and 361 lacking exact source labels remain pending. Native original JSON fields checked against the archive. Nested dereferenced feature references are rendered without replacing original entries; use `provenance` rather than `source` to avoid the native source filter. Chrome class UI checks 6/6 (Fighter, Champion, Paladin; no cross-class leakage).
- `restore_native_cards.py` uses pinned Game-icons commit 82d948812bfe3f269ef8f731dcdb07b08160edc4 and verified archive SHA256, retaining license and per-icon attribution. 4,113 validated local icons, 8/8 defaults, 63 held for conflicts or validation; no remote script or relaxed CSP. Unknown legacy icon IDs retain their export value and use the default local preview. Actual card UI 13/13: local icon selection, XPHB Fire Bolt search/add, JSON download and identifier check, reload; zero browser exceptions, HTTP failures or CSP blocks in that run.
- `run_native_qa.py` starts an isolated ephemeral loopback origin using the existing local preview handler and a disposable browser profile, avoiding dependency on the user's live preview process. The private preview launcher remains `OPEN-5RTOOL-NATIVE.cmd`. No new AI translation or private-data publication.

## Native roll tables and dual-edition card assets (2026-12-03)
- `reuse_native_tables.py` integrates 33 unique tables from the 66-record local Golden table snapshot. There are 34 primary native locations (2 standalone, 12 items, 1 spell, 19 monster-family fluff) and one identical book copy. All primary roll partitions match the native original exactly, with 416 result occurrences (394 readable, 22 held, including repeated Wand of Wonder occurrences); the remaining 33 source tables are not yet mapped. Confusion's result key is not a verified dice range, so it remains untouched. The adapter preserves original dice cells, links, and mechanics and displays escaped collapsed reference text separately. Two standalone tables have local Chinese search aliases. Six affected data files were checked against the immutable archive after removing only known reference overlays. No new translation generation.
- `qa_native_table_reuse.py`: 127/127 actual Chrome checks covering all 34 primary locations, book copy, Chinese search, native roll, monster Info tabs and held-table fallback. Existing tool 30/30 and Foundry 44/44 UI regressions plus native preservation 3654/3654 passed. Browser exceptions and HTTP failures were zero; a test-server connection abort during navigation did not affect browser results. Not a full semantic translation or human visual review.
- Both 2014 and 2024 card makers use one local 4,113-icon library with existing license/attribution. Each edition's Chrome card QA 13/13; separate loopback origins and edition-specific rule files remain intact. Shared icon routing verified 6/6 per edition, including denial of directory listing/traversal. No 2024 rule data copied into 2014. Local preview needs restart if an older server process is running. No public payload changed.

## Public native utility expansion (2026-12-03)
- The pinned upstream statgen and full search pages are now in the release allowlist. Both use the existing 426-record SRD projection; 25 data/index files are byte-identical to the previous release. 16 added HTML/JS/CSS files, only index/navigation changed among previous payload files. 198 payload hashes verified; no private archive, extra books or art.
- Public statgen keeps native dice, standard array, point buy, persistence and JSON download. Arbitrary state file/URL import is deliberately disabled, as is the legacy paid TCE rule preview; no brew/prerelease entity loading by this tool. State uses a separate key. These limitations are public-scope decisions, not claims of full original functionality.
- Local Chrome: 14/14 utility checks (six dice results, point buy/reload, JSON download, URL-state rejection, Chinese search and result click) plus 229/229 existing release regression, zero JS exceptions/HTTP errors. Initial test selector and legacy TCE dependency were corrected. The core tool UI retains some English labels; no new rule translation generated.
- Public deployment requires actual Pages run result and live read-back, not just a source commit.

## Next
Continue public original tools using only rights-reviewed data, and authorized local loading on isolated origins. Remaining 33 table sources, 444 class features, journal and effects context, exact uploaded snapshot, 2014 localization, DLC integration and reverse links remain pending.
