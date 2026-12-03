# 5Rtool 純瀏覽器原生版

## 使用方式
本版本不需要玩家安裝 Python 或啟動本機 HTTP 服務。於專屬 HTTPS 網址開啟 mount.html，選擇自己有權使用且信任的原生資料夾；如圖片及卡片圖示獨立存放，可再選取相應資料夾。點「載入書庫」，再點「開啟完整原生版」。保持設定分頁開啟，卸載後須重新選取。

服務工作者（Service Worker）直接提供已選取的本機 File 物件，保留原生程式、JSON、資料索引、圖片與既有繁中資料。介面採現有 localize.py 標籤；僅修復已知原版初始化問題，不重新翻譯或逐頁重建。原生資料不進公開主機，設定頁也不保存書庫至伺服器。本機檔案來源在工作階段中保留，工作者回收時由仍開啟的設定頁恢復。這不是用來隔離任意惡意程式的安全沙箱，只能選可信來源。

支援 2024 原生 2.28.1、2014 原生 1.217.1。兩者須各自使用專屬來源，避免原生儲存狀態混用；本機選取的書庫不是公開規則書授權。未加工來源只套用既有介面繁中標籤，不會補出缺少的翻譯。

## 建置及部署
`python build_browser_native.py --edition 5R_2024 --origin <已核准的專屬HTTPS來源>`

2014 使用 --edition 5E_2014 與另一個專屬來源。如果使用專案網站路徑，可提供 --base <完整網站根路徑，含結尾斜線>。目前實際驗收採兩個獨立 loopback 根來源；正式 HTTPS 及非根路徑須另做 Live-UAT。

輸出 `private-data/browser-native-host/<edition>` 僅七個靜態檔案：mount.html、mount.js、native-mount-sw.js、mount-config.js、ui-labels.js、.nojekyll、robots.txt。只發布這七個允許清單檔案，不發布 private-data 的任何其他內容。使用 mount.html 作為公開入口。原生程式與圖資仍由玩家本機資料夾供應，不需要再發布含商業內容的原生檔案。

**正式部署 Gate：** 目前 lin heng 的 GitHub Pages 與創角網站位於相同的 `https://linheng1230.github.io` origin，僅不同路徑。建置器、設定頁與工作者均明確拒絕此來源。2026-12-03 查核目前登入的 GitHub 帳號沒有回傳任何組織，5Rtool Pages 未設定 CNAME。必須先取得經使用者核准的獨立 GitHub Pages origin（例如專用免費 GitHub 組織的 Pages 站或已有域名的獨立子網域），不可擅自建立帳號、改網域、修改創角網站或放寬隔離。兩版分別設定。現有公開 SRD 站與 Windows 啟動包維持不變。

## 驗收
`python qa_browser_native.py`：使用已繁中整合的雙版本。
`python qa_browser_native.py --original`：使用未加工的原生雙版本。

測試由 Chrome 真實目錄選取、實際滑鼠開啟原版分頁、原生資料 SHA 比對、規則書及主要原版工具、兩版圖片、錯版拒絕、工作者重啟後恢復、卸載、拒絕跨來源與範圍外資料、阻止 POST 與 bootstrap 查詢參數、伺服器請求白名單等組成。報告保留於忽略的 private-data。不是完整所有書籍語義驗收，也不是已部署正式 HTTPS 網址的驗收。
