# 情緒分析 — 3363.TWO 上詮光纖通信 (as of 2026-12-13)

資料時效聲明: 本次 Yahoo Finance 與 Reddit/StockTwits 的即時請求多數失敗 (proxy 403 / DNS 無法解析)，部分數據可能來自 repo cache，未經交叉驗證。WebSearch 結果的新聞快照集中在 2026 年 7 月至 9 月，距分析日已有數月落差，僅能作為背景參考，不代表當下情緒。

## 分析師共識 (Analyst consensus)

目前覆蓋家數極少，`rec_summary` 顯示 3 家分析師:
- 0m (目前): strongBuy 1 / buy 1 / hold 1 / sell 0 / strongSell 0
- -1m: strongBuy 1 / buy 1 / hold 1 (與目前相同)
- -2m: strongBuy 2 / buy 1 / hold 0 / sell 0 / strongSell 0

近期動向: 約兩個月前的 -2m 快照中有一家 strongBuy 在 -1m 轉為 hold，屬於一次評等下調。目標價資料未取得。

`recommendations` 子命令回傳內容與 `rec_summary` 相同，未見個別券商的評等變動明細與日期，因此無法確認是哪家機構調整，也無法判斷目標價變化。

## 機構持股與資金流 (Institutional ownership & flow)

- 內部人持股 (insidersPercentHeld): 26.4%
- 機構持股 (institutionsPercentHeld): 11.0%
- 機構持股占浮通股數 (institutionsFloatPercentHeld): 15.0%
- 機構持有家數 (institutionsCount): 35

解讀: 內部人持股比重高，機構持股比例偏低，浮通股中機構占比不高。`major_holders` 與 `inst_holders` 皆為快照值，缺乏季度比較，無法判斷機構持股趨勢是增加或減少。

## 內部人交易 (Insider transactions)

`insider` 子命令回傳空資料，過去 6 個月無可用內部人買賣紀錄。這不等於無交易，可能是資料來源缺漏，應視為 DATA_UNAVAILABLE。

## 散戶與社群情緒 (Retail / social sentiment)

- Reddit (r/wallstreetbets, r/stocks): 本次 WebFetch 遭拒 (無法連線 www.reddit.com)，DATA_UNAVAILABLE。
- StockTwits: `api.stocktwits.com` DNS 無法解析，DATA_UNAVAILABLE。需於 session 網路設定中允許該網域。
- PTT / 新聞網站 (WebSearch 結果，時間點不一):
  - PTT 股版 7 月一則情報貼文提到上詮因股價與交易量達櫃買中心注意交易標準而公告，留言多為看多或調侃語氣，有人預期 2027 年獲利大幅成長，也有人質疑基本面。
  - 9 月時報報導以「通網股」形式提到 FAU (光纖主動元件) 放量、Q4 營運看俏，同期亦有股價單周下跌的報導。
  - 社群討論偏向看多題材 (光通訊、FAU 擴產)，但對獲利穩定性有疑慮。樣本量少，無法量化提及次數或與歷史基準比較。

代表性觀點 (摘錄，少於 15 字): 「2027 年獲利大幅成長」(PTT 留言大意)，以及對獲利穩定性的質疑。

主要主題 (Themes):
1. FAU 產能擴張與光通訊題材
2. 獲利是否轉正 (自結 EPS 微幅為正或轉虧的說法不一)
3. 股價波動與櫃買中心注意交易標準

## 營運背景補充 (來自搜尋結果，非情緒指標)

- 營收波動大: 5 月年減 24.81%，7 月營收約 1.71 億 TWD，年增 12.09%，月增 8.51%。
- 獲利: 搜尋結果對 Q3 自結 EPS 的描述為每股虧 0.06 元，6 月自結 EPS 約 0.01 元，兩者時點與口徑需進一步確認。
- 資本支出: 公告新增約 21.9 億 TWD 資本支出擴充 FAU 產線。

## 綜合情緒評分 (Net sentiment score)

| 面向 | 訊號 | 強度 / 可信度 |
|---|---|---|
| 分析師 | 偏多但有轉弱跡象 (3 家，1 家由 strongBuy 轉 hold) | 低 (覆蓋極少) |
| 機構持股 | 持股比例低，趨勢未知 | 低 (缺乏時序) |
| 內部人 | DATA_UNAVAILABLE | 無 |
| 散戶/社群 | 偏多題材但對獲利存疑 | 低 (樣本少、時效舊) |

綜合: **中性 (neutral)**，信心 **低**。

分析師與散戶的傾向大致同向 (皆偏多題材)，但兩者都基於小樣本與過時資料，且分析師近期有一次下調，故不將此判定為強訊號。

分歧旗標 (Divergence flag): **否**。目前無證據顯示散戶傾向與分析師傾向相反。若日後取得 Reddit/StockTwits 即時資料，應重新檢查。

## 摘要表

| 項目 | 結果 | 狀態 |
|---|---|---|
| 分析師評等 (0m) | 2 買入 / 1 持有 / 0 賣出 | 有資料 (覆蓋 3 家) |
| 近期評等變動 | 1 家 strongBuy → hold (約 -1m 至 0m) | 有資料 (券商未知) |
| 目標價變動 | 無資料 | DATA_UNAVAILABLE |
| 機構持股比例 | 11.0% (浮通 15.0%) | 有資料 (快照) |
| 機構家數 | 35 | 有資料 (快照) |
| 內部人持股 | 26.4% | 有資料 (快照) |
| 內部人交易 (6 個月) | 無紀錄 | DATA_UNAVAILABLE |
| Reddit 情緒 | 無法存取 | DATA_UNAVAILABLE |
| StockTwits 情緒 | 無法存取 | DATA_UNAVAILABLE |
| PTT / 新聞情緒 | 偏多題材，對獲利存疑 | 有資料 (時效舊) |
| 綜合情緒 | 中性 | 信心低 |
| 分歧旗標 | 否 | — |

SENTIMENT REPORT COMPLETE
