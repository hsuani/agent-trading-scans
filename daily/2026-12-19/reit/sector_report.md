# Sector report — REIT as of 2026-12-19

（註：實際檔案路徑為 `daily/2026-12-19/{TICKER}/`，無獨立 sector 子資料夾；四檔皆已讀取並比對完畢。）

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | Size | Horizon | Trigger |
|------|--------|---------|------------|-----|------|---------|---------|
| 1 | AMT | HOLD（續抱，不加碼） | L | 現價 0.4；回檔至 $183 中值約 4.1 | 既有部位維持；回檔加碼上限 1/4 正常規模（約 0.5% NAV） | 1–2 季，驗證點 2027-02-23/24 Q4 guidance | 收盤回檔至 $180–$186，或 Q4 guidance 確認有機 tenant billings ≥4% |
| 2 | DLR | HOLD（續抱，不加碼） | L | 現價約 0.3；以 $165.50 計約 2.1 | 既有部位；總曝險上限 0.75% NAV | 1–2 季，驗證點 2027-02-11 Q4 財報 | 收盤站上 MA50 $173.44 且放量，或回檔至 $164–$167 支撐區 |
| 3 | EQIX | HOLD（Phase-1 stub，未進場） | 無（未進入 Phase 2-4，無 trade card） | 無 | 0（非 positive pick） | 無正式驗證期，待下次 Phase-1 re-screen | Fundamentals 訊號轉強至 ≥3/5（尤其 FCF 轉正、估值收斂）後重新納入 pipeline |
| 4 | IRM | HOLD（REJECT，不建倉） | M（不進場的把握度） | 無（Dealbreaker，不出具 trade card） | 0 | 無，待資料補齊後重估 | 官方確認 FY2026 AFFO、10-Q 揭露 $1.23B 短債到期與利率，且放量收於 MA200 $116.60 之上，三者同時成立才重送件 |

四檔今日全數為 HOLD，sector 內**沒有任何 BUY 或 SELL**，排序依據為「持有既有多單的品質與加碼 R:R」優先於「未持倉、純觀察」的名目。

## Consensus top pick
**AMT**。四檔中財務體質最佳：FCF/NI 1.20x、淨負債/EBITDA 5.05x 為組內最低、營業利益率 45.6%，且 2026 Q1–Q3 回購 5.03 億 USD 已超越全年 FY2025。雖然 conviction 僅 LOW、現價 R:R 不佳（0.4），但這是「既有部位中最值得續抱、且回檔時最值得加碼」的一檔，而非新倉 BUY。

## Contrarian pick
本輪無任何 BUY，因此嚴格定義下沒有「主流 HOLD/SELL、我方 BUY」的逆向標的。若放寬定義，**EQIX** 可視為觀察名單中的潛在逆向候選：技術面（RSI14 59、站上所有均線）與分析師情緒（87.9% buy）皆偏多，純粹因 Fundamentals（FCF 連續為負、trailing P/E 64x）與 News（mixed）兩項訊號未過關而被排除在 Phase 2-4 之外。若 FCF 轉正或估值收斂，EQIX 有機會是本組中第一個從 HOLD 升級為 BUY 的標的，但目前證據不足，僅供觀察。

## Pairs trade idea
Long AMT / Short IRM。兩者同屬高槓桿收費型 REIT，但資產負債表品質呈現最大分歧：AMT 淨負債/EBITDA 5.05x、利息保障 3.6x、FCF/NI 1.20x；IRM 淨負債/EBITDA 6.7x（含租賃 7.6x）、利息保障僅 1.7x、股東權益為負 $1.39B。此配對隔離「槓桿與再融資風險」這個因子，同時部分對沖升息環境對整體 REIT 估值倍數的共同壓力。注意兩者商業模式不同（電信塔 vs. 文件儲存/資料中心），非純粹同業配對，裸露的是信用風險分歧而非營運面分歧。

## Sector-wide observations
- **共同催化劑**：2027-01 FOMC 利率決議（12 月已升息至 4.00–4.25%，dot plot 指向 2027 再升兩次，10 年期殖利率逼近 5%）是四檔共同的估值乘數壓力來源；Q4 財報窗口集中於 2027-02-11（DLR、IRM）與 2027-02-23/24（AMT），EQIX 則無固定下次驗證點。
- **共同風險**：資料中心類（DLR、EQIX，及 IRM 的 data center 擴張業務）資本支出遠超過營運現金流，TTM FCF 皆為負（DLR −1.66B 若含收購、EQIX −1.66B、IRM TTM −0.63B），依賴舉債與股權融資支撐股利與擴張；槓桿普遍落在 5–6.7x 淨負債/EBITDA 區間，IRM 明顯最差。
- **擁擠度**：分析師共識在四檔全數偏多（DLR Strong Buy 1.38、AMT Strong Buy 1.5、IRM Buy、EQIX strong_buy/87.9% buy），與本輪 pipeline 對四檔普遍審慎（三檔不加碼、一檔直接 REJECT）形成明顯落差，顯示市場共識可能過度樂觀，guidance 不如預期時下檔風險集中。
- **相關性群組**：{DLR, EQIX} 為高度相關的資料中心 AI 需求 / 高資本支出主題，股價走勢預期同步性高，避免同時加碼兩者造成曝險集中；IRM 因資料中心業務擴張與此群組有部分重疊，但主業（records management）仍有獨立驅動因子；AMT（電信塔）驅動因子（tenant billings、DISH 和解）與前述三檔相關性最低，為組內少數的分散來源。

## Action sequencing
1. **AMT 優先** — 既有部位中風險報酬最佳，監控 $180–$186 回檔區與 2027-02-23/24 guidance，為最可能升級為 MEDIUM 多單的標的。
2. **DLR 次之** — 監控 MA50 $173.44 突破或 $164–$167 回檔，2027-02-11 財報為流動性與 OCF 修復的關鍵驗證點。
3. **IRM 觀察但不行動** — 等官方 AFFO 與 10-Q 債務到期揭露，在資料補齊前不建議任何形式建倉，包含戰術試單。
4. **EQIX 最低優先** — 僅納入下一輪 Phase-1 re-screen 追蹤，FCF 與估值未改善前不需額外關注。

## Sector risk budget
DLR 既有部位總曝險上限 0.75% NAV、AMT 既有部位回檔加碼上限約 0.5% NAV，兩者合計潛在曝險約 1.25% NAV；IRM 與 EQIX 均為 0% NAV。考量 DLR 與 EQIX（及 IRM 資料中心業務）高度相關，若未來 EQIX 轉為 positive pick，不建議與 DLR 同時加滿部位。建議整體 REIT sector 曝險上限約 **1.5% NAV**，並以 AMT／DLR 既有部位為主、IRM 全數排除、EQIX 僅供觀察。

SECTOR REPORT COMPLETE
