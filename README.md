# 5Rtool

台灣繁體中文 D&D 5R 規則查詢工具。以 5etools 原版程式為基礎，獨立於既有創角網站。

## 目前狀態
本機候選版：53 個原版 HTML 頁面已套用語系、品牌及 noindex；法術原版介面以 3 筆 SRD 5.2.1 繁中樣本通過 Chrome DOM 載入驗證。其他功能、動態文字、規則資料完整性、發布授權與正式站驗收尚未完成。此庫不包含付費規則正文、原版完整資料庫或私有資料。GitHub Pages 正式發布須經過授權與功能驗證。

## 建置
將已鎖定的上游版本（59e39dfbedd660ddaa044eed05972fe52c1b1f0c）放在 `upstream-local/`（獨立本機 checkout，禁止推送到本庫）。執行 `python localize.py` 及 `python prepare_sample.py`，再執行本機瀏覽器檢查。不可直接發布上游 checkout。正式發布以獨立、明確允許的產物清單為準。

## 授權與來源
5etools 程式：保留上游 MIT 授權及 TheGiddyLimit 與貢獻者著作權聲明。規則樣本來自 System Reference Document 5.2.1（SRD 5.2.1），由 Wizards of the Coast LLC 發布，CC BY 4.0；本專案修改語言及呈現方式。來源：https://www.dndbeyond.com/srd 。授權：https://creativecommons.org/licenses/by/4.0/ 。非官方專案，未受 Wizards of the Coast 贊助或認可。

## 發布邊界
公開站不是私有網站。noindex 僅減少搜尋索引，不代表存取控制或著作權授權。禁止將未獲准再散布的內容、原始資料庫、私人來源或其生成索引推上公開庫。既有創角網站不在本專案修改範圍。
