# Sentiment — 1519.TW 華城電機 (Fortune Electric) as of 2026-12-15

資料說明：Yahoo 即時端點在本環境被擋（403 / ConnectionError），analyst、insider、holders 皆取自 repo cache `prices/yf/1519.TW.json`（refreshed 2026-12-14 09:43 UTC）。Reddit、StockTwits 無法直接取得；散戶面以 WebSearch 摘要替代。下列價格與部分數據彼此不一致，已於各節標註。

## Analyst consensus
8 家分析師：3 strongBuy / 5 buy / 0 hold / 0 sell（rec_summary 與 recommendations 皆為此分布，0m、-1m、-2m 三個時點完全相同，代表近兩個月評等無變動）。

- 目標價（cache，8 家）：平均 878.9 TWD、中位數 930.0 TWD、最高 1,000 TWD、最低 720 TWD。
- 以 cache 現價 485.5 TWD 計，平均目標價隱含上行約 +81%；但現價本身有爭議（見下方）。
- 近期動態（WebSearch 來源，未見於 yf 歷史評等）：Citi 2026-04-20 升為 Buy、目標價 980 TWD；2026-03 某本土投顧目標價由 1,000 上調至 1,050 TWD；2026-08 法人維持正向、目標價 980 TWD，並提到在手訂單超過 200 億 TWD、能見度延伸至 2029。
- 目標價來源時點不一（2025-12 至 2026-08），Investing.com 頁面顯示 5 至 6 家平均目標價約 963.6 TWD，與 cache 的 878.9 TWD 不同，建議以最新券商報告為準。
- 最近一季（earnings 2026-11-12）EPS 實際 4.54 vs 預估 3.63，超出 +25.0%；前兩季分別 -6.6%（2026-08）、-12.8%（2026-05）未達預期。

## Retail social
- Reddit：無法取得（r/wallstreetbets、r/stocks 不在可用來源內，WebSearch 未回傳相關討論串）。
- StockTwits / X：無法取得 StockTwits 串流；WebSearch 未找到近期 X 貼文。
- PTT 股票版：搜尋僅找到一篇舊文（網址時間戳約 2024-04），標題為「1519 華城(空)」，論點為估值偏高、以台積電本益比作對照，屬看空。非近期資料，不計入現況。
- CMoney 社群摘要（時間不明，但較 PTT 新）：多空兩派並存。偏多方認為長線 AI 基礎建設題材與資金熱度回升；偏空方擔心短線風險、空方壓力，也有人認為本益比偏高、大戶於高檔獲利了結。
- 籌碼面（Goodinfo 片段，2026-12-11 快照，未能交叉驗證）：融資餘額約 20.4 萬張、融券約 1.0 萬張，當沖率約 62%，持股逾 1,000 張大戶合計約 67.6%。融資張數與 347.5M 股本相比量級偏大，數字可信度低，僅供參考。
- 董監持股約 1.3%，質押比例自 3.1% 升至 3.8%（2026-11 底，來源為 Goodinfo 片段，未交叉驗證）。
- 聲量：無法量化提及次數。以搜尋結果數量判斷，retail 討論量屬低至中等，且多為 CMoney 摘要與新聞，非原生社群大量發文。

- Themes：(1) AI 基礎建設與電網、重電族群題材（星際之門等大單）；(2) 估值（本益比）偏高與否；(3) 短線籌碼、大戶獲利了結與空方壓力；(4) 2026-11 財報超預期。

## Insider activity
Net 6mo：DATA_UNAVAILABLE。yf insider 回傳空陣列（live 與 cache 一致），無法判斷 CEO / CFO 或其他人的買賣方向與金額。
- 補充：Yahoo major_holders 顯示 insidersPercentHeld 46.4%，與 Goodinfo 董監持股約 1.3% 差距極大，兩者口徑不同（可能含大股東、法人代表），無法作為內部人買賣的依據。
- 質押比例上升（3.1% → 3.8%）為偏保守訊號，但來源未交叉驗證。

## Ownership shifts
- institutionsPercentHeld 13.18%、institutionsFloatPercentHeld 24.6%、institutionsCount 172（cache，時點不明）。
- inst_holders 為空，無法計算機構持股的季度變化趨勢：趨勢 DATA_UNAVAILABLE。
- 高度集中於大股東與大戶（Goodinfo 顯示千張以上大戶約 67.6%），散戶流通籌碼相對有限。

## 價格與估值基準（供交叉檢核）
- Cache 現價 485.5 TWD（前收 483.0），52 週區間 390.5 至 1,013.6 TWD。
- WebSearch 片段顯示股價 663 至 713 TWD、52 週區間 526 至 1,115 TWD，另有頁面 668 TWD（單日 -8%），時點不明。兩組價格差距很大，現價無法確定，本報告以 cache 為準並標示風險。
- 市值（cache 現價 × 股本）：約 1,687 億 TWD（168,696,250,368 TWD；股本 347,469,100 股）。
- Trailing EPS 15.28 TWD、trailing P/E 31.8x、forward P/E 20.7x（cache 內部一致：485.5 ÷ 15.28 ≈ 31.8）。
- 驗算：trailing EPS 15.28 × 347.5M 股 ≈ 53.1 億 TWD 歸屬淨利（年化口徑）；單季 EPS 4.54 × 347.5M ≈ 15.8 億 TWD。
- WebSearch 另有「2026-08-05 1.1:1 股票分割」之說法，cache 股本未見變化，無法確認，若屬實則歷史價格與股數口徑需重新對齊。

## Net sentiment score
Composite：**偏多（Bullish）**，信心 **中低**。
- 分析師面：強烈偏多（8/8 買進，無持有或賣出；平均目標價高於 cache 現價）。權重高，但目標價來源分散、時點不一，且現價存在衝突。
- 散戶面：中性偏分歧（多空並存，偏空論點以估值與籌碼為主；缺乏近期原生社群資料）。
- 內部人面：DATA_UNAVAILABLE。
- 機構面：持股約 13%，趨勢無資料，中性。
- 扣分因素：資料缺口（insider、Reddit、StockTwits、機構趨勢）、價格來源衝突、Goodinfo 籌碼數字可信度低。

Divergence flag：**弱分歧（部分）**。分析師強烈偏多，散戶摘要中估值與短線籌碼偏空論點存在，但散戶整體並非明確看空，未達典型「散戶與分析師方向相反」的強分歧標準。

## 指標表 (Metrics)

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 分析師評等分布 | 3 strongBuy / 5 buy / 0 hold / 0 sell | 家數，8 家 |
| 買進比例 | 100% | 買進（含 strongBuy）/ 總家數 |
| 平均目標價（cache） | 878.9 | TWD |
| 中位數目標價 | 930.0 | TWD |
| 目標價區間 | 720 至 1,000 | TWD |
| 平均目標價隱含上行（以 485.5） | +81% | 價格來源待確認 |
| 近兩月評等變動 | 無 | 0m / -1m / -2m 相同 |
| 最近一季 EPS 驚喜 | +25.0% | 實際 4.54 vs 預估 3.63（2026-11-12） |
| 內部人淨買賣 6mo | DATA_UNAVAILABLE | 億 TWD（無資料） |
| 董監持股 | 約 1.3% | Goodinfo 片段，未驗證 |
| 董監質押比例 | 3.8%（前期 3.1%） | Goodinfo 片段，未驗證 |
| 機構持股比例 | 13.18% | Yahoo，時點不明 |
| 機構家數 | 172 | 家 |
| 機構趨勢 | DATA_UNAVAILABLE | 季度變化 |
| 融資餘額 | 約 20.4 萬 | 張（2026-12-11，量級存疑） |
| 當沖率 | 約 62% | Goodinfo 片段 |
| 市值 | 約 1,687 | 億 TWD（485.5 × 347.5M 股） |
| Trailing P/E | 31.8 | x |
| Forward P/E | 20.7 | x |
| Reddit 提及量 | DATA_UNAVAILABLE | 無資料 |
| StockTwits / X 聲量 | DATA_UNAVAILABLE | 無資料 |
| 散戶傾向 | 中性（多空並存） | 定性 |
| 綜合情緒 | 偏多，信心中低 | 含資料缺口 |
| 分歧旗標 | 弱分歧（部分） | 散戶估值與籌碼偏空論點 |

SENTIMENT REPORT COMPLETE
