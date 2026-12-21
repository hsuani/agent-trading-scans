# Sentiment — SO as of 2026-12-22

資料擷取日為系統日 2026-12-21，分析日標示為 2026-12-22。Reddit 與 StockTwits 無法存取，散戶情緒部分為缺口，綜合評分信心偏低。

## Analyst consensus

目前 23 位分析師：Strong Buy 1 / Buy 7 / Hold 12 / Sell 2 / Strong Sell 1，即 8 買 / 12 持有 / 3 賣。

| 期間 | Buy 類 (SB+B) | Hold | Sell 類 (S+SS) | 合計 |
|---|---|---|---|---|
| 目前 (0m) | 8 | 12 | 3 | 23 |
| -1m | 8 | 12 | 3 | 23 |
| -2m | 8 | 13 | 3 | 24 |
| -3m | 7 | 14 | 2 | 23 |

近三個月共識由 Hold 偏向微幅分歧：Buy 類增 1、Sell 類增 1、Hold 減 2。整體仍是持有為主，沒有明顯的評等翻轉。

近期評等變動 (來源為 WebSearch 摘要，日期與來源可信度低，需獨立核對)：
- Evercore ISI 升 Outperform，摘要標示 2026-03-05。
- Mizuho 維持 Buy，目標價 $106，摘要標示 2026-07-31。
- UBS 降目標價、Morgan Stanley 降至 Underweight (目標 $81)：摘要標示 12 月中旬，但內文指向 2025 年 12 月，較可能是前一年資料，不納入當前判斷。
- 平均目標價約 $100.93 (區間約 $79–$114)，來源日期不明。
- 最近交易價位：內部人 12 月交易成交價約 $94.5–$95.2，故目標價均值高出近期成交價約 6%-7%。

## Retail social

- Reddit (r/wallstreetbets、r/stocks)：無法存取，WebFetch 回傳 "unable to fetch"，未取得任何貼文。
- StockTwits：DNS 解析失敗 (api.stocktwits.com 不在允許網域)，未取得資料。需在 session 網路設定中允許此網域後才能補抓。
- X / 新聞輿情：單次 WebSearch 未找到 2026 年 12 月的散戶討論，搜尋結果以分析師與估值文章為主，沒有可辨識的散戶多空傾向。
- 聲量：無法量化提及次數，定性判斷無明顯異常放大的跡象，但這是缺口而非確認。
- 傾向：無法判定 (未取得樣本)。
- 主題：無法萃取。在 Reddit/StockTwits 補抓前，不應把散戶情緒當作已知訊號。

## Insider activity

Net 6mo (2026-06-21 至 2026-12-21)：$0 買入，約 $2.19M 賣出 (以 Value 欄位加總，已排除 Stock Award 與 Stock Gift)。另有 Sena Peter P III 於 2026-06-26 一筆 712 股，Value 欄位空白，未計入，影響約 $0.07M 量級。

| 日期 | 人員 | 職位 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-12-09 | ANDERSON BRYAN D | Officer | 賣出 @ $95.16 | 10,639 | 1.01 |
| 2026-11-06 | SPAINHOUR STERLING A. JR. | Officer | 賣出 @ $91.81 | 3,333 | 0.31 |
| 2026-09-03 | SENA PETER P III | Officer | 賣出 @ $88.59 | 4,266 | 0.38 |
| 2026-09-03 | KIM MATTHEW M. | Officer | 賣出 @ $88.87 | 1,400 | 0.12 |
| 2026-08-06 | SPAINHOUR STERLING A. JR. | Officer | 賣出 @ $94.02 | 3,333 | 0.31 |
| 其餘 (KIM MATTHEW M. 每月約 100 股小額賣出 6 筆) | | Officer | 賣出 | 約 600 | 約 0.05 |

Notable：
- 高階主管 (CEO Christopher C. Womack、CFO David P. Poroch) 在本 6 個月內沒有公開市場賣出紀錄。Womack 於 2026-05-22 有一筆 7,662 股交易但 Value 空白，在窗口外。
- 賣出多為 Officer 職級，且 KIM MATTHEW M. 每月固定小額賣出，較像例行計畫性交易，而非集中出脫。
- 2026-02 有大規模 Stock Award (授予)，屬薪酬性質，不列為情緒訊號。
- 公開市場買入為零，這與多數 Officer 的常態相符，但作為偏空訊號的解讀強度有限。

Ownership：機構持股 73.66% (2,800 家機構)，內部人持股 0.095%。目前為單點快照，無法判斷機構集中度的趨勢方向。

## Net sentiment score

- 分析師面：中性偏保守 (Hold 主導，近三個月 Sell 類微增)。
- 內部人面：偏空 (6 個月淨賣出約 $2.19M，零公開買入，但多為小額例行交易)。
- 散戶面：無資料。
- 綜合：**中性偏空**，信心 **低**。信心低的原因是散戶來源全數缺失，以及分析師評等日期多數無法驗證。

Divergence flag：**無法判定**。散戶傾向未取得，因此無從比對與分析師傾向是否相反。內部人淨賣與分析師中性之間有輕微分歧，但這不等同於散戶與分析師的背離。

## 資料缺口與待辦
1. api.stocktwits.com 需加入 session 允許網域後重試。
2. Reddit 公開 JSON 端點目前無法存取，需確認網路設定或改用其他來源。
3. Yahoo Finance 端點 (fc.yahoo.com、query2/query1.finance.yahoo.com、guce.yahoo.com) 因代理 403 被拒，recommendations 與 insider 資料由 pipeline/tools/yf 取得但仍顯示 cookie/crumb 失敗；數值可用，但建議與 Yahoo 網頁版交叉核對。
4. 機構持股趨勢需要歷史季度資料，目前工具僅提供快照。

SENTIMENT REPORT COMPLETE
