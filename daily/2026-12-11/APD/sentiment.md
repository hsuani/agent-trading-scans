# Sentiment — APD as of 2026-12-11

資料說明：Yahoo / cnyes / Reddit / StockTwits 在本沙盒皆被 egress proxy 阻擋；analyst 與 insider 數據來自 `pipeline/tools/yf` 的 repo cache（prices/yf/），零售社群數據無法取得，以 WebSearch 補充的新聞與分析師文章日期不一、部分疑似自動生成頁面，列為低可信度。

## Analyst consensus

| 評級 | 0m（最新） | -1m | -2m | -3m |
|---|---|---|---|---|
| Strong Buy | 4 | 4 | 4 | 4 |
| Buy | 11 | 11 | 11 | 11 |
| Hold | 9 | 9 | 8 | 7 |
| Sell | 0 | 0 | 0 | 0 |
| Strong Sell | 0 | 0 | 0 | 0 |

最新分布：**15 buy（含 4 strong buy）/ 9 hold / 0 sell**，共 24 家。買進評級占比約 62.5%，無賣出評級。近四個月 buy 家數不變，hold 由 7 增至 9，評級整體未向看多方向升級，但也沒有降級成賣出。

近期動向（WebSearch，日期多不可驗證）：
- J.P. Morgan 升評 Overweight，目標價由 280 升至 310，理由為 helium 價格回升（來源記載時間不明）。
- Deutsche Bank 目標價由 285 降至 255，維持 Hold。
- Argus 目標價降至 265（自 317），維持 Buy；另有一則相互矛盾的 Argus 降評至 Neutral、目標 250 的報導，兩則日期皆不清，無法確認哪則為最新。
- BofA 降評至 Neutral、目標 350（無日期）。
- Bernstein 維持 Outperform、目標 320，認為股價跌幅屬 overreaction。
- Mizuho 目標價由 300 降至 290（日期不明）。
- 注意：某些搜尋結果中的「December 2026」日期與本次掃描日期的關係無法核實，上述動向以「方向」參考，不作為精確事件日期。

目標價區間：來源提到的平均目標價從約 304 到 336 不等（各來源基準日不同，彼此不一致）。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE，沙盒封鎖 reddit 網域，未重試。
- StockTwits：DATA_UNAVAILABLE，同上。
- X / 社群搜尋：WebSearch 未找到與 APD 相關的近期 Reddit 或 X 貼文，無法估算提及量與情緒傾向。
- 新聞與專業媒體偏向審慎正面：Bernstein、J.P. Morgan 等仍看多；另有報導指出近期財報有 beat 但同時也有獲利指引下修，整體情緒「謹慎而非極度看多」。Benzinga / Finimize 等來源指 valuation 高於自身五年平均（約 5.23x）。
- 主題（來自新聞而非零售）：
  - helium 價格回升與 helium 需求疲軟之間的拉鋸，FY 2025 營收下降主要歸因於資產剝離與 helium 需求。
  - NEOM Green Hydrogen 相關：Yara 洽談再生氨行銷權，預計 2026 年簽約、2027 年初步供應。
  - 股價自 52 週高點回落的疑慮（Robinhood 所列 52 週區間約 229–315，各來源日期不一，僅作參考）。
- 零售聲量：無法量化，記為 DATA_UNAVAILABLE。

## Insider activity

6 個月窗口（2026-06-11 至 2026-12-11）：**淨買入 $0；賣出 約 $0.91M（$905,505）**。

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額（USD） |
|---|---|---|---|---|---|
| 2026-12-04 | Melissa N. Schaeffer | CFO | 賣出 @ 320.15 | 2,383 | $0.76M |
| 2026-11-16 | Kurt Lefevere | Officer | 賣出 @ 316.86 | 450 | $0.14M |

窗口外但值得注意：
- 2026-02-12，Mantle Ridge, L.P.（10% 以上持股者）賣出 70,175 股 @ 284.21，約 $19.9M；另有 1,759 股贈與。
- 2026-05-01，CFO Schaeffer 賣出 2,714 股 @ 303.76，約 $0.82M。

觀察：
- 近六個月的內部人交易以賣出為主，且集中於 CFO 與一位 Officer，金額不大；未見 CEO（Eduardo F. Menezes）或董事的公開市場買入。
- 其餘大多為 12 月獎勵股（Grant），屬例行性質，不應視為看多或看空訊號。
- 2025-04 有董事 Andrew W. Evans 小額買入 5 股，金額可忽略。
- 整體內部人信號偏弱空（賣多買零），但賣出金額相對公司規模小，屬低強度訊號。

## Ownership shifts

- 機構持股 94.5%（float 持股 96.4%），機構家數 2,251。
- 內部人持股 1.9%。
- 大股東變動：Mantle Ridge 於 2026-02 大幅減碼（上述賣出），是 10% 以上持股者的重要變化；本次 yf 未提供季度機構持股變動序列，無法判斷機構淨流向趨勢，記為 DATA_UNAVAILABLE（趨勢部分）。

## Net sentiment score

**Composite: neutral（信心：低）**

- 分析師面：偏正面但未明顯升溫（15 buy / 9 hold / 0 sell，hold 近四個月增加 2 家）。
- 內部人面：偏弱（窗口內純賣出，但金額小）。
- 零售面：無資料（Reddit / StockTwits 封鎖，X 無可用結果）。
- 綜合以上，三面中僅一面有可靠數據，故合成結論為中性，信心低。

Divergence flag: **無法判定（no）**。零售端缺資料，無法比較零售傾向與分析師傾向是否相反。若後續取得零售數據，可再評估是否與分析師的偏多傾向背離。

SENTIMENT REPORT COMPLETE
