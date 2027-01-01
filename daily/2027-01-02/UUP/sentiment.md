# Sentiment — UUP as of 2027-01-02

> 資料品質警示：本次可用資料受限。yf 工具因 Yahoo 端點回傳 403 而無法取得任何數據；Reddit、StockTwits 與財經頁面依指示不可存取。所有結論僅依 WebSearch 摘要，多數來源為 2026 年春季之非權威文章，無 2027-01-02 當日資料。

## Analyst consensus
DATA_UNAVAILABLE。`rec_summary` 與 `recommendations` 皆回傳空值（yf 請求遭 Yahoo 端點 403 阻擋）。另註記：UUP 為 ETF（商品基金 / 美元指數多頭），一般不由證券分析師給予評等，此欄位即使可取得，意義也有限。目標價變動：不適用。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 搜尋被封鎖；WebSearch 未找到 UUP 相關 Reddit 討論）。
- StockTwits / X：DATA_UNAVAILABLE（StockTwits 被封鎖）。WebSearch 摘要提及部分 X 上的看多語氣，但無可量化樣本，且無法確認日期，不採信為數據。
- 討論量（buzz volume）：DATA_UNAVAILABLE，無法與歷史基準比較。
- 主題（Themes）：WebSearch 所見的評論文章（2026 年 4 至 5 月）反覆提到三個主題，僅供參考：
  1. 中東地緣政治風險推動美元避險需求。
  2. 聯準會政策預期（Powell 偏向觀望，壓抑近期降息預期）。
  3. 黃金走強與美元走弱的相關性。
- 多空傾向：混合。部分文章偏空（提及美元轉弱、sentiment 轉空），部分偏多（認為回檔屬修正，逢低承接）。來源品質低，多為模板化 SEO 內容，不足以形成可靠的群眾情緒判斷。

## Insider activity
不適用（ETF 無內部人交易申報）。依任務指示略過。

## Ownership / flows（補充，非必要欄位）
- 基金規模與資金流向：來源數字互相矛盾（AUM 約 2.06 億 USD 與約 4.45 億 USD 兩種說法；近一年淨流出估計 1.26 億至 2.13 億 USD），且來源日期不明，無法確認屬於哪個時點。依規則不採用為數據，標記為 DATA_UNAVAILABLE（僅能確認「近一年資金流向偏負」此定性描述，信心低）。
- 機構持股集中度趨勢：DATA_UNAVAILABLE（major_holders 依指示略過）。

## Net sentiment score
Composite: **neutral**（信心：低）。
- 分析師面：DATA_UNAVAILABLE（ETF 無評等結構）。
- 散戶面：混合，來源稀少且非當期。
- 資金流面：定性偏弱，數字不可靠。
- 整體缺乏足夠的當期資料支撐任何方向性判斷，故以 neutral 且低信心標記。

Divergence flag: **無法判定**。因分析師與散戶兩側皆缺乏可量化的當期資料，無法確認散戶傾向是否與分析師傾向相反。

## 資料限制與日期注意事項
- 本次執行系統日期為 2027-01-01，而任務指定之 DATE 為 2027-01-02；依指示將 DATE 之後的資料視為未知，未使用任何晚於該日期的資訊。
- 未引用 daily/ 目錄下其他日期的舊報告數字。
- 未執行任何 commit。

SENTIMENT REPORT COMPLETE
