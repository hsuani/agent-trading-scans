# News — MSFT as of 2026-11-30

資料狀態說明: `pipeline/tools/yf MSFT news` 回傳 proxy 403 (CONNECT tunnel failed), 本次無法取得 yfinance 新聞清單, 改以 WebSearch 補足。近 14 日公司級新聞覆蓋偏薄, 多數結果為背景資料或單一來源, 已在各條標註可信度。`info` 指令正常, 價格與估值數據取自該處 (最新為 2026-11-27 收盤, cache 時間 2026-11-29)。

## 基本面與價格快照 (來源: yf info)

| 項目 | 數值 | 單位 / 備註 |
|---|---|---|
| 收盤價 (2026-11-27) | 492.85 USD | 當日 +0.60% |
| 52 週區間 | 349.20 – 559.15 USD | 距高點約 -11.9% |
| 50 日 / 200 日均線 | 519.45 / 445.33 USD | 股價低於 50 日, 高於 200 日 |
| 市值 | 3,660 B USD | 約 3.66 T USD |
| 近 12 月營收 | 346.4 B USD | 成長 +18.8% |
| 近 12 月淨利 (普通股) | 142.6 B USD | 驗算: EPS 19.16 × 流通股 7.43 B ≈ 142.3 B, 一致 |
| 分析師目標價 (平均 / 最低 / 最高) | 637.4 / 440 / 870 USD | 54 位分析師, 平均評級 1.34 (Strong Buy) |
| Forward P/E | 20.3x | Trailing P/E 25.7x |

## Top company-specific headlines (last 14d)
- 2026-11-12 至 11-13 — Microsoft 365 全球性中斷, Outlook、Teams、Copilot 與部分 Azure 服務受影響; Downdetector 回報 Outlook 超過 13 萬筆障礙通報, 地區擴及約 74 國 (BleepingComputer / TechRepublic / helpdeskgeek, 多來源一致). Impact: bearish (小幅)。SLA 與企業信任受損, 但財務影響有限; 微軟初步事後報告指向網路閘道層, 13 日前後仍有「恢復中」與「已恢復」兩種說法, 需以 Service Health 最終報告確認。
- 2026-11-20 — Mizuho 重申 Buy, 目標價 640 USD (WebSearch 多家整理引用). Impact: bullish. 券商維持評級, 對股價支撐有限但有利於情緒面。
- 日期未確認 (約 11 月) — UBS 維持 Buy, 目標價 650 USD (單一來源). Impact: bullish (低可信度日期)。
- 日期未確認 (約 11 月中下旬) — 據一則來源, Anthropic 最新文件揭露與微軟在 2026-11 至 2033-06 間承諾支出至少 449 億 USD (44.9 B USD). Impact: bullish if 屬實, 但僅單一來源, 未交叉驗證, 不應作為主要論據。
- 2026-11-18 — 搜尋結果出現「Microsoft / NVIDIA / Anthropic 策略合作」, 但查證後確認該公告為 2025-11-18 (Anthropic 承諾向 Azure 採購 300 億 USD 算力), 非 2026 年新聞, 本報告不計入 14 日內頭條。
- 背景 (14 日窗口外, 2026 年 10 月底財報) — 第一財季營收約 922.8 億 USD (+19%), 淨利約 366.3 億 USD (+32%). 來源數據對股價峰值日期互相矛盾 (有一則稱 11-04 創收盤高 555.80 USD, 但 yf 與 Trefis 數據與之不一致), 僅作背景參考。Impact: 已反映於股價, 非新增催化。

## Sector macro
- 2026-11-16 (約) — 美國商務部出口管制單位發布臨時最終規則, 限制中國企業透過海外資料中心 (如馬來西亞、新加坡等) 遠端使用先進 AI 晶片, 授權期限 90 天, 並設定 12 百萬 TPP 運算門檻 (SCMP / StockTwits / CS Monitor 多來源). Impact on 雲端 / AI 基礎設施: neutral 偏負, 微軟並非直接目標, 但海外中國客戶需求與 GPU 供給鏈可能受影響; 中國已表示將採取「必要措施」反制, 存在報復風險。
- 背景 — 2026 年 1 月 Section 232 半導體關稅 (25%, 針對先進 AI 商品, 含多項豁免), 對微軟直接影響有限, 主要透過 GPU 採購成本傳導 (背景, 非 11 月新事件)。
- 利率 — 聯準會 12 月 FOMC 將於 12-08 至 12-09 召開, 含 SEP。目前利率區間 3.50%–3.75% 僅來自單一第三方網站, 未經 Fed 官方確認。Impact on 高估值軟體股: 降息預期若升溫為正面, 反之則不利於本益比偏高的成長股。

## Peer signals
- GOOGL — 雲端與 AI 資本支出指引 (資料衝突: 一則為 1,800–1,900 億 USD, 另一則為 1,950–2,050 億 USD 全年指引); 未找到 11 月 23 日後的可驗證新聞。Google Cloud 增速資料同樣互相矛盾 (63% 與 82%)。Impact: 若雲端 AI 競爭加劇, 對 Azure 估值為中性偏負。
- AMZN — 2026 年資本支出計畫約 2,000 億 USD, 大部分投入 AWS; 11 月內無可驗證新聞。Impact: 同業資本支出持續擴張, 支持 AI 基建景氣敘事, 對 MSFT 為中性偏正。
- ORCL — 搜尋結果主要為 2025 年 Stargate 與 OpenAI 合約背景, 2026 年 11 月底無可驗證新動態。OpenAI 相關依賴仍是微軟與甲骨文共同風險因子, 需留意。
- 四大雲端 (GOOGL / AMZN / MSFT / META) 2026 年合計資本支出約 7,000–7,250 億 USD (來源數字不一致, 以區間表示), 較前一年大幅成長; Impact: 對 MSFT 為整體 AI 需求的正面背景。
- 注意: 未取得 11 月底同業即時股價與新聞, 峰值比較與近期相對表現請勿以本節為準。

## Forward calendar (next 14d)
- 2026-11-30 (報告日) — 無已知 MSFT 專屬事件; 美股 11-27 半日交易後一週內流動性偏低。
- 2026-12-08 至 12-09 — FOMC 會議與 SEP, 12-09 14:00 ET 公布決策 (fedratecalc / Fed calendar), 預期影響: 估值 (高 P/E) 與科技板塊風險偏好。
- 2026-12-10 — 季度股息 0.98 USD 發放日 (yf dividendDate); 除息日 2026-11-19 已過, 本窗口無除息事件。
- 窗口內無已知財報。下次財報依 yf 推估約 2027-01 下旬 (窗口外); 本次報告期 (FY27 Q1) 已於 2026-10 下旬公布。
- 未知: 微軟 / OpenAI / Anthropic 的合約或模型發布時程 (未搜尋到公告)。

## Net read
近 14 日公司級新聞偏少且缺乏重大正面催化: 主要事件是 11 月 12–13 日的 Microsoft 365 全球中斷, 屬營運與聲譽層面的負面雜訊; 分析師維持強力買進 (Mizuho 640 USD, UBS 650 USD, 平均目標 637 USD) 與 Anthropic 大額承諾 (單一來源) 則偏正面但證據力有限。宏觀面以 11-16 前後的 AI 晶片遠端存取出口規則為主, 對 MSFT 屬間接、中性偏負。股價自 52 週高點 559.15 USD 回落約 12%, 目前低於 50 日均線、高於 200 日均線, 反映市場對 AI 資本支出回報與 OpenAI 依賴的疑慮仍在, 但基本面 (營收 +19%、淨利 +32%、Forward P/E 約 20x) 未見惡化。整體新聞傾向為 **mixed (偏中性)**, 強度小到中等: 正面為分析師與潛在大額合約, 負面為中斷事件與出口管制外溢風險; 因資料覆蓋不完整 (yfinance 新聞失敗、11-18 之後缺乏可驗證 MSFT 新聞), 此判斷信心中等偏低, 建議以 Service Health 最終報告與 12-09 FOMC 作為下一步觀察點。

## 來源 (WebSearch / 工具)
- https://bleepingcomputer.com/news/microsoft/massive-microsoft-365-outage-disrupts-outlook-teams-copilot-worldwide
- https://techrepublic.com/article/news-microsoft-outlook-outage-130000-reports-2026
- https://helpdeskgeek.com/microsoft-outage-november-12-2026/
- https://www.trefis.com/data/companies/msft
- https://www.scmp.com/tech/article/3374639/us-tightens-ai-chip-export-curbs-close-chinas-overseas-data-centre-loophole
- https://www.federalreserve.gov/newsevents/2026-December.htm
- https://fedratecalc.com/fomc-meeting-schedule/december-2026/
- https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships (2025 公告, 僅用於date 校正)
- 工具: `pipeline/tools/yf MSFT info` (cache 2026-11-29)

NEWS REPORT COMPLETE
