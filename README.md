# 5Rtool

台灣繁體中文 D&D 5R 規則查詢工具。基於原版 5etools 2.41.4，獨立於既有創角網站。

## 開發預覽
預定 GitHub Pages： https://linheng1230.github.io/5Rtool/ 。目前預覽範圍為首頁、原版法術、背景、物種、專長、物品查詢，以及屬性生成器與全站搜尋；339 筆 SRD 5.2.1 法術（339 筆繁中名稱、17 筆繁中正文）、4 筆背景、9 筆物種、17 筆專長、51 筆武器／護甲／盾牌及 6 筆魔法物品。新增分類採共用繁中名稱與英文 SRD 規則正文，保留三張物種血統表格與專長前置條件。其餘正文顯示英文來源與校訂狀態。全站 53 個原版 HTML 的初步語系／品牌／noindex 修改仍保留於本機上游工作區。公開屬性生成器支援擲骰、標準數列、購點、本機儲存與 JSON 匯出；任意 JSON／網址狀態匯入與舊版 TCE 自訂起源預覽不開放。其餘原版工具尚未完成公開發布驗收。

## 規則連結與私人版本
公開法術連結：`rules-link.html?edition=2024&kind=spell&id=fire-bolt`，使用角色建立器的既有 ID 對應 339 筆 SRD；不支援的版次或資料會明確提示。完整契約及雙站規則來源優先序見 [INTEGRATION.md](INTEGRATION.md)。

私人原生版本由本機 `OPEN-5RTOOL-NATIVE.cmd` 啟動，2024 與 2014 使用不同 localhost 連接埠；原始書庫、圖片及私人譯文不進公開 GitHub。公開站與創角網站共用 github.io origin，不開放未經隔離的原生 JSON 匯入。

## 既有譯文批次整合
先沿用已驗證的 canonical 術語／規則，再按共用來源索引檢索既有 Foundry 翻譯；僅確認缺漏才補譯。私人 2024 原生站採 `reuse_foundry_translations.py --source <唯讀來源目錄> --apply`、`render_foundry_references.py`、`patch_native_glossary_search.py`，驗證使用 `qa_foundry_projection.py` 與 `qa_foundry_reuse.py`。未校訂譯文獨立標示，不取代官方數值及原文。公開版與私人書庫仍分離。詳見 INTEGRATION.md。

## 建置
1. 在隔離的 `upstream-local/` 準備 5etools 上游（`https://github.com/5etools-mirror-3/5etools-src`，鎖定 `59e39dfbedd660ddaa044eed05972fe52c1b1f0c`）。不得直接推送該 checkout。
2. 執行 `python localize.py`、`python prepare_sample.py`、`python build_spells.py`、`python localize_runtime.py`、`python patch_search.py`、`python build_release.py`。
3. 執行 `python qa_release.py` 驗證隔離的 release。QA 需要 Chrome 與 Python websocket-client。
4. 只發布 `release/` 允許清單中的產物至獨立 gh-pages 分支；正式版需繼續完成翻譯、原版功能及驗收。重新建置應使用乾淨的鎖定上游與空的產物目錄，避免舊檔污染。

## 正式來源與授權
程式保留上游 MIT 授權及 TheGiddyLimit 與貢獻者著作權聲明。公開正文取自 System Reference Document 5.2.1（Wizards of the Coast LLC，CC BY 4.0），來源 https://www.dndbeyond.com/srd ，授權 https://creativecommons.org/licenses/by/4.0/legalcode 。Markdown 來源固定為 downfallx/dnd-5e-srd-markdown `1b4b99dcb786cdd1a2fb26f8acec1551191f1ca4`，結構化資料對照固定為 5e-bits/5e-database `a6212beb4b278917c2cff41c2b04c4ef4f3e0d6f`。名稱採現有創角站 canonical 術語（固定 commit `80f1a80ea92e5bd0009e0d49cbd07dc671d0b012`），僅重用名稱，不重發付費書庫翻譯。`spell-translations.json` 是本站以 SRD 為來源的正文校訂檔。第三方授權見 `licenses/`。非官方專案，未受 Wizards of the Coast 贊助或認可。

## 發布邊界
公開 GitHub Pages 並非私有網站。noindex 只減少搜尋索引，不代表存取控制。禁止將未獲准再散布的內容、原版完整規則資料庫、私人來源或其生成索引推上公開庫。原版未確認授權的圖片、字型與圖示包不發布。既有創角網站不在本專案修改範圍。
