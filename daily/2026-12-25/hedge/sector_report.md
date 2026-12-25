# Sector report — hedge as of 2026-12-25

四檔皆為 Phase-1-only 的 ETF 工具,未經辯論,final_decision 均為 HOLD。價格為 2026-12-23 收盤。排序是對「避險定價是否合理」的判斷,不是買進建議。

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | 應勝過 | Horizon | Trigger |
|------|--------|---------|------------|-----|--------|---------|---------|
| 1 | UUP | HOLD | n/a | n/a | 無 | n/a | 站回 MA20 $30.02 轉強;收盤跌破 MA50 $29.52 轉弱 |
| 2 | SH | HOLD | n/a | n/a | 無 | n/a | 放量收復 $33.58–33.72;跌破 $33.27 再轉弱 |
| 3 | TLT | HOLD | n/a | n/a | 無 | n/a | 突破 $82.8 轉強;收盤跌破 $79.11 轉弱 |
| 4 | GLD | HOLD | n/a | n/a | 無 | n/a | 收復 MA50 $352.54;跌破 $313.96 轉弱 |

Conviction、R:R、Horizon 在 final_decision.md 未提供;Trigger 取自各檔 market.md。

## 避險定價是否合理
總體環境:Fed 於 12-09 升息至 4.00–4.25%,點陣圖偏鷹;30 年期殖利率約 5.37–5.41%;S&P 500 於 12-21 收 7,349.16,連漲四日。

| Ticker | 防什麼 | 定價判斷 | 依據 |
|---|---|---|---|
| UUP | 偏鷹 Fed、利差擴大 | 合理偏滿 | 高於 MA200 4.7%,距 52 週高點僅 2.6%;1 月再升息機率約 73%,利多已部分計價 |
| SH | 美股下跌 | 無法判定便宜與否 | beta -0.92,是四檔中唯一直接對沖美股者;距 52 週低點 5.5%,但費用率 0.88%、有日度重設損耗,且 12-11 後無 VIX 資料 |
| TLT | 成長衰退、殖利率回落 | 大致合理,現階段避險效果存疑 | 殖利率已高,20 年期標售需求強(投標倍數 2.80);但價格低於三條均線,通膨與升息衝擊時會與股市同跌 |
| GLD | 貨幣信用、地緣風險 | 已大幅修正,尚無止跌確認 | 距 52 週高點 -35.0%,均線空頭排列;央行 Q3 買金 321 噸為支撐,利率走高為主要壓力 |

## Consensus top pick
本期無首選。Why: 四檔皆為 HOLD,沒有 BUY。

## Pairs trade idea
無。四檔 gate.json 的 stance 皆為 null,沒有 LONG 對 SHORT_OR_AVOID 的組合。

## 被 gate 改為 HOLD
- 無(四檔原始判定即為 HOLD,fails 皆為空)

## 本次未掃描
- 無。本次指定的 GLD、TLT、UUP、SH 均已掃描。

## Sector-wide observations
- **Common catalyst**:2027-01-08 非農(日期未經官方核對)、01-13 CPI、01-26/27 FOMC。數據偏強有利 UUP,不利 TLT 與 GLD;對 SH 的方向不確定。
- **Common risk**:Fed 轉鴿會使 UUP 回吐,同時有利 TLT 與 GLD。
- **Crowding**:UUP 較需留意,DXY 至 12-18 已連漲八週。SH 截至 12-09 的一個月淨流入約 $136M。GLD 12-21 的流入金額有 1.66 億與 16.6 億美元兩種說法,不採用。
- **Correlation cluster**:依利率驅動的定性判斷,TLT 與 GLD 同受高利率壓抑,不宜視為兩個獨立避險;UUP 方向相反。未計算相關係數。

**訊號可信度提醒(推論,待發行商配息公告確認)**
- UUP:12-21 單日跌約 2.6%,但 DXY 12-18 約 106.3–106.5、12-22 約 106.1,變動小得多。去年除息日為 12-22、每股 $0.93,yield 欄位為 3.11%,這次下跌可能主要是年度除息。若屬實,「跌破 MA20、MACD 轉弱」被高估。
- SH:前收有 $33.96 與 $33.63 兩個數字,差 $0.33,也可能是除息調整。若屬實,12-23 的 -1.7% 與跌破均線的訊號同樣被放大。

**資料衝突**:SH 的 AUM 有 $924.7M 與 $1.13B 兩種數字;GLD 3 個月報酬有 -15.4%(ta)與 -20.02%(yfinance)兩種。12-23 PCE 結果未取得。

## Sector risk budget
Recommended sector exposure cap given correlation: 10% NAV.

此為判斷值,非模型輸出。TLT 與 GLD 合計建議不超過 4% NAV。四檔皆為 HOLD,上限不代表應建立新部位;若目的是對沖美股下跌,SH 最直接,但只適合短期持有。

SECTOR REPORT COMPLETE
