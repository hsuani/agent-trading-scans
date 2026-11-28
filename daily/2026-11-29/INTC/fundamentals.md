# Fundamentals — INTC as of 2026-11-29

## Executive summary
INTC 營收在 Q2'26 與 Q3'26 連續兩季季增（2026 年 9 個月營收 USD 46.22B，YoY +18.0%），Q3'26 營業利益率回到 15.6%，但 TTM GAAP 淨虧損仍有 USD -12.03B，主要受投資證券評價與特殊項目波動影響，獲利基礎尚未穩定。資產負債表流動性尚可（流動比率 2.21x，現金及短期投資 USD 54.01B），然而 TTM 自由現金流僅 USD 3.77B（FCF margin 6.3%）、股本 2024 年底至 2026 年 9 月增加 22.6%，以 P/FCF 約 81x 計價偏貴；以 P/S 5.1x 與 EV/normalized EBITDA 16.3x 看則接近中性，估值吸引力取決於獲利與現金流能否延續改善。整體判斷：財務體質短期可控，但獲利與現金流品質仍屬轉型期，尚未達到健康標準。

**資料範圍註記**：yfinance `info`、`fast_info` 的 50/200 日均線、市值、sector、forward EPS 等欄位本次皆回傳 null 或 cache 殘值（Yahoo 連線被代理 403 拒絕），以下市值與估值皆由財報數字與 fast_info 的 last_price 自行推導，已於各節標示。insider、major_holders、inst_holders 工具回傳空陣列，無法評估內部人交易。

## Revenue & profitability

**單位：USD B（十億美元）。** 年度數字取自 `financials`，季度數字取自 `quarterly_fin`。

### 年度趨勢（FY）
| 年度 | 營收 (USD B) | 毛利率 | 營業利益率 | 淨利率 | Diluted EPS |
|---|---|---|---|---|---|
| FY2022 | 63.05 | 42.6% | 3.7% | 12.7% | 1.94 |
| FY2023 | 54.23 | 40.0% | 0.1% | 3.1% | 0.40 |
| FY2024 | 53.10 | 32.7% | -8.9% | -35.3% | -4.38 |
| FY2025 | 52.85 | 34.8% | 0.0% | -0.5% | -0.06 |

- 3 年 CAGR（FY2022 至 FY2025）：約 -5.7%。工具只提供 FY2022 起資料，無法計算 5 年 CAGR。
- YoY：FY2024 -2.1%、FY2025 -0.5%，營收連續兩年下滑後已趨平。
- R&D 占營收：FY2022 27.8%、FY2024 31.2%、FY2025 26.1%；FY2025 R&D USD 13.77B。
- FY2024 淨損 USD -18.76B，包含大額特殊項目與遞延稅項影響（Deferred Tax 2024 USD +6.13B、Asset Impairment 2024 USD 2.25B），非持續營運狀況。

### 季度趨勢
| 季度 | 營收 (USD B) | 毛利率 | 營業利益率 | 淨利 (USD B) | 淨利率 |
|---|---|---|---|---|---|
| Q3'25 | 13.65 | 38.2% | 6.3% | 4.06 | 29.8% |
| Q4'25 | 13.67 | 36.2% | 4.0% | -0.59 | -4.3% |
| Q1'26 | 13.58 | 39.4% | 6.9% | -3.73 | -27.5% |
| Q2'26 | 16.13 | 40.4% | 12.2% | -11.03 | -68.4% |
| Q3'26 | 16.51 | 43.0% | 15.6% | 3.32 | 20.1% |

- Q3'26 營收 YoY：+20.9%（16.51 vs 13.65）。毛利 YoY：+36.0%（7.10 vs 5.22）。營業利益 YoY：約 +200%（2.58 vs 0.86）。
- 9M'26 營收 USD 46.22B vs 9M'25 USD 39.18B（9M'25 由 FY2025 減去 Q4'25 與 Q3'25 推導之 H1'25 + Q3'25 計算），YoY +18.0%。
- TTM（Q4'25 至 Q3'26）：營收 USD 59.89B、毛利率 39.9%、營業利益率 10.1%、淨利 USD -12.03B（淨利率 -20.1%）。
- Q2'26 淨損 USD -11.03B 中，投資證券損失（Gain On Sale Of Security）為 USD -12.48B，與營運無直接關聯；Q3'26 淨利 USD 3.32B 則含投資證券利得 USD 1.39B 及低稅率（有效稅率約 11.6%）。以營業利益看，Q3'26 才是較乾淨的獲利基準。
- 業務分部（segment）：`info.longBusinessSummary` 不可用，無法驗證分部營收比重與分部轉移，列為資料缺口。

### 獲利能力與資本報酬
- ROE：FY2025 約 -0.25%（淨利 USD -0.267B / 平均股東權益 USD 106.8B）；TTM 約 -10.5%（淨利 USD -12.03B / 期末股東權益 USD 114.91B）。
- ROIC：FY2025 約 1.3%（NOPAT = EBIT USD 2.65B × (1 - 稅率 25.6%) = USD 1.97B；平均 Invested Capital USD 155.1B）。FY2024 EBIT 為負，ROIC 不具意義（n/m）。
- 利息保障倍數：FY2025 EBIT USD 2.65B / 利息支出 USD 1.09B = 約 2.4x。TTM EBIT 為負（USD -9.25B），目前無法以 TTM 計算。

## Cashflow & balance sheet

### 現金流品質
| 期間 | 營業現金流 (USD B) | Capex (USD B) | FCF (USD B) | FCF margin |
|---|---|---|---|---|
| FY2022 | 15.43 | 24.84 | -9.41 | n/m |
| FY2023 | 11.47 | 25.75 | -14.28 | n/m |
| FY2024 | 8.29 | 23.94 | -15.66 | -29.5% |
| FY2025 | 9.70 | 14.65 | -4.95 | -9.4% |
| TTM（至 Q3'26） | 17.47 | 13.70 | 3.77 | 6.3% |
| 9M'26 | 13.18 | 10.22 | 2.97 | 6.4% |

- FCF / 淨利：FY2025 與 TTM 淨利皆為負，比率無意義（n/m），無法以 0.9 門檻判斷。改以 FCF 絕對值與 FCF margin 衡量：TTM FCF 由負轉正，但 TTM FCF margin 6.3% 仍偏薄。
- Q3'26 單季 FCF USD 1.06B（OCF 5.08 - Capex 4.02），Q2'26 FCF USD 4.45B，Q1'26 FCF USD -2.54B，波動大。
- 折舊攤提 TTM USD 12.62B（D&A），與 TTM Capex USD 13.70B 量級接近，Capex 仍是吃掉營業現金流的主要項目。

### 資產負債表（USD B）
| 項目 | 2024-12 | 2025-12 | 2026-09 |
|---|---|---|---|
| 現金及約當現金 | 8.25 | 14.27 | 21.85 |
| 現金 + 短期投資 | 22.06 | 37.42 | 54.01 |
| 總負債（Total Debt） | 50.01 | 46.59 | 50.13 |
| 淨負債（total debt - 現金及約當現金，yfinance 定義） | 41.76 | 32.32 | 28.29 |
| 淨現金（含短期投資） | n/a | n/a | -3.87（即淨負債為負） |
| 股東權益（母公司） | 99.27 | 114.28 | 114.91 |
| 流動比率 | 1.33x | 2.02x | 2.21x |
| 負債 / 股東權益（母公司） | 0.50x | 0.41x | 0.44x |
| 有形淨值 | 70.89 | 87.60 | 92.01 |

- 淨負債 / TTM normalized EBITDA：28.29 / 20.45 = 約 1.4x。使用 TTM「EBIT + D&A」推導的 reconciled EBITDA USD 3.37B 時則為約 8.4x，兩者差距極大，見 Red flags。
- 2026 年 Q2 發行債務 USD 13.0B、償還 USD 8.33B；Q3 償還 USD 0.12B。Q2 總負債一度升至 USD 50.54B；Q3 融資現金流入 USD 23.31B（原因工具未細分），現金及約當現金回升。
- 現金及約當現金 2026-09 較 2025-12 增加 USD 7.58B，但主要集中在短期投資與 Q3 融資流入。

## Capital allocation & insider signal

### 資本配置
- **Capex**：FY2022 USD 24.84B、FY2023 USD 25.75B、FY2024 USD 23.94B、FY2025 USD 14.65B（YoY -38.8%）。Capex / 營收：FY2024 45.1%、FY2025 27.7%、TTM 22.9%。**Q3'26 單季 Capex USD 4.02B，YoY +65.9%（vs USD 2.43B）**，Capex 已由 2025 下修後再度回升，需持續觀察。
- **股利**：FY2022 USD 6.00B、FY2023 USD 3.09B、FY2024 USD 1.60B、FY2025 USD 0。目前無股利，股利覆蓋率不適用。
- **庫藏股**：FY2021 USD -2.42B，FY2022 至 FY2025 無回購。
- **股權增加**：
  - 流通股數：2024-12 為 4.330B 股、2025-12 為 4.994B 股、2026-09 為 5.310B 股，2024 年底至 2026 年 9 月增加 22.6%。
  - Q3'26 普通股科目（Common Stock）由 Q2'26 的 USD 53.78B 增至 USD 78.18B（+USD 24.40B），同期流通股數 +0.267B 股。
  - yfinance 現金流量表中，FY2024 有 Issuance Of Capital Stock USD 12.71B，FY2025 有 Proceeds From Stock Option Exercised USD 13.48B，但工具未標示這些資金的性質（是否為策略投資人或政府相關注資），需人工查核，本報告不推測。
- **債務**：2026 年總負債 USD 50.13B，其中長期債務 USD 46.32B、一年內到期 USD 3.82B。

### 內部人與持股集中度
- insider（近 6 個月）：工具回傳空陣列，無法判斷淨買賣方向與規模。註記：空陣列不等於無交易，可能為資料源缺漏。
- major_holders、inst_holders：工具回傳空陣列，無法評估機構持股集中度。
- 因此本節無法給出內部人訊號，列為資料缺口。

## Valuation

**價格與市值（推導值）**
- Last price：USD 57.40（`fast_info`，來源 cnyes feed，cache 時間 2026-11-28 15:23 UTC，前收 USD 54.47）。
- 50 日均線、200 日均線、52 週高低：null / NaN，無法提供。
- 市值 = USD 57.40 × 5.310B 股 ≈ **USD 304.8B**（yfinance market_cap 為 null，此為推導值）。
- 企業價值 EV = 市值 USD 304.8B + 淨負債 USD 28.29B ≈ **USD 333.1B**（未計入少數股權 USD 16.64B；計入後約 USD 349.7B）。

**單位檢核**：Q3'26 基本 EPS USD 0.63 × 基本股數 5.244B ≈ USD 3.30B，與損益表淨利 USD 3.32B 吻合，市值與股數量級正確。

**估值倍數**
| 倍數 | 計算 | 結果 | 說明 |
|---|---|---|---|
| P/E（TTM，GAAP diluted） | 4 季 diluted EPS 合計 -2.41 | n/m | 負值 |
| P/E（TTM，yfinance earnings 表） | 57.40 / (0.15+0.29+0.42+0.52 = 1.38) | 約 41.6x | 口徑為 yfinance earnings 表，未確認是否為調整後 EPS |
| P/E（forward） | info 無 forward EPS | n/a | 無全年共識 |
| P/S（TTM） | 304.8 / 59.89 | 5.1x | |
| P/B | 304.8 / 114.91 | 2.7x | |
| P/FCF（TTM） | 304.8 / 3.77 | 約 81x（FCF yield 約 1.2%） | |
| EV/EBITDA（normalized，TTM） | 333.1 / 20.45 | 約 16.3x | yfinance normalized EBITDA |
| EV/EBITDA（reconciled，TTM） | 333.1 / 3.37 | 約 99x | EBIT + D&A，受 Q2'26 特殊項目影響大，僅供參考 |

**與半導體同業中位數比較（估計，非工具資料，信心低）**
- 同業估計：forward P/E 約 25-35x、EV/EBITDA 約 15-20x、P/S 約 6-8x、P/FCF 約 30-40x、P/B 約 3x。
- INTC 相對估計：P/S 略低、EV/EBITDA 接近、P/FCF 明顯偏高、P/E 因獲利不穩無法比較。
- 估值結論：以營收與調整後 EBITDA 衡量接近同業，但 FCF 與 GAAP 獲利層面明顯落後，估值吸引力取決於 Q4'26 起獲利與 FCF 能否延續。

## Key catalysts
- **下一次財報**：2027-01-28（yfinance 標示 21:00 UTC，即美股盤後）。共識 EPS USD 0.25（earnings 表）。
- **上一次財報**：2026-10-29，Reported EPS USD 0.52 vs 估計 0.40（beat +30.3%）。
- **近四季 EPS 表現**（yfinance earnings 表）：Q4'25 USD 0.15 vs 0.08（+81.5%）、Q1'26 USD 0.29 vs 0.01（+2108.7%）、Q2'26 USD 0.42 vs 0.22（+94.6%）、Q3'26 USD 0.52 vs 0.40（+30.3%），連續四季超出估計。
- **需注意的落差**：下一季共識 EPS USD 0.25 明顯低於上季實際 USD 0.52，隱含共識預期季度獲利回落或估計尚未更新，工具未提供原因。
- **指引（guidance）**：工具無法提供管理層最新指引，列為資料缺口。
- **分部轉移**：無法由工具驗證，列為資料缺口。
- **資本支出**：Q3'26 Capex 回升至 USD 4.02B，後續需觀察是否延續上升，這會直接影響 FCF 能否維持正值。
- **資產組合**：FY2025 出售業務所得 USD 6.16B、認列利得 USD 5.32B；Q1'26 商譽由 USD 23.91B 降至 USD 20.47B（Write Off 科目 USD 4.03B），原因工具未明示，需人工查證。

## Metrics table
單位：金額為 USD B；比率為 %、x。同業中位數為估計值，信心低，僅供量級參考。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 59.89 | 9M'26 YoY +18.0% | 約 5-10%（成長率估計） | 改善中 |
| 毛利率（Q3'26） | 43.0% | Q3 YoY +4.8 pp | 約 45-55% | 改善中，仍偏低 |
| 營業利益率 TTM | 10.1% | FY2025 0.0% | 約 25-30% | 偏弱 |
| 淨利率 TTM | -20.1% | FY2025 -0.5% | 約 20% | 紅旗 |
| ROE（TTM，期末權益） | -10.5% | FY2025 -0.25% | 約 15% | 紅旗 |
| ROIC（FY2025） | 1.3% | FY2024 n/m | 約 12% | 偏弱 |
| FCF（TTM，USD B） | 3.77 | FY2025 -4.95 | n/a | 由負轉正 |
| FCF margin（TTM） | 6.3% | FY2025 -9.4% | 約 20% | 改善中，偏低 |
| FCF / 淨利 | n/m（淨利為負） | n/a | 約 0.9 以上 | 無法判斷 |
| 流動比率 | 2.21x | 2025-12 為 2.02x | 約 2.0x | 健康 |
| 淨負債 / TTM normalized EBITDA | 1.4x | 2025-12 為 2.6x（32.32 / FY2025 normalized EBITDA 12.50） | 約 1x | 可接受 |
| 負債 / 股東權益（母公司） | 0.44x | 2025-12 為 0.41x | 約 0.3x | 偏高 |
| 利息保障倍數（FY2025） | 2.4x | n/a | 約 8x 以上 | 紅旗 |
| Capex / 營收（TTM） | 22.9% | FY2025 27.7%，FY2024 45.1% | 約 10-15% | 偏高，Q3 再升 |
| 流通股數 | 5.31B 股 | 2024-12 起 +22.6% | 約 0-1% 年增 | 紅旗（稀釋） |
| 股利 | 0 | FY2024 USD 1.60B → FY2025 0 | 約 0.5% 殖利率 | 無股利 |
| P/S（TTM） | 5.1x | n/a | 約 6-8x | 略低 |
| EV/EBITDA（normalized，TTM） | 16.3x | n/a | 約 15-20x | 接近中位 |
| P/FCF（TTM） | 約 81x | n/a | 約 30-40x | 偏貴 |
| P/E（TTM，yfinance earnings 口徑） | 約 41.6x | n/a | 約 25-35x（forward） | 偏貴 |

## Red flags
- **GAAP 獲利波動大**：TTM 淨損 USD -12.03B，Q2'26 單季淨損 USD -11.03B 主要來自投資證券損失（USD -12.48B）。盈餘品質受非營運損益支配，單看淨利易誤判。
- **TTM 營業利潤與 EBITDA 口徑差距極大**：normalized EBITDA TTM USD 20.45B，但 EBIT + D&A 推導的 reconciled EBITDA 僅 USD 3.37B，EV/EBITDA 可為 16x 或 99x，估值結論高度依賴口徑。
- **FCF 厚度薄**：TTM FCF USD 3.77B，僅占市值約 1.2%，Q1'26 FCF 為負，Q3'26 單季 FCF 只剩 USD 1.06B，Capex 再度上升。
- **稀釋**：流通股數 2024-12 至 2026-09 增加 22.6%，Q3'26 單季增加約 5.3%，每股盈餘成長被稀釋效應抵消。
- **利息保障薄弱**：FY2025 利息保障倍數約 2.4x，TTM EBIT 為負，債務成本仍是壓力。
- **無股利、無回購**：2024 年後股東回報來源僅剩股價與盈餘成長，而目前盈餘品質不穩。
- **內部人與機構持股資料缺口**：insider、major_holders、inst_holders 皆為空陣列，無法驗證內部人或大股東立場。
- **商譽與資產減記**：Q1'26 商譽由 USD 23.91B 降至 USD 20.47B，同期 Write Off USD 4.03B，原因未確認。
- **下一季共識 EPS 回落**：USD 0.25 對比上季實際 USD 0.52，顯示市場預期獲利波動。
- **資料品質**：`info` 全數 null（僅 trailingPegRatio 有值）、`fast_info` 市值與均線為 null、價格為 cnyes cache 而非 Yahoo 即時報價，Yahoo 連線被 403 拒絕。EPS 口徑（yfinance earnings 表 Q3'26 0.52 vs 損益表 GAAP diluted 0.60）尚未統一，報告內標示口徑之數字需以人工核對為準。

## 資料時點與缺口
- 分析基準日：2026-11-29。最新價格 cache 時間為 2026-11-28 15:23 UTC，未超過基準日。最新財報為 2026-09-30 季（2026-10-29 公布），無基準日後的財報資料。
- 缺口：info（sector、beta、forward P/E、market cap、longBusinessSummary）、50/200 日均線、52 週高低、insider、major_holders、inst_holders、業務分部、管理層指引。

FUNDAMENTALS REPORT COMPLETE
