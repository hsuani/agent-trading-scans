# Sentiment — SH as of 2026-12-12

> 標的性質：ProShares Short S&P 500 (SH)，為 -1x 反向 S&P 500 ETF。無分析師評級、無內部人交易、無股東結構資料，故略過 insider 與 major_holders 分析。本報告改以「市場恐慌 / 貪婪情緒」與「反向 ETF 持有者情緒」為主軸，延續 2026-12-06 報告框架並更新至最新數據。

## Analyst consensus
不適用。`pipeline/tools/yf.py SH recommendations / rec_summary` 即時查詢與本機快取 (`prices/yf/SH.json`，更新於 2026-12-11T11:15 UTC) 均回傳空陣列。Yahoo 即時連線受 session 網路白名單阻擋 (query2.finance.yahoo.com / guce.yahoo.com / fc.yahoo.com 403)，快取亦無歷史評等資料。SH 為 ETF，本身不會有分析師覆蓋，此為預期結果而非資料缺失。

## Retail social
- Reddit (r/wallstreetbets, r/stocks)：資料無法取得。WebFetch 回傳「unable to fetch from www.reddit.com」(session 網路白名單未放行)。
- StockTwits：資料無法取得。`api.stocktwits.com` DNS 無法解析 (ENOTFOUND)，依規定軟失敗，未重試。
- WebSearch 替代訊號 (非 SH 專屬貼文統計，為新聞/評論層面推估的散戶情緒)：
  - IBTimes 報導引用 Vanda Research：散戶仍持續買入 AI 相關個股，但同步透過選擇權與反向 ETF 增加下檔保護，與過去「無腦逢低買進」行為已有差異 — 顯示散戶對沖意願上升，對 SH 類工具偏正面。
  - 247wallst (2026-09，較舊但仍具參考性) 指出 SH 是「免保證金帳戶做空 S&P 500 最受歡迎工具」，反映其散戶使用者基礎穩定。
  - SwingTradeBot (2026-12-04) 發文推薦 SH、SPDN 作為「戰術性看空」工具，理由為預期 Fed 於 2027 年初升息；此說法屬促銷性質內容，未找到原始資料佐證，列為低信心。
  - 24/7 Wall St 提及 SPY 社群情緒分數由上週中性的 57.3 降至約 35/100 (日期未完全確認)，顯示散戶對大盤情緒轉弱，隱含對 SH 類反向工具relatively 正面。
- 散戶聲量 (buzz volume)：無法量化 (Reddit/StockTwits 均被阻擋)。
- 主要主題：散戶對沖需求上升、SH 作為免保證金放空工具的知名度持續存在、但多數 SH 專屬資料仍需依賴市場層級代理指標。

## 市場恐慌 / 貪婪代理指標 (非 SH 專屬，但為反向 ETF 情緒的最佳可得替代訊號)

| 日期 | 指標 | 數值 | 來源 | 備註 |
|---|---|---|---|---|
| 2026-11-20 | CNN Fear & Greed | 9.7 (極度恐慌) | The Kobeissi Letter / 247wallst | 2025年 以來低點之一；VIX 同日觸及 ~40 高點 |
| 2026-12-01 | VIX | 19.26 (單日 -12.3%) | 247wallst | 恐慌快速消退 |
| 2026-12-02 | VIX | ~18 | 多家媒體 | 延續消退趨勢 |
| 2026-12-09 | VIX | 22.71 (較 50 日均高 ~12%) | InsiderFinance | 自 12/1-12/2 低點反彈 |
| 2026-12-09 | InsiderFinance Fear & Greed | 21 (極度恐慌區間) | InsiderFinance | 與 CNN 版本指標不同源，不可直接比較數值，但方向一致：恐慌從消退轉為回升 |

解讀：恐慌情緒並非單向消退，而是在 12 月初短暫降溫後 (VIX ~18-19) 於 12/9 再度回升至 22.71，Fear & Greed 代理指標回到極度恐慌區間 (21)。此與同日 `market.md` 所述 SH 於 12-10 以 $35.27 收盤、突破 $33.5–$34.4 整理區間上緣的技術面走勢方向一致 — SH 為反向 ETF，S&P 500 走弱/恐慌上升時 SH 理論上同步走強，兩組獨立資料 (情緒代理指標 vs 價格技術面) 互相驗證，可信度中等偏高。

## 基金規模與流量 (ETF 替代數據)

| 項目 | 數值 | 來源 | 備註 |
|---|---|---|---|
| 淨資產 (netAssets) | $924,654,780 (約 $924.65M) | 本機快取 `prices/yf/SH.json`，更新於 2026-12-11 | 本報告採用此數值為主，因來源單一且更新時間最接近分析日 |
| NAV | $35.2621 | 同上快取 | 與 `market.md` 所載收盤價 $35.27 (12-10) 高度一致，交叉驗證價格資料可信 |
| 股息率 (yield) | 3.76% | 同上快取 | 反向 ETF 的配息通常來自衍生品/現金頭寸利息 |
| 淨資產 (對照) | $911.3M | ProShares 官網 (無日期標註) | 與主要數值相差約 1.4%，差距在合理誤差範圍 |
| 淨資產 (對照) | $1.04B | Yahoo UK，標註 12/02/2026 | 與主要數值相差約 12.5%，日期較早，可能反映月初市場波動下的資產規模變化 |
| 一年基金淨流入 | +$186.36M (TradingView，日期未標註) | TradingView | 單一來源，日期不明，列為低信心佐證 |
| 10 年期累計表現 | SH -74%，SPY +258% (截至 2026-09 文章引用 2026-05-31 申報資料) | 247wallst | 僅說明反向 ETF 長期結構性損耗 (daily rebalancing decay)，非短期情緒訊號 |

換算備註：主要淨資產數值與對照數值差距 1.4%–12.5%，較 2026-12-06 報告 (19% 差距) 已有改善，NAV 與市場價格交叉一致，資料可信度較上次提升。

## Insider activity
不適用（ETF，無內部人申報）。`pipeline/tools/yf.py SH insider` 即時與快取均回傳空陣列，符合預期。

## Ownership shifts
不適用（依任務指示略過 major_holders；ETF 持有者結構不納入本報告）。`inst_holders` 快取同為空陣列。

## Net sentiment score
Composite：**neutral-偏多 (neutral-bullish)**，信心：中低

依據：
- 恐慌情緒代理指標 (VIX、Fear & Greed) 在 12 月初短暫消退後，於 12/9 再度回升至極度恐慌區間，方向有利於 SH (做空 S&P 500) 的持有情緒，與 `market.md` 的技術面突破方向一致。
- 散戶層面出現「邊買 AI 邊避險」的訊號 (IBTimes/Vanda Research)，顯示部分資金正轉向反向 ETF / 選擇權保護，對 SH 資金流向偏正面，但無法量化規模。
- SH 專屬的 Reddit/StockTwits 資料持續缺失，散戶聲量與直接情緒傾向仍無法驗證，拉低整體信心。
- 基金規模與 NAV 數據本次交叉驗證一致性提升 (NAV 與市場價格誤差 <0.1%)，但不同來源的淨資產仍有 1.4%–12.5% 差距，需持續留意。
- SH 作為 -1x 反向 ETF 有長期結構性損耗 (10 年 -74%)，此為工具本質而非情緒訊號，不影響本次短期評分但應在任何部位規劃中考慮。

Divergence flag：**no / 不適用**。SH 無分析師評級，無法與散戶傾向比較。

資料缺口與後續建議：
1. Reddit 與 StockTwits 仍被封鎖 (www.reddit.com 無法連線；api.stocktwits.com DNS 無法解析)，需在 session 網路設定中放行後重跑以取得真正的 SH 專屬散戶情緒樣本。
2. yfinance 的 recommendations、rec_summary、insider、major_holders 持續因 Yahoo 連線被 403 阻擋而回傳空值 (ETF 本質上亦不適用分析師評等，此點非資料缺陷)。
3. 基金流量數據建議改以 ProShares 官網或 Trackinsight 的原始、帶日期的流量表為準，目前 TradingView 的 +$186.36M 一年流量數字缺乏日期標註，可信度有限。
4. SwingTradeBot 的 Fed 升息預期說法 (2027 年初) 未找到原始資料佐證，後續若需引用應追溯至 Fed 官方聲明或主要財經媒體原始報導。
5. 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
