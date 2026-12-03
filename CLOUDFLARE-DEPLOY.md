# 5Rtool｜免費靜態部署與共用規則

2026-12-03：使用者確認 Cloudflare 免費靜態部署及與創角站共用規則資料。延續 5rtool-20261202，不再重建原版分類或增加玩家安裝器。

## 已驗證的候選版

- 5etools native 2.28.1：61 本規則書、98 部冒險、503 個 data/search 檔案保持原始候選位元組。
- `private-data/cloudflare-main-candidate`：5,946 個檔案，149,789,872 bytes。
- `private-data/cloudflare-assets-candidate`：18,713 個檔案，6,340,536,943 bytes，最大單檔 24 MiB。
- Cloudflare Pages Free：20,000 files/site、25 MiB/file。使用兩個靜態專案，不使用付費 Worker 或 R2。實際帳號額度仍須讀回。
- 原始 48,048,326-byte DMG tracking-sheets PDF 無損壓縮仍超標，保留原始 PDF 位元組分成兩個靜態部分，由下載頁驗證 SHA256 後還原。原始 PDF 未更動。此單一 PDF 改為下載頁，不再直接內嵌瀏覽。
- 兩份原圖片庫 docker .conf 不是瀏覽器素材，排除於發布包。
- `qa_cloudflare_split.py` 使用 Wrangler 4.170.0 的兩個本機 HTTPS Pages dev instance，23/23 Chrome tests、3/3 HTTP asset checks，零 JS/HTTP errors；含 canvas CORS、規則 resolver、PDF 真實下載及原始 SHA。第一次 HTTP 轉址不合規；改 HTTPS 後修正 favicon 與測試等待事件處理器的競態。此為實際本機模擬驗收，非正式 Cloudflare 上線。

## 共用契約

`build_shared_rule_contract.py`：固定創角網站 GitHub SHA ffc2f24deff9234ca8003ed63a22ce16cbf6f32f，讀取與正式站完全一致的既有 tuples 及正文，核對原生資料。產出不可變版本化 metadata contract；不公開正文、不新建手工資料表。
`shared-rules-client.mjs`：唯讀、SHA256 驗證，固定 edition/source/stable creator ID。由同一筆資料投影至兩種消費端；保留舊角色的 ID、tuple 及數值引擎。391 筆全數對應，5 個明確名稱別名，384 筆環階、名稱及學派一致，7 筆學派差異留在 review，384 筆既有正文雜湊相符。正式舊站僅 339 筆 publicHash 可用，完整候選才有 391 筆 nativeHash。未裁決的 school 為 null，不能以契約替換既有數值。
`qa_shared_rules_client.mjs`：391 tuples 原樣投影、384 matched/7 review、339 public links、5 negative checks。此契約目前只有身份、名稱、環階、相符學派及譯文雜湊，不是全機制或正文遷移完成。後續由創角網站 owner 以隔離 worktree 接入現有 build provider，沿用正式來源與勘誤處理差異，原有 State/Convex/PDF/JSON 不變。創角主工作區已有其他 owner 的修改，不直接寫入。

## 部署步驟（帳號登入後）

1. 官方 CLI：`npx.cmd --offline --yes --package=wrangler@4.170.0 -- wrangler login`，由使用者在自己的瀏覽器核准 OAuth。只查驗登入、Pages 專案列表及免費額度，不讀 token 或輸出個資。未登入不得上傳。
2. 核對正式要發布的圖片、字型、音訊、第三方譯文範圍；完整商業規則資料的發布授權已由使用者確認，不再當作整體預設阻擋。保留來源與授權告知，勿將原始 archive、private-data 其他內容或帳號資料上傳。
3. 在核准帳號建立兩個免費 Direct Upload Pages 專案。專案名稱、URL 以實際讀回為準，不假設可用，不開啟付費功能。使用 Wrangler 先上傳素材專案的精確 candidate 目錄，再讀回其實際 HTTPS pages.dev origin。
4. `python prepare_cloudflare_split.py --asset-origin https://<actual-asset-project>.pages.dev`。驗證主站 redirect 指向正式 origin（嚴禁上傳 localhost QA 設定），檔案數、單檔大小與 manifest 全部核對。發布主站。正式主站只依賴靜態資源，不要求玩家安裝、登入或掛載書庫。
5. 以實際公開 HTTPS 驗證 61/98 索引、規則查詢、舊版 ID、圖像、跨站 Canvas、PDF exact SHA、共用契約及創角站 CORS。保留原 GitHub Pages 與回復入口，正式主站通過後才將舊網址連結指向新站。不要聲稱未翻譯正文或尚缺的舊 UA/DLC 已完成。

官方資料：https://developers.cloudflare.com/pages/platform/limits/ 、 https://developers.cloudflare.com/pages/get-started/direct-upload/ 、 https://developers.cloudflare.com/pages/configuration/redirects/ 、 https://developers.cloudflare.com/pages/configuration/headers/ 。

現有 CLI whoami 回覆未登入。正式 Cloudflare 部署及創角網站實際消費端整合尚未完成。

## Cloudflare live native rules release (2026-12-03)
Primary public site https://5rtool-tw.pages.dev/ ; assets https://5rtool-tw-assets.pages.dev/ . Native rules deployment c83ec76d; rollback baseline 3c44cd21; open Game-icons deployment 54508a76. User-confirmed commercial rule-data scope; full 61 books/98 adventures, 391 native spell identities; 1047 staged files, 21/21 local and live Chrome checks, 8 live hash matches, zero main site JS/HTTP errors in tested routes. Font Awesome Pro replaced by official Free6.7.2 (npm tar SHA794284b4ac7f3e30825bbeea1a073f542c45dff83f8146625f600f1015c9d52b); verified Bootstrap3.4.1 glyphicons exact bytes; original artwork/audio/PDF/language fonts and third-party reference prose are held, 22 JSON files remove reference overlays only. Missing media explicitly identified, not full visual parity. Open Game-icons 4113 SVGs and attribution published. Supplemental PeerJS/LZMA upstream MIT notices retained; exact bundled version equivalence not established. The full image split remains local and unapproved for publication. Creator-origin real browser module/data access passed 2/2 checks, 391 identities/384 matched/7 held, but unrelated existing creator-origin /favicon.ico 404 means combined QA report pass=false; no creator runtime changes. Shared data contract remains revision d37df2c505f816733560619cd817c26dea17ec409f8cae54e046d4c69804ad6b. No paid service enabled. Full zh-TW body/legacy UA and creator provider integration remain outstanding. Rebuild with prepare_cloudflare_rules_release.py after pinned npm packages and supplemental license notices in private-data, test qa_cloudflare_full_rules.py. Old GitHub Pages portal link only via patch_cloudflare_entry.py.

## Shared dice core (Issue 207)
The common artifact is produced by creator commit `9d1e8ebfb101c53632e804d705f067c4228b3a0d` (`assets/shared-dice-core.js`, SHA256 `1862bae39bf6da9d7c4a32579b7304e0e868eb75e5f506623b59823064883cf2`). Use `python prepare_shared_dice_release.py --source <verified-full-native-release> --output <fresh-candidate> --core <creator-shared-core-file>`; no duplicate parser is maintained in this repository. The release builder verifies the exact original 2.28.1 source and prior release manifest, installs the shared module on 53 native pages, removes the original parser portion from render-dice.js, and preserves all rule and asset data. Test with `node qa_shared_dice_native.cjs <candidate-or-https-origin>` and the existing full native QA before publishing.
