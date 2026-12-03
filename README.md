# 5Rtool

## Cloudflare split deployment and shared rules (current)
See [CLOUDFLARE-DEPLOY.md](CLOUDFLARE-DEPLOY.md). Two free static Pages candidates, 5946/18713 files, 23/23 local Wrangler HTTPS browser checks and 3/3 image readbacks. Full native candidate includes all existing 61 books/98 adventures; deployment requires actual Cloudflare login and separate asset scope. The shared spell identity/verified-field contract is revision-pinned and has no rule prose. Creator runtime migration remains an owner-coordinated task.

## Full reference-native target (current)
User-approved target is the complete native 5etools website, all available DLC, Traditional Chinese, reference-site layout and one existing shared URL. Commercial rule data publication authorization is user-confirmed; individual artwork, fonts and third-party translations have separate scope. `apply_full_reference_home.py` restores reference-style native homepage on the matched full native source; `build_full_static_candidate.py` stages complete static program and rule data for actual Pages-subpath checks. `qa_full_reference_home.py` and `qa_full_static_candidate.py` retain evidence. 61 books/98 adventures in the current source, no claim of all future titles or full translation. Static candidate is not deployed: original image library exceeds Pages size limit and missing assets must be handled. No new player installer or origin.

## Reference-style shared website
Primary target: the layout and native workflows of https://5r.dndtools.top/5rtools.html in Taiwan Traditional Chinese, served from https://linheng1230.github.io/5Rtool/5rtools.html . No player installation or private mount. `apply_reference_ui.py` reuses the pinned public batch and original optional-feature page; 36 existing licensed optional features and canonical name aliases, plus direct player/tools/DM groups. The previous public data are retained. Full Chinese rule prose and the reference site's other non-public or unavailable categories remain incomplete. No copying third-party translations without redistribution permission.

## Public native batch (SRD 5.2.1)

The primary player entry is https://linheng1230.github.io/5Rtool/ . The public candidate adds native SRD book (16 chapters), 12 classes and 12 subclasses, 330 monsters and encounter builder, actions, conditions/diseases, rules glossary, tables and languages. Existing 339 spells and other released entities are retained byte-for-byte. No local setup or private file selection is needed for these public features. The dataset is SRD-only, not the full commercial books or DLC. Chinese name aliases are reused from existing project data; much of the English body text remains untranslated.

Build with `python build_public_native_batch.py`; the output is `private-data/public-native-batch/`. The pinned inputs are upstream program 59e39df, previous public payload 25063c7, CC BY 4.0 hewnhero-srd d06d1da and pinned SRD Markdown. Local licensed source caches and existing name aliases are required for reproduction. Run `python qa_public_native_batch.py` against the candidate. Do not publish the private directory itself; copy only verified release-manifest entries to the dedicated gh-pages checkout. `build_release.py` is the historical baseline builder, not the new public batch deployment path. Full commercial books, unlicensed images, private translations, full DLC and remaining native features stay outside this release.

台灣繁體中文 D&D 5R 規則查詢工具。基於原版 5etools 2.41.4，獨立於既有創角網站。

## 開發預覽
預定 GitHub Pages： https://linheng1230.github.io/5Rtool/ 。目前預覽範圍為首頁、原版法術、背景、物種、專長、物品查詢，以及屬性生成器與全站搜尋；339 筆 SRD 5.2.1 法術（339 筆繁中名稱、17 筆繁中正文）、4 筆背景、9 筆物種、17 筆專長、51 筆武器／護甲／盾牌及 6 筆魔法物品。新增分類採共用繁中名稱與英文 SRD 規則正文，保留三張物種血統表格與專長前置條件。其餘正文顯示英文來源與校訂狀態。全站 53 個原版 HTML 的初步語系／品牌／noindex 修改仍保留於本機上游工作區。公開屬性生成器支援擲骰、標準數列、購點、本機儲存與 JSON 匯出；任意 JSON／網址狀態匯入與舊版 TCE 自訂起源預覽不開放。其餘原版工具尚未完成公開發布驗收。

## 規則連結與私人版本
公開法術連結：`rules-link.html?edition=2024&kind=spell&id=fire-bolt`，使用角色建立器的既有 ID 對應 339 筆 SRD；不支援的版次或資料會明確提示。完整契約及雙站規則來源優先序見 [INTEGRATION.md](INTEGRATION.md)。

私人原生版本由本機 `OPEN-5RTOOL-NATIVE.cmd` 啟動，2024 與 2014 使用不同 localhost 連接埠；原始書庫、圖片及私人譯文不進公開 GitHub。公開站與創角網站共用 github.io origin，不開放未經隔離的原生 JSON 匯入。

## 既有譯文批次整合
先沿用已驗證的 canonical 術語／規則，再按共用來源索引檢索既有 Foundry 翻譯；僅確認缺漏才補譯。私人 2024 原生站採 `reuse_foundry_translations.py --source <唯讀來源目錄> --apply`、`render_foundry_references.py`、`patch_native_glossary_search.py`，驗證使用 `qa_foundry_projection.py` 與 `qa_foundry_reuse.py`。未校訂譯文獨立標示，不取代官方數值及原文。公開版與私人書庫仍分離。詳見 INTEGRATION.md。

## 現行架構（2026-12-03 使用者確認）
**停止逐頁重建；完整原生版是唯一功能施工基礎。** 既有兩個原生候選版（2024 2.28.1、2014 1.217.1）保持程式與資料版本配對。既有繁中覆蓋層批次重用，只有實際功能缺陷或確認缺漏才修復，不逐分類重新製作規則頁。

- `python build_native_programs.py`：從完整本機原生候選批次產出 `private-data/native-programs/{edition}`，保留全部頁面、程式與本機必要資產，不包含規則 data、search、書庫圖片、DLC 索引或私人規則連結資料。
- `native_preview_server.py`：同版程式從 program root 提供；原生 data/search/homebrew/prerelease、rule-links、圖片與共用卡片圖示從獨立來源路由讀取。僅 localhost，2014/2024 使用獨立來源與儲存空間；不將本機書庫暴露給 GitHub Pages。
- `OPEN-5RTOOL-NATIVE.cmd`：沿用既有一鍵入口，自動同步程式投影後啟動；原始候選與書庫不刪除。
- `python qa_native_programs.py`：全頁入口、來源隔離、資料讀回及雙版原生瀏覽器驗收。
- 公開站現有 SRD 版保留；下一次整體發布以原生程式批次移植、依賴及授權核對為單位，而非按頁面／分類重建。尚未經審查的程式內嵌資料與本機素材不得直接推上公開站。公開程式與私人資料不共用瀏覽器 origin；無遠端讀取私人書庫的公開 API。

## 玩家獨立本機啟動包
[下載 Windows 啟動包](https://github.com/Linheng1230/5Rtool/releases/download/native-setup-v1.0.0/5Rtool-local-setup.zip)｜[安裝說明](PLAYER-SETUP.md)

玩家自行選擇有權使用的既有原生資料夾；不必使用 GM 的 D 槽、專案目錄或瀏覽器資料。共用既有唯讀 HTTP 掛載邏輯，程式投影與私人資料分離。安裝包包含啟動源碼和經來源核對、保留授權的 Game-icons 圖示，不含規則書、原版書庫圖像或私人譯文。首次設定與後續啟動見 PLAYER-SETUP.md。原始來源的資料與已整合翻譯不覆寫。使用未翻譯原版時只套用既有介面繁中化。
`package_player_setup.py` 產生明確允許清單的 ZIP；`qa_player_setup.py` 從 ZIP 解壓至乾淨目錄，分別使用原始雙版本及已整合繁中雙版本進行實際瀏覽器驗收。

## 純瀏覽器原生版（待正式獨立來源）
[使用及部署契約](BROWSER-NATIVE.md)。已有原生來源的玩家可在支援 Service Worker 的瀏覽器直接選擇本機目錄，無需 Python，保留原版功能與既有翻譯，不上傳書庫。由 `build_browser_native.py` 產生七個純靜態載入檔案；`qa_browser_native.py` 以真實 Chrome 驗收。此候選不在目前共用的 GitHub Pages origin 開放私人掛載；須先核准專屬來源並完成正式 HTTPS 驗收。已發布的 SRD 網站與本機啟動包不受影響。

## 舊 SRD 公開版維護（停止逐分類擴建）
以下建置流程僅用於既有授權公開版本維護、重現與回歸，不作後續功能主施工基礎。
1. 在隔離的 `upstream-local/` 準備 5etools 上游（`https://github.com/5etools-mirror-3/5etools-src`，鎖定 `59e39dfbedd660ddaa044eed05972fe52c1b1f0c`）。不得直接推送該 checkout。
2. 執行 `python localize.py`、`python prepare_sample.py`、`python build_spells.py`、`python localize_runtime.py`、`python patch_search.py`、`python build_release.py`。
3. 執行 `python qa_release.py` 驗證隔離的 release。QA 需要 Chrome 與 Python websocket-client。
4. 只發布 `release/` 允許清單中的產物至獨立 gh-pages 分支；正式版需繼續完成翻譯、原版功能及驗收。重新建置應使用乾淨的鎖定上游與空的產物目錄，避免舊檔污染。

## 正式來源與授權
程式保留上游 MIT 授權及 TheGiddyLimit 與貢獻者著作權聲明。公開正文取自 System Reference Document 5.2.1（Wizards of the Coast LLC，CC BY 4.0），來源 https://www.dndbeyond.com/srd ，授權 https://creativecommons.org/licenses/by/4.0/legalcode 。Markdown 來源固定為 downfallx/dnd-5e-srd-markdown `1b4b99dcb786cdd1a2fb26f8acec1551191f1ca4`，結構化資料對照固定為 5e-bits/5e-database `a6212beb4b278917c2cff41c2b04c4ef4f3e0d6f`。名稱採現有創角站 canonical 術語（固定 commit `80f1a80ea92e5bd0009e0d49cbd07dc671d0b012`），僅重用名稱，不重發付費書庫翻譯。`spell-translations.json` 是本站以 SRD 為來源的正文校訂檔。第三方授權見 `licenses/`。非官方專案，未受 Wizards of the Coast 贊助或認可。

## 發布邊界
公開 GitHub Pages 並非私有網站。noindex 只減少搜尋索引，不代表存取控制。禁止將未獲准再散布的內容、原版完整規則資料庫、私人來源或其生成索引推上公開庫。原版未確認授權的圖片、字型與圖示包不發布。既有創角網站不在本專案修改範圍。

## Cloudflare live native rules release (2026-12-03)
Primary public site https://5rtool-tw.pages.dev/ ; assets https://5rtool-tw-assets.pages.dev/ . Native rules deployment c83ec76d; rollback baseline 3c44cd21; open Game-icons deployment 54508a76. User-confirmed commercial rule-data scope; full 61 books/98 adventures, 391 native spell identities; 1047 staged files, 21/21 local and live Chrome checks, 8 live hash matches, zero main site JS/HTTP errors in tested routes. Font Awesome Pro replaced by official Free6.7.2 (npm tar SHA794284b4ac7f3e30825bbeea1a073f542c45dff83f8146625f600f1015c9d52b); verified Bootstrap3.4.1 glyphicons exact bytes; original artwork/audio/PDF/language fonts and third-party reference prose are held, 22 JSON files remove reference overlays only. Missing media explicitly identified, not full visual parity. Open Game-icons 4113 SVGs and attribution published. Supplemental PeerJS/LZMA upstream MIT notices retained; exact bundled version equivalence not established. The full image split remains local and unapproved for publication. Creator-origin real browser module/data access passed 2/2 checks, 391 identities/384 matched/7 held, but unrelated existing creator-origin /favicon.ico 404 means combined QA report pass=false; no creator runtime changes. Shared data contract remains revision d37df2c505f816733560619cd817c26dea17ec409f8cae54e046d4c69804ad6b. No paid service enabled. Full zh-TW body/legacy UA and creator provider integration remain outstanding. Rebuild with prepare_cloudflare_rules_release.py after pinned npm packages and supplemental license notices in private-data, test qa_cloudflare_full_rules.py. Old GitHub Pages portal link only via patch_cloudflare_entry.py.
