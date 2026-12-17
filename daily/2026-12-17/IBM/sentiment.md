# Sentiment — IBM as of 2026-12-17

## 分析師共識 (Analyst consensus)

截至 2026-12-17，Yahoo rec_summary (period 0m) 顯示 26 位分析師評等分布為 **13 buy（含 3 strong buy）/ 11 hold / 2 sell（含 1 strong sell）**，換算約 50% buy、42% hold、8% sell。與三個月前（-3m）相比，buy 由 12 增為 13、hold 由 10 增為 11、sell 維持 2，整體偏向未見明顯翻轉，評等結構略為改善。

評等變動方面，rec_summary 僅提供彙總計數，工具未回傳逐家券商的 upgrade/downgrade 明細，因此無法確認近期個別券商的評等異動日期。網路搜尋出現的零散資訊包括：Citi 將目標價調至 $375（報導以量子策略為理由）、Goldman 認為 2027 年可能受惠於後量子安全（post-quantum security）題材、UBS 有升評報導（日期不明）、Jefferies 目標價 $370（屬較舊資料）。Fintel 彙整的一年期平均目標價為 $256.74。這些價格目標分散度大，且多數來源日期不明，僅供參考，不應當作精確共識。

資料一致性提醒：TipRanks（經 Finbold 於 12-15 報導）給出 13 positive / 7 hold / 0 sell 的「Moderate Buy」，與 Yahoo rec_summary 的 hold 與 sell 數字不同；Yahoo 相關文章亦提到 10 個 Strong Buy，與 rec_summary 的 strongBuy=3 不一致。兩邊的統計口徑（是否含舊評等、是否計入 strong 分級）不同，本報告以 yf 工具回傳的 rec_summary 為主要依據。

## 散戶社群 (Retail social)

- **Reddit**: `reddit.com` 直接請求在本沙盒被 proxy 封鎖，依規定不重試，改以 WebSearch 取得間接資訊。最相關的是 Axios 於 2026-06-02 的報導，指出 IBM 在 r/wallstreetbets 的提及量明顯上升，伴隨大量買入 call 選擇權，標題將 IBM 稱為新興 meme stock。此為 6 月資料，無 12 月 Reddit 直接樣本，因此無法給出 12 月的 Reddit 多空比。
- **StockTwits / X / 新聞**: `api.stocktwits.com` 同樣無法直接存取。透過搜尋結果的 StockTwits 新聞摘要，多篇文章描述 IBM 在量子題材推動期間的散戶情緒為 "extremely bullish"。StockTwits 相關文章的標題語氣偏向正面，例如 "Retail Says 'Big Deal'"（AMD 與 IBM 合作建置混合量子超級電腦）。另有報導指 StockTwits 上 IBM 的情緒在過去一個月維持在極度看多區間，且 12 月股價累計上漲約 11%，年初至今仍下跌約 7%。這些數字來自二手摘要，無法逐一核驗。
- **聲量 (buzz volume)**: 無精確提及次數。定性判斷：6 月題材高峰時聲量明顯高於平常；12 月資料顯示關注度回升，但未能找到可量化的 12 月提及量，只能標記為「中等偏高，定性」。
- **散戶傾向 (tilt)**: 偏多（bullish），信心中低，因為主要依據為二手新聞摘要而非原始貼文。

主要題材（themes）：
1. 量子運算（quantum）：宣布約 $10B 的大型量子電腦投資計畫（目標 2029）、獲得美國政府約 $1B 補助的報導，以及被視為 "first US quantum foundry" 的敘事。
2. 後量子安全（post-quantum security）：Goldman 與其他分析師提及的 2027 年潛在催化劑。
3. 合作與技術：與 AMD 合作的混合量子超級電腦、在一般 AMD 晶片上執行量子演算法的報導。
4. 風險面：Simply Wall St 於 12-15 提到 IBM 受到新的美國量子出口管制影響；StockStory 12-04 提醒 "1 reason to stay cautious"。

## 內部人交易 (Insider activity)

回顧期間 2026-06-17 至 2026-12-17（6 個月）的 yf insider 資料，可辨識的交易如下，金額單位為 USD：

- **買入（open market purchase）**：0 筆。2 月的董事買入（Miebach 約 $0.10M、Howard 約 $0.01M）位於回顧期間之外，不計入。
- **賣出**：1 筆有金額的賣出。2026-08-26，**THOMAS ROBERT DAVID**（Senior Vice President / Officer），25,000 股，價格 $230.32，總額約 **$5.76M**。
- **其他**：2026-07-01 ROBINSON ANNE（Officer）7,295 股，無金額欄位，性質不明，極可能為既有 RSU 或績效股歸屬，不應直接視為市場賣出；2026-06-04 FEHRING NICOLAS A.（Officer）400 股贈與，金額 0。
- 2 月的多筆 CEO（KRISHNA ARVIND）、CFO（KAVANAUGH JAMES J.）與其他高階主管交易，大多無金額，性質類似 award/vesting，且位於回顧期間之外。

**淨額 6 個月：買入 $0.00M，賣出約 $5.76M（僅一筆可量化的公開市場賣出）。** 無 CEO/CFO 買入或賣出的已知公開市場交易。整體內部人情緒偏弱（net selling），但規模相對 IBM 市值很小，且只有一筆可量化的賣出，解讀上應保守。

## 股權結構變化 (Ownership shifts)

- 機構持股比例 (institutionsPercentHeld)：**64.6%**；機構數量 4,298 家；內部人持股 0.16%。
- 前十大機構持股（最新 13F 報告期 2026-09-30）合計股數變化：按 pctChange 推算約 **-2.4%**，十家中 4 家增持、6 家減持。
  - Capital World Investors：-32.5%（減持最明顯）
  - Morgan Stanley：-3.0%
  - Vanguard Capital Management：+0.5%
  - Geode Capital Management：+2.1%
  - Bank of America：+4.8%
  - JPMorgan：-13.9%
- 判讀：前十大機構呈小幅淨減持，但幅度不大；機構持股集中度仍高，無明顯集中流入的跡象。資料為 2.5 個月前的 13F，Q4 報告尚未公布，時效性有限。

## 淨情緒評分 (Net sentiment score)

- **分析師**：偏多。50% buy 為主，評等結構穩定略改善，但價格目標分散，且存在資料來源不一致。
- **散戶**：偏多。來源為二手新聞摘要，無直接 Reddit/StockTwits 樣本，信心中低。
- **內部人**：偏弱。6 個月內僅一筆可量化賣出（約 $5.76M），無公開市場買入。
- **機構**：中性偏弱。前十大小幅減持，整體持股比例高且穩定。

**綜合評分：偏多（bullish-leaning），信心中低。** 主要支撐來自分析師評等結構與量子題材的散戶關注；扣分來自內部人賣出、機構小幅減持，以及散戶資料時效性不足。

**Divergence flag：否**（分析師與散戶皆偏多，方向一致）。但若將內部人與機構流向納入，則出現「外部看多、內部與機構偏謹慎」的分歧，值得後續階段追蹤。

## 資料限制 (Data limitations)

- yf.py 的 `ratings`、`holders` 不是有效子命令，實際使用 `rec_summary`、`recommendations`、`major_holders`、`inst_holders`、`insider`。`recommendations` 僅回傳與 rec_summary 相同的彙總計數，無逐筆評等明細。
- Yahoo 的 cookie/crumb 與 query2/guce/fc 主機被 proxy 封鎖，工具回傳內容未附明確的 source 標示，無法確認每筆資料是即時或快取。
- Reddit 與 StockTwits 直接 API 被封鎖，散戶部分僅能以 WebSearch 摘要替代。
- 12 月的直接散戶貼文樣本不足，散戶判斷以 6 月至 12 月的二手報導為主。
- 網路搜尋結果部分日期不明，已於上文標示。

## 來源（WebSearch）

- [IBM Stock Could Get Post-Quantum Security Boost In 2027, Goldman Says](https://stocktwits.com/news-articles/markets/equity/ibm-stock-could-get-post-quantum-security-boost-in-2027-goldman-says-amid-slew-of-bullish-calls-from-wall-street/cN58S2LR9yy)
- [Is Wall Street Bullish or Bearish on International Business Machines Stock?](https://finance.yahoo.com/news/wall-street-bullish-bearish-international-184117850.html)
- [Wall Street Has a Mixed Opinion in IBM (Finviz)](https://finviz.com/news/265308/wall-street-has-a-mixed-opinion-in-international-business-machines-ibm-heres-why)
- [Guess who's a meme stock now? IBM (Axios, 2026-06-02)](https://axios.com/2026/06/02/ibm-meme-stock-trump)
- [IBM Stock Hits 52-Week High, Citi Raises Price Target To $375](https://stocktwits.com/news-articles/markets/equity/ibm-stock-hits-52-week-high-citi-raises-price-target-to-375-on-quantum-push/cZ00XlqReDj)
- [AMD, IBM Team Up To Build Hybrid Quantum Supercomputers: Retail Says 'Big Deal'](https://stocktwits.com/news-articles/markets/equity/amd-ibm-team-up/chsHHrgRdji)
- [IBM Stock Rallies On Trump Administration's $1B Grant](https://stocktwits.com/news-articles/markets/equity/ibm-stock-rallies-on-trump-administration-s-1-b-grant-analysts-say-big-blue-could-become-first-u-s-quantum-foundry/cZgbCCeRe8z)
- [2 Reasons to watch IBM and 1 to stay cautious (StockStory)](https://stockstory.org/us/stocks/nyse/ibm/news/buy-or-sell/2-reasons-to-watch-ibm-and-1-to-stay-cautious)
- [Fintel IBM](https://fintel.io/s/us/IBM)

## 指標表 (Metrics table)

| 指標 | 數值 | 單位 / 說明 |
|---|---|---|
| 分析師 buy 比例 | 50% (13/26) | 含 3 strong buy，rec_summary 0m |
| 分析師 hold 比例 | 42% (11/26) | 三個月前 10/24 |
| 分析師 sell 比例 | 8% (2/26) | 含 1 strong sell，三個月前不變 |
| 評等結構趨勢 | 小幅改善 | buy +1、hold +1、sell 持平（-3m 對比） |
| 一年期平均目標價 | $256.74 | Fintel 彙整，來源不一 |
| 內部人 6 個月淨額 | 買入 $0.00M / 賣出 約 $5.76M | USD，僅一筆可量化公開市場賣出 |
| 機構持股比例 | 64.6% | 機構持股數 4,298 家 |
| 前十大機構淨股數變化 | 約 -2.4% | 13F 報告期 2026-09-30，4 增 6 減 |
| 機構資金流向 | 小幅流出（定性） | 前十大淨減持，時效 2.5 個月前 |
| 散戶情緒 | 偏多（bullish），信心中低 | 二手新聞摘要，無直接 Reddit/StockTwits 樣本 |
| 散戶聲量 | 中等偏高（定性） | 無精確提及次數 |
| 綜合情緒 | 偏多，信心中低 | Divergence flag：否（分析師與散戶同向） |

SENTIMENT REPORT COMPLETE
