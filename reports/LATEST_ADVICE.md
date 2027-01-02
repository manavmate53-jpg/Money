# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-02 02:13:03 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2888.60; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2927.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [56.42-57.61] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [57.24-59.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 57.44; Pure PA: Support-to-Resistance polarity flip @ 57.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [997944.23-1007312.09] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [1014257.54-1014996.98] reaches/exceeds H4 invalidation 978001.16
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1889.74 pt SL risks $9.45 (9.4%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2888.60; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2927.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [56.42-57.61] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [57.24-59.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 57.44; Pure PA: Support-to-Resistance polarity flip @ 57.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [997944.23-1007312.09] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [1014257.54-1014996.98] reaches/exceeds H4 invalidation 978001.16
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1889.74 pt SL risks $9.45 (9.4%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9761.31 (3-candle hold); M15 MSS: Bearish body close shift below 9733.15; POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9740.89; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=6.19, H4 conf=0.74); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2676.81 (3-candle hold); M15 MSS: Bearish body close shift below 2635.47; POI: H1 BULLISH_OB [2597.79-2640.07] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [2651.68-2653.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2617.36; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2545.97-2593.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2571.40
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 85611.76; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [85680.88-85712.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85606.63; Candlestick Trigger: BULLISH_PIN_BAR
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 114920.30; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_IFVG [116394.27-116582.12] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 115338.29; Candlestick Trigger: BULLISH_ENGULFING
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 67050.40 (2-candle hold); POI: H4 BULLISH_IFVG [64906.88-66065.92] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [66287.39-67679.24] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 41917.42 (2-candle hold); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41848.14; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 311.04 (3-candle hold); Liquidity Watch: PDH wicked at 312.01; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [307.91-309.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [316.11-320.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 309.57; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 15916.60 (2-candle hold); POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15949.75-16013.15] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 15939.31; Pure PA: Support-to-Resistance polarity flip @ 15916.60; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5383.75 (3-candle hold); M15 MSS: Bullish body close shift above 5409.07; POI: H1 BULLISH_IFVG [5402.11-5406.96] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5409.60-5435.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5421.80; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

