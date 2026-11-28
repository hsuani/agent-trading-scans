# Neutral risk view — CRDO

## Points of agreement (both沿)
- 財報前不應持有無防護的裸正股多單曝險，二元事件 + ATR14 13.3% + beta 3.29 下，任何停損在跳空情境都會失效。
- 財報後若要重新建倉，應優先使用 defined-risk 的 call/put spread，而非裸正股或裸 call，鎖定最大虧損。
- 單純「收盤站回 MA20」作為唯一觸發條件並不完美——雙方對此的批評方向相反，但都指出它有缺陷。

## Aggressive overreach
- Where：「財報公布隔日開盤，數字落在指引中段以上即可卡位，不必等技術確認」。
- Why：忽略財報後 IV crush 與假突破（conservative 提出的 Scenario B）同時存在的風險；僅憑財報數字方向就進場，等同用基本面確認取代價格確認，但財報當日大漲隔日反轉在高波動股極常見，aggressive 低估了這層風險，其 4-5x payoff 範例未扣除 IV crush 侵蝕。

## Conservative overreach
- Where：要求「2 個交易日收盤確認 + 量能達 10 日均量以上」才可進場，以及 Tail scenario 機率（30%/20%/15%）。
- Why：雙重確認條件會系統性讓進場價格落後、犧牲反彈前段，與 aggressive 批評的「追高」問題同源，只是方向相反；且三個情境機率缺乏明確來源依據，precision 有過度量化之嫌。

## Balanced adjustment proposal
- Size：財報前新倉維持 0%；已持倉者降至原倉位 ≤15%（非 aggressive 的 30-40%，也非 conservative 要求的清倉或 10%），其餘出清。
- Stop：殘餘 15% 正股倉位以財報前收盤價為基準設 -8%（約 0.6×ATR）技術停損，明知跳空可能穿透，僅作非跳空情境保護；options 部位的最大虧損即權利金本身。
- Entry：財報後採混合確認——財報數字達指引中段以上，且首日收盤未出現「開高走低」假突破訊號（收盤不低於當日波幅中點），即可用小額 options 卡位；若出現假突破訊號，退回 2 日收盤確認。
- Hedge：卡位使用 $120/$140 call spread（約 1-1.5% NAV 權利金），以 spread 結構降低 IV crush 侵蝕。
- Time horizon：財報後 1-2 個交易日內完成混合確認；中期倉位建構仍以數週至 1-2 季為目標，等 FQ2/FQ3 驗證營益率與整合進度。

## Net $ 風險（停損觸發時）
以 $100k NAV 為例：殘餘 15%（$15k）正股倉位若遇 Scenario A 式跳空（-15~20%），單日損失約 $2,250-3,000（≈ 2.25-3% NAV）；options 部位（$1,250 權利金）最大虧損 $1,250（1.25% NAV）。

## Net $ 上升（T1 / T2）
以 $1,250 權利金的 call spread 估算：T1（股價站回 MA20 $126.16）約 $1,500；T2（挑戰前高 $144.42 附近）約 $5,500。

NEUTRAL VIEW COMPLETE
