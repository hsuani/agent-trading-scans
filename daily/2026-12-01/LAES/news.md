# News — LAES (SEALSQ) as of 2026-12-01

資料來源說明: 本地 `pipeline/tools/yf` 呼叫被權限分類器拒絕, 未取得 yfinance 新聞清單與 info (sector / industry)。本報告全部依 WebSearch 結果整理, 以 2026-11-01 至 2026-12-01 為近 30 天窗口, 超過 2026-12-01 的資訊一律視為未知。股價、市值、成交量資料本次未取得可靠數據 (搜尋結果中的股價彼此衝突且多為 2026 年 9 月以前), 因此本報告不含價格相關結論。

## Top company-specific headlines (last 30d)

- 2026-11-09 — SEALSQ 與子公司 IC'Alps 宣布在連網醫療裝置推動晶片層級後量子安全 (SEALSQ / IC'Alps press release, 經 finviz / investingnews 轉載)。Impact: neutral 偏多。Forescout 數據指出僅 6% 的 IoMT 裝置支援 PQC SSH, 市場痛點明確, 但屬產品推廣, 尚無營收貢獻數字。
- 2026-11-10 至 11-13 — Electronica 2026 (慕尼黑) 展出 QS7001、VaultIC409、QVault TPM、QASIC、INeS ID; 11-13 另有嵌入式系統論壇 keynote (SEALSQ press release 預告, thequantuminsider 2026-10-15 報導)。Impact: neutral。VaultIC409 工程樣品預計 2027 Q2, 短期無營收影響。
- 2026-11-11 / 11-12 — CEO Carlos Moreira 出席 Cantor (Miami Beach) 與 BMO Capital Markets (New York) 投資人會議, 主打 "Made in USA Quantum Strategy" (investingnews 公告)。Impact: neutral。屬投資人關係活動, 無新財務數字。
- 2026-11-17 — 公司發布 "Vertical Stack" 相關新聞稿, 提及整合 Miraex 量子互連技術 (finviz 標題)。Impact: neutral 偏多。注意: 搜尋摘要稱 "acquired 100%" 但原始 Miraex 交易為 2026-03-24 的 LOI (100% 股權, 非約束性), 本次能否視為已完成收購未經證實, 需查 SEALSQ 6-K 確認。
- 2026-11-18 — 簽署 QuintessenceLabs (澳洲量子安全 / 量子隨機數與金鑰管理公司) 非約束性收購意向書 (LOI), 目標取得 100% 股權, 對價為現金加 SEALSQ 股票, 獨家協商期 60 天 (約至 2027-01-17), 目標完成時間 2027 上半年 (thequantuminsider 2026-11-18 / 11-19, quiverquant)。Impact: mixed。策略上補足 PKI / 晶片與 QRNG、金鑰管理的垂直整合; 但非約束性、需現金與股份支付 (潛在稀釋), 整合與監管風險未定。
- 2026-11-19 — Quantum Days Cannes, 公司展示 "Root-to-Qubit-to-Space" 架構, CEO 擔任開幕 keynote (finviz)。Impact: neutral。品牌與敘事強化, 無財務數字。

背景 (窗口外, 供基準比較):
- 2026-10-15 — 9M 2026 初步營收 US$16.3M, 年增 65% (9M 2025 為 US$9.9M); 重申 FY2026 營收指引 US$27M–36M; 預估 Q4 2026 營收 US$11M–20M (Q4 2025 為 US$8.4M) (SEALSQ 6-K / thequantuminsider 2026-10-15)。Impact: bullish。以 FY 指引中位數 US$31.5M 計, 隱含 Q4 需大幅成長, 波動區間寬。另有 H1 2026 營收 US$11.2M 推算 Q3 約 US$5.1M (本報告自行推算, 非公司數字), 且與 "逐季成長" 說法有不一致, 需以 10-Q/6-K 核對。WISeQey 另報 9M 營收 US$17M、FY2025 US$19M, 與 SEALSQ 數字不同, 來源口徑待確認。
- 2026-03-24 — Miraex SA 非約束性收購 LOI (100% 股權, 透過 SEALSQ Quantum Fund) (investingnews / chartmill)。完成狀態未查到。

## Sector macro

- 2026-06-22 (EO) / 2026-06-24 (OMB M-26-15) — 聯邦政府後量子密碼遷移行政命令與 OMB 指引。Impact on 半導體安全晶片 / PQC: bullish 中長期。高價值資產 2030-12-31 前完成後量子金鑰建立, 2031-12-31 前完成後量子數位簽章; 聯邦承包商面臨 2030 年前後的合規期待, 有利安全元件 (secure element / TPM / HSM) 需求。注意: 搜尋結果對 EO 編號有 14409 與 14412 兩種說法, 需以 Federal Register 核實。
- 2026-10 (計畫截止, 一則來源稱 10-22) — 民用機構需向 OMB 與 ONCD 提交 PQC 遷移計畫, 並將承包商 / 供應商就緒度納入評估 (federalnewsnetwork 2026-10 報導)。Impact: bullish, 供應商文件與認證需求上升。具體日期未完全確認。
- 2026-12 (預計, 未確認) — FAR Council 可能發布承包商 PQC 合規之提案規則。Impact: bullish 若落地, 但時間表未經官方確認, 只能列為待追蹤事件。
- NIST PQC 標準化: HQC 於 2025-03-11 被選為 ML-KEM 的備援演算法; 草案標準預計 2026 年發布, 最終版 2027 (搜尋結果未確認草案是否已出版)。FIPS 206 (FN-DSA) 仍在制定中。NIST IR 8547 初稿建議 2030 年後棄用量子脆弱公鑰演算法、2035 年禁用。Impact: bullish 中性。標準仍在變動, 對已採 ML-KEM / ML-DSA 的晶片 (LAES 產品線) 為正面, 但 HQC 等待定案前不會直接帶來營收。
- 美國聯邦 Fed 利率政策 — 2026-12-08/09 FOMC (含 SEP / 點陣圖)。Impact: 高 beta 小型科技股受利率與風險偏好影響。目前利率區間 (第三方網站報 3.50%–3.75%) 未經 Fed 原文核實。

## Peer signals

- Infineon (IFX) — 2026-06-03 宣布 NVIDIA Jetson Thor 平台的認證 TPM 解決方案, 並提及 PQC 路線 (ML-KEM / ML-DSA 規畫)。搜尋未找到 2026-11 的新公告。Note: 大廠進入 PQC 安全晶片, 是 LAES 的競爭與驗證雙重訊號。
- NXP — 官方部落格表示其硬體信任根已涵蓋 PQC 策略 (未標日期)。無 2026-11 具體新聞。
- Arqit (ARQQ) / BTQ — 搜尋無 2026-11 結果, 無法評估, 不列為有效同業訊號。

## Forward calendar (next 14d, 2026-12-01 至 2026-12-15)

- 2026-12-08 至 12-09 — FOMC 會議, 12-09 利率決議與 SEP, expected impact: 高 beta 科技股波動放大。
- 2026-12 (日期未確認) — FAR Council 承包商 PQC 提案規則可能公布, expected impact: 若落地為 LAES 下游需求正面催化。
- 無已確認的 SEALSQ 財報或法說會日期 (搜尋未找到); Q4 / FY2026 正式財報通常在次年初, 需以公司 IR 公告為準。
- QuintessenceLabs LOI 獨家期自 2026-11-18 起 60 天, 約至 2027-01-17 (窗口外但需追蹤, 若轉為定約將出現稀釋與現金支出細節)。

## Net read

近 30 天 LAES 的新聞以產品展示、投資人會議與策略收購為主, 其中 QuintessenceLabs LOI 是最具實質影響的事件: 它擴大了量子安全垂直整合的敘事, 但仍是非約束性、以現金加股票支付, 帶有稀釋與整合風險。Electronica 與醫療 PQC 等產品新聞屬敘事強化, 營收貼近度低。產業面的主要利多來自美國聯邦 PQC 遷移政策 (EO 與 OMB M-26-15) 與 NIST 標準化推進, 中長期對安全晶片需求是正向的, 但時間表長且部分日期未經官方核實。Net headline tilt: mixed 偏多, 幅度中等。公司基本面的 9M 營收 +65% 與 FY 指引重申是最強的正面數字, 但 Q3 推算值與 "逐季成長" 說法有落差, 且股價與分析師數據過時 (分析師僅 Cantor 與 Maxim, 共識目標價約 US$5, 2026-09 資料), 因此本報告無法評估估值面。資料缺口: yfinance 新聞清單、即時價格與市值未取得, 建議之後在權限允許時補跑 `pipeline/tools/yf LAES news --limit 30` 與 `info` 以交叉驗證。

NEWS REPORT COMPLETE
