# Sentiment — 6438.TW（迅得機械）as of 2026-12-21

> 資料可得性聲明：6438.TW 為 TWSE 小型股，yfinance 對台股覆蓋稀疏。本次 `inst_holders` 回傳空值，`insider` 回傳空值，`rec_summary` 與 `major_holders` 有資料但口徑與台灣官方資料不一致（見下方）。Yahoo 相關端點在本次執行時遭代理 403 拒絕，部分數據來自快取。Reddit、StockTwits 未納入本次來源（台股個股討論以 PTT、Dcard、Yahoo 股市留言為主，本次未能取得可引用內容）。所有資料時點以 2026-12-21 為準，晚於該日期的資訊一律視為未知。

## Analyst consensus

yfinance `rec_summary`（當期 0m）：2 strongBuy / 1 buy / 0 hold / 0 sell / 0 strongSell，合計 3 筆評等。前一期（-1m）為 1 strongBuy / 1 buy，合計 2 筆。即近一個月多一筆 strongBuy，方向為上調或新增買進評等；無降評紀錄。

WebSearch 聚合站（TradingView）顯示過去 3 個月僅 2 位分析師給予評等，平均目標價 136.00 TWD，最高 158.00 TWD，最低 114.00 TWD。該頁未標示評等分布與日期。

口徑差異：yfinance 顯示 3 筆評等，TradingView 顯示 2 位分析師，兩者可能計算窗口不同，本報告不強行合併，以「2 至 3 位分析師、偏買進」描述。個別券商名稱與評等變動日期無法從可得來源確認。

Fintel 分析師情緒因子為 47.67（0 至 100，50 為中性），略低於中性。該快照日期為 2026-11-03。

目標價與股價對照：平均目標價 136 TWD 高於 2026-12-11 Goodinfo 頁面所示股價 124 元（該頁記載當日跌幅 8.82%）。此為相對於最新可得報價的參考，非當日即時價。

## Retail social

- Reddit：未納入。台股個股在 r/wallstreetbets、r/stocks 幾乎無討論，預期無足夠樣本，未實際查詢。
- StockTwits / X：未納入，本次未執行。
- PTT / Dcard / Yahoo 股市留言：WebSearch 未回傳可引用的討論串內容，無法判斷散戶真實多空傾向。搜尋結果僅有股價頁、營收頁與財經媒體摘要，不屬於散戶意見。
- 散戶聲量：無法量化，判定為資料不足。
- 可觀察的代理指標：搜尋結果提及 Histock 統計顯示 2026 年 7 月下旬外資曾連續買超、融資減少，屬籌碼面而非散戶言論，且時點已較舊。
- Themes（由公司與媒體資訊歸納，非散戶言論）：
  - 營收創高：2026 年 9 月營收 6.95 億元，月增 13.75%、年增 30.84%，為歷史單月新高；1 至 9 月累計 55.13 億元。
  - AI 資料中心題材：董事長在 9 月專訪中預估半導體相關營收今年約 35 億元，佔比約 45%，並預期明年海外半導體與高階載板營收佔比達 5% 至 10%。
  - 動能轉弱訊號：2026 年 6 月合併營收 5.93 億元，年減 3.13%，與 9 月的高點形成對比，需留意月度波動。
  - 估值：Yahoo 頁面（時點為 2026-07-24）本益比 27.11，同業平均 34.39。
- Retail tilt：無法判定（資料不足）。

## Insider activity

`insider` 回傳空列表。6 個月內無可得之董監或內部人買賣申報資料，淨額無法計算，不可視為「無交易」。

台灣內部人持股申報屬公開資訊觀測站資料，yfinance 未涵蓋，建議後續以 MOPS 董監持股申報補查。

## Ownership shifts

- yfinance `major_holders`：insidersPercentHeld 25.21%、institutionsPercentHeld 1.63%、institutionsFloatPercentHeld 2.18%、institutionsCount 7。此機構持股比例與台股實際外資與投信持股比例明顯不符，判定為 yfinance 口徑不適用，不作為結論依據。
- 集保分級（2026-12-11，WebSearch 摘要）：持股超過 1,000 張的大股東佔比 24.3%，董監持股比例 12.7%，無質押。此為台灣官方口徑，較 yfinance 數字可信。
- 趨勢：單一時點快照，無法判斷增減方向，需比對前期集保資料。
- 籌碼面補充（來源同上，時點較舊）：7 月下旬外資買超、融資減少。

## Dividend and corporate calendar（參考）

- 2026 年上半年現金股利每股 2 元。
- 除息交易日 2026-12-10，除息基準日 2026-12-17，現金股利發放日 2027-01-07。
- 2026-12-11 Goodinfo 所示之 8.82% 跌幅與除息期間重疊，部分跌幅可能屬除息性質，需以除權息調整價格核對。

## Net sentiment score

- Analyst tilt：偏多（買進評等為主，平均目標價高於最新報價）。信心：低，原因為僅 2 至 3 位分析師且口徑不一致。
- Retail tilt：無法判定。信心：無，原因為無可引用的 PTT、Dcard 或 Yahoo 留言。
- Insider：無資料，不計分。
- Ownership：大股東集中度約 24%，無質押，屬中性偏穩。
- Composite：neutral（中性），信心：低。分析師面偏多，但樣本太小，且缺乏散戶與內部人資料支持。
- Divergence flag：無法判定。散戶面無資料，故不能確認是否與分析師偏向相反。

## 資料限制與後續補查建議

1. 以 MOPS 董監持股申報與 TWSE 融資融券、三大法人買賣超補查近 6 個月內部人與籌碼流向。
2. 以 PTT Stock 板與 Yahoo 股市留言補查散戶情緒，樣本太少時需明確標示。
3. 以 TradingView、Fintel 以外的台灣券商研究報告確認評等與目標價變動日期。
4. Yahoo 端點本次 403，後續若需即時報價與 rec 歷史，需依 /root/.ccr/README.md 修正代理設定。

## Metrics summary

| Metric | 數值 | 時點 | 來源 | 備註 |
|---|---|---|---|---|
| Analyst rating count (yfinance, 0m) | 3（2 strongBuy / 1 buy） | 當期 | yfinance rec_summary | 前期 2 筆，無降評 |
| Analyst count (TradingView) | 2 | 近 3 個月 | WebSearch | 與 yfinance 口徑不一 |
| Average target price | 136.00 TWD（高 158 / 低 114） | 未標註 | TradingView | 單位為每股 TWD |
| Fintel analyst sentiment | 47.67 / 100 | 2026-11-03 | Fintel | 略低於中性 |
| Insider net 6mo | 無資料 | — | yfinance insider | 空值，不可解讀為零交易 |
| Insider holding % (yfinance) | 25.21% | 當期 | yfinance major_holders | 口徑存疑 |
| 大股東持股（>1,000 張） | 24.3% | 2026-12-11 | 集保分級（WebSearch） | 官方口徑 |
| 董監持股 | 12.7%，無質押 | 2026-12-11 | 集保分級（WebSearch） | — |
| Institutional holding % (yfinance) | 1.63%（float 2.18%） | 當期 | yfinance major_holders | 與台股實況不符，不採用 |
| Institutions count | 7 | 當期 | yfinance major_holders | 僅供參考 |
| 2026-09 monthly revenue | 6.95 億 TWD（MoM +13.75%，YoY +30.84%） | 2026-09 | WebSearch（新聞） | 歷史單月新高 |
| 2026-06 monthly revenue | 5.93 億 TWD（YoY -3.13%） | 2026-06 | WebSearch（新聞） | 月度波動 |
| 2026 1–9 cumulative revenue | 55.13 億 TWD | 2026-09 | WebSearch（新聞） | — |
| Semiconductor revenue guidance (2026) | 約 35 億 TWD（佔比約 45%） | 2026-09 專訪 | WebSearch（新聞） | 管理層預估 |
| P/E (trailing) | 27.11（同業 34.39） | 2026-07-24 | Yahoo 股市 | 時點較舊 |
| Latest quoted price | 124 TWD（-8.82%） | 2026-12-11 | Goodinfo | 除息期間，需還原 |
| Cash dividend (H1 2026) | 2 TWD / 股 | 除息 2026-12-10 | WebSearch | 發放 2027-01-07 |
| Retail mention volume | 資料不足 | — | — | 未取得 PTT / Dcard 內容 |
| Retail tilt | 無法判定 | — | — | — |
| Composite sentiment | Neutral（信心：低） | 2026-12-21 | 本報告 | 分析師偏多但樣本小 |
| Divergence flag | 無法判定 | — | — | 散戶資料不足 |

SENTIMENT REPORT COMPLETE
