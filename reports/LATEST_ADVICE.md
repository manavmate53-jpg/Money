# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-02 20:07:57 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 43/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2813.61 (3-candle hold); POI: H1 BULLISH_IFVG [2846.05-2850.86] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2939.25-2981.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2848.10; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [60.22-61.91] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 60.90; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.28, H4 conf=0.72); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: SSL swept at 1006942.10 (2-candle hold); POI: H4 BULLISH_FVG [997944.23-1007312.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 1008368.62; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [279446.87-283052.47] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [290301.23-290652.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 289833.60

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2813.61 (3-candle hold); POI: H1 BULLISH_IFVG [2846.05-2850.86] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2939.25-2981.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2848.10; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [60.22-61.91] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 60.90; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.28, H4 conf=0.72); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 1006942.10 (2-candle hold); POI: H4 BULLISH_FVG [997944.23-1007312.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 1008368.62; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [279446.87-283052.47] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [290301.23-290652.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 289833.60
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 9642.02; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [9642.94-9648.09] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9648.09; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2736.46; awaiting 3-candle hold; POI: H4 BULLISH_OB [2585.40-2683.34] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2756.98-2841.62] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2543.40 (2-candle hold); M15 MSS: Bearish body close shift below 2556.13; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2545.97-2593.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2542.30; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [84854.90-84996.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [85077.34-85237.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85096.75; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 115338.29 (2-candle hold); Liquidity Watch: P4HH wicked at 115570.76; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [115139.58-115520.91] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [116394.27-116582.12] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 115990.42; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 66228.29 (2-candle hold); POI: H1 BEARISH_FVG [66759.95-66955.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 67041.47; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 42624.96; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [42241.00-43115.68] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [43115.68-43877.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42426.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 334.16 (5-candle hold); M15 MSS: Bearish body close shift below 330.35; POI: H4 BULLISH_IFVG [316.11-320.39] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [322.18-324.35] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 317.75; Pure PA: Support-to-Resistance polarity flip @ 323.11; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 15727.99 (2-candle hold); M15 MSS: Bullish body close shift above 15745.86; POI: H1 BULLISH_IFVG [15791.34-15793.82] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [15791.88-15916.44] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 15849.16; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 5443.97; awaiting 3-candle hold; POI: H4 BULLISH_FVG [5416.34-5416.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5436.02-5448.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5448.26

