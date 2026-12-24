FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — GLW as of 2026-12-24

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

（步驟 0：GLW 不在 `held_tickers.txt`，屬新倉，走 A 框架。HOLD 在此表示「空手觀望、現在不建倉」。）

## Final trade card (if not REJECT)
| Field | Value |
|---|---|
| Direction | LONG（僅候補，目前不執行） |
| Entry zone | 現價 $109.10 不進場；無有效進場區 |
| Stop | $98.56（結構參考位，採跌破後次日收盤確認） |
| Target 1 | $115.01（MA50） |
| Target 2 | $122.20（12/3 局部高點） |
| Size | 0% NAV；日後若進場，上限 Small（≤0.5% NAV） |
| Horizon | 觀望至 Q4'26 財報（2027-01-26 至 02-03，以 IR 公告為準） |
| Conviction | M（方向），L（現價進場） |
| R:R to T1 | 0.56（T2 為 1.24，皆低於 1.5 門檻） |

## 對交易員提案的修改
1. **MA50 突破不再是自動進場訊號，只是重評訊號。** 以 $115.01 進場、$98.56 停損，到 $122.20 的 R:R 只有 0.44（風險 $16.45、報酬 $7.19），比現價更差。突破成立後必須用當時價位重算，R:R ≥ 1.5 才可下單。
2. 停損改為「跌破 $98.56 後次日收盤確認」，避免財報前被雜訊洗出。
3. 進場時 GLW 計入 AI 基建板塊曝險上限，與 ANET、COHR、MRVL、MOD、DLR 等既有持倉合併計算。
4. 財報前不得超過 Small；加碼至 Medium 只能在財報指引驗證之後。

## Risk debate adjudication
- Aggressive's strongest point: 基本面無利空、近 8 季 EPS 皆優於共識，等突破才進場會讓 R:R 更差。這點數字上正確，但它的結論應該是「突破訊號設計有問題」，而不是「現在就買」。
- Conservative's strongest point: 等突破沒有縮小風險，只是遞延；$115.01 進場的停損距離達 14.3%。另外 GLW 與既有 AI 持倉有隱性集中風險。
- Net: I weight neutral more here because 它維持 0% 並保留收盤確認制停損，且自己算出觸發後 R:R 僅 0.44–0.9。我比 neutral 更進一步：既然觸發後 R:R 仍不合格，就不能保留「突破即進場」。Aggressive 的 call spread 構想未附權利金與隱含波動率數據，無法核算，不採納。Conservative 的 MA20 停損距進場不到 1.2 個 ATR，財報前容易被洗出，不採納。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營運動能 | 營收與營業利益持續成長 | Q3'26 營收 YoY +18.4%，營業利益 589M → 911M | 成立 |
| FY2027 獲利路徑 | EPS 約 4.55（較 FY2026 共識 3.38 成長約 35%） | 無公司指引可驗證；24x forward P/E 全靠這個數字 | 觀察中 |
| AI 光纖需求 | 支撐 CapEx 年增 63% 的擴產 | 分部營收 DATA_UNAVAILABLE，多空雙方都無法證實 | 觀察中 |
| 技術結構翻轉 | 站回 MA50 且放量 | 股價低於 MA50 與 MA200，兩線向下；12/23 量僅 7 日均量 0.61 倍 | 觀察中 |

四根支柱只有一根成立，且成立的那根已反映在估值裡（調整後 trailing P/E 約 50x、EV/EBITDA 22.7x）。這是不建倉的主因。

## 論點失效條件
以下門檻為本次決策設定，與 Stop 分開；任一成立即撤回候補名單，不必等價格跌破 $98.56。
- 若 Q4'26 財報的 FY2027 指引隱含 EPS 低於 $4.10（較 4.55 低一成以上），獲利路徑支柱失效 → 轉為 AVOID，取消候補。
- 若 Q4'26 光通訊分部營收 YoY 低於 15%，或公司仍不揭露分部數字，AI 光纖需求支柱失效 → 取消候補。
- 若兩家以上大型雲端客戶在 2027 年 1–2 月財報季下修 2027 年 CapEx 指引，需求支柱失效 → 取消候補。
- 若 Q4'26 排除營運資金變動後的 FCF 年化低於 $1.5B，或 ATM 單季動用超過 $1B，獲利品質與稀釋風險惡化 → 取消候補。

## Monitoring trigger
If 收盤站穩 $115.01 且當日量高於約 7.0M 股，或財報指引支持 FY2027 EPS 約 4.55，re-evaluate：以當時價位重算 entry、stop、R:R，達 1.5 才進場。反向：若反彈在 $114.50–115.01 遇阻並跌回 MA20 $108.06 之下，撤回偏多觀察。

## Catalyst calendar
- 2027-01-26 至 2027-02-03（待公司 IR 確認）— Q4'26 財報：光通訊分部營收、2027 年指引、CapEx、常態化 FCF、20 億美元 ATM 使用進度。
- 2027 年 1 月下旬至 2 月上旬 — 大型雲端客戶財報季：2027 年 CapEx 指引。

FINAL DECISION COMPLETE
