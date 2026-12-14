# Aggressive risk view — LAES

## Where trader is too cautious
- 0% sizing 把 binary catalyst 的 optionality 完全丟掉。ANSSI Protection Profile 核准、design-win 若在等待期內提前出現，股價可能直接跳空站上 $3.93，trader 的「放量站穩後再進場」邏輯會讓多單錯過起漲段——這正是 waiting kills the alpha 的典型情境。
- $2.93 作為邏輯停損本身合理（結構支撐），但 trader 把它當成「不敢碰」的理由，而非「可以用小倉位搭配寬停損碰」的理由。ATR14 達現價 13.5%，意味著即使方向判斷正確，價格本就會在這個區間雜訊震盪，用整數邊界當硬停損容易被洗出去。
- 空單回補天數僅 0.92 日、題材新聞頻繁，這是明確的軋空結構，trader 自己也承認卻完全沒有轉化為任何部位層面的行動（例如用小額買權去卡位可能的軋空噴出）。

## Recommended adjustments
- Size：0% → 極小試單（0.25–0.5% NAV），不是等觸發後才升級，而是現在就卡位，避免「等確認時已經無法合理進場」。
- Stop：若用現股，停損不用 $2.93 硬線，改用 2×ATR（約 $0.91，對應約 $2.46）或收盤價跌破 MA20（$2.08 附近，待突破後的新均線位置更新）兩者取較寬者，給趨勢雜訊留空間。
- Entry：不必等 $3.93 放量確認，可用極小部位提前布局，確認後再加碼而非從零開始建倉。
- Consider：買進 call spread（例如 $4/$6，到期選 2027-03-20 左右，涵蓋 FY2026 年報與 ANSSI 結果公布窗口），最大損失鎖定在權利金，享受 binary catalyst 的跳空報酬，不動用現股部位承擔稀釋與會計疑慮的尾部風險。

## Asymmetry argument
假設 $4/$6 call spread 權利金約 $0.30/股，最大損失 = $30（每口 100 股）；若催化劑兌現、價格站上 $6 區間，payout 上看 $200/口。Ratio ≈ 6.7x，遠優於現股在 244% 年化波動下的 R:R。

## What I'd push for
我不主張把核心現股部位從 0% 大幅升級——稀釋路徑、應收帳款與關聯方往來疑點是真實的尾部風險，全倉押注現股並不划算；但用極小比例資金（0.25–0.5% NAV）同時布局「現股試單＋到期涵蓋年報與 ANSSI 的 call spread」，可以把下檔鎖在可承受的絕對金額內，同時不放棄這個高波動、高新聞流個股真正的上檔 convexity，這比完全站在場外（0% sizing）更能對應題材股該有的操作方式。

AGGRESSIVE VIEW COMPLETE
