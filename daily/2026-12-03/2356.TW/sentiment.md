# Sentiment — 2356.TW (英業達) as of 2026-12-03

## 資料來源狀態

| 來源 | 狀態 | 備註 |
|---|---|---|
| yf recommendations / rec_summary | 可取得，但可信度低 | Yahoo cookie/crumb 取得失敗；三個期間數字完全相同，疑似快取或備援資料 |
| yf insider | 回傳空陣列 | 無法分辨是「真的沒有交易」還是抓取失敗 |
| yf major_holders | 可取得 | 單一快照，無趨勢資料 |
| Reddit r/stocks、r/wallstreetbets | 失敗（無法連線） | 兩個網域都被擋，略過 |
| StockTwits | 失敗（DNS 無法解析） | api.stocktwits.com 需在工作階段網路設定中允許，之後才能重試 |
| WebSearch（新聞與券商評等） | 可取得 | 多數結果為 2025 年至 2026 年 10 月的資料，未找到 2026 年 11 月至 12 月的直接證據 |

## Analyst consensus

yf rec_summary（period 0m）：**3 buy**（strongBuy 2 + buy 1）/ **7 hold** / **0 sell**。過去兩個期間數字完全相同，因此無法判斷近期是否有評等變動。

Investing.com 的版本是 8 位分析師：3 buy / 5 hold / 1 sell，平均 12 個月目標價約 56 元，與 yf 的 0 sell 不一致。

個別券商（WebSearch，時間較舊，無法對應到 2026-12-03）：
- 美系外資（2025-12）：Neutral，目標價由 48.6 元調為 49 元，2026 年預期本益比 16.9 倍。
- 富邦投顧（2025-11）：目標價 45.5 元，以 17 倍本益比計算。
- 元大投顧：「持有-超越同業」。理由是 NVIDIA AI 伺服器可能改採模組出貨，英業達爭取 L11 訂單的難度增加。
- 2024 年外資曾給 Buy、目標價 70 元，屬於過時資料。

近期目標價變動：找不到 2026 年 11 月至 12 月的可靠目標價調整紀錄。

## Retail social

- **Reddit**：無法取得（r/stocks 與 r/wallstreetbets 皆被擋）。無法判斷討論量與多空傾向。
- **StockTwits**：無法取得（DNS 解析失敗）。
- **X / 新聞聲量**：未找到 2026 年 11 月至 12 月的散戶論壇或社群討論。WebSearch 只找到新聞與資料平台頁面，沒有可歸類為散戶情緒的內容。
- **聲量相對基準**：無法量化，標示為「未知」。
- **多空傾向**：未知（資料不足）。
- **主要題材**（從新聞資料推測，非散戶原文）：
  - 10 月營收 799.66 億元，同期創高。
  - 11 月董事會通過自地委建廠房。
  - 存貨與短期借款大幅增加，財務體質是否惡化成為討論焦點。

## Insider activity

Net 6mo：**無法判斷**。yf insider 回傳空陣列，而且 Yahoo 抓取已失敗，因此「沒有內部人交易」與「資料缺失」無法區分。找不到 CEO、CFO 或董監事的交易公告。建議之後到 MOPS 公開資訊觀測站核對董監事持股異動申報。

## Ownership shifts

yf major_holders（單一快照，無法算趨勢）：
- 內部人持股：28.5%
- 機構持股（占流通股本）：25.5%
- 機構持股（占浮動股數）：35.7%
- 機構家數：163

趨勢：未知。需要多期資料才能判斷集中度是增加或減少。

## 基本面與籌碼風險（非情緒資料，供參考）

以下數字來自 WebSearch 的新聞摘要，尚未獨立驗證。金額單位為 TWD，以億計：
- 存貨：2025 年底 769 億，2026 年 9 月底 1,624 億，增加約 111%。
- 短期借款：2025 年底 752 億，2026 年 9 月底 1,303 億，增加約 73%。
- 第 3 季 EPS：0.71 元。
- 2026 年 10 月營收：799.66 億元，同期創高。

存貨與借款同步大幅增加，是需要留意的風險點。

## Net sentiment score

**Composite：neutral（信心：低）**
- 分析師面：偏中性略偏正面。3 buy / 7 hold / 0 sell（yf），但 Investing.com 版本有 1 sell，兩者不一致。平均目標價約 56 元，股價約 55 至 63 元之間，接近或略高於共識目標價，上行空間有限。
- 散戶面：無資料，不計入評分。
- 內部人面：無資料，不計入評分。

**Divergence flag：無法判斷。** 缺少散戶資料，無法比較散戶與分析師的傾向。

**資料缺口重點**：
1. Reddit、StockTwits 全部失敗，散戶情緒完全缺失。
2. yf 的分析師數字疑似快取，且與 Investing.com 不一致。
3. insider 資料無法確認是否真實為空。
4. 所有券商目標價都來自 2025 年或更早，無法對應到 2026-12-03。

**建議**：允許 api.stocktwits.com 網路存取後重試 StockTwits；修復 Yahoo cookie/crumb 後重新抓取 yf 分析師與內部人資料；以 MOPS 核對董監事持股異動。

## 來源
- [Investing.com 英業達共識預估（香港）](https://hk.investing.com/equities/inventec-corp-consensus-estimates)
- [Investing.com 英業達共識預估（加拿大）](https://ca.investing.com/equities/inventec-corp-consensus-estimates)
- [中時新聞網 2025-12-03](https://wantrich.chinatimes.com/news/20251203900361-420101)
- [中時新聞網 2025-11-12](https://wantrich.chinatimes.com/news/20251112900386-420101)
- [Goodinfo 英業達 2356](https://goodinfo.tw/tw/StockDetail.asp?STOCK_ID=2356++)
- [優分析：英業達前 9 個月存貨翻倍](https://uanalyze.com.tw/articles/8308959019)
- [TechNews 2026-10 財報](https://finance.technews.tw/2026/11/04/inventec-2356-202610-financial-report/)
- [鉅亨 仁寶與英業達 11 月營收](https://money.udn.com/money/amp/story/5607/9192614)
- [Wantgoo 法人買賣超](https://www.wantgoo.com/stock/2356/institutional-investors/trend)

SENTIMENT REPORT COMPLETE
