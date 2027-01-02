# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-02 18:18:14 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 42/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`STANDBY`** *(0/15 instruments passed all $100 execution gates)*
- **Directional Bias**: **NEUTRAL_NO_TRADE**
- **Market Regime**: `STANDBY_NO_ACTIONABLE_SETUP`
- **Primary Strategy**: `NONE`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.0 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.00`** | **0.0%** of $100 equity |
| **Required Margin** | `$0.00` | Leverage 1:1000 |
| **Entry Zone** | **`STANDBY (0/15 Actionable Setups)`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`N/A (Standby)`** | 0.00 points distance |
| **Take Profit 1 (TP1)** | **`N/A (Standby)`** | Planned R:R: **N/A (No Active Setup)** |
| **Take Profit 2 (TP2)** | **`N/A (Standby)`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`N/A (Standby)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **N/A (Awaiting Valid Entry)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- STEPINDEX: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2758.27-2765.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2801.87-2877.58] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2813.61; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [57.46-58.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 60.86; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.01, H4 conf=0.72); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQH swept at 1007855.76 (2-candle hold); POI: H4 BULLISH_FVG [997944.23-1007312.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 289833.60; awaiting 2-candle hold; POI: H4 BULLISH_OB [279446.87-283052.47] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2758.27-2765.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2801.87-2877.58] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2813.61; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [57.46-58.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 60.86; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.01, H4 conf=0.72); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 1007855.76 (2-candle hold); POI: H4 BULLISH_FVG [997944.23-1007312.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 289833.60; awaiting 2-candle hold; POI: H4 BULLISH_OB [279446.87-283052.47] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 9789.84 resting in front of Bearish POI; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2585.40-2683.34] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2756.98-2841.62] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2770.48; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2591.15 (4-candle hold); POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2545.97-2593.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2581.37; Pure PA: Support-to-Resistance polarity flip @ 2585.21; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 84945.31; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [84974.61-84986.82] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [85077.34-85237.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 84950.97; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 114591.42 (5-candle hold); POI: M15 BULLISH_OB [114765.35-115008.14] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [116394.27-116582.12] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [66037.31-66148.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [66759.95-66955.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 67041.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [42241.00-43115.68] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [43115.68-43877.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42426.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [327.24-329.06] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [330.60-332.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 329.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_BREAKER [15791.88-15916.44] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5443.97 (4-candle hold); POI: H4 BULLISH_FVG [5416.34-5416.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5436.02-5448.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5425.05; Pure PA: Support-to-Resistance polarity flip @ 5438.27; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

