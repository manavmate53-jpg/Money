# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-02 01:53:05 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2927.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 55.20 (5-candle hold); POI: H1 BULLISH_BREAKER [56.42-57.61] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [57.24-59.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 57.44; Pure PA: Support-to-Resistance polarity flip @ 57.79; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- 1HZ25V: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [997944.23-1007312.09] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [1014245.62-1015008.90] reaches/exceeds H4 invalidation 978001.16
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1849.98 pt SL risks $9.25 (9.2%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2927.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 55.20 (5-candle hold); POI: H1 BULLISH_BREAKER [56.42-57.61] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [57.24-59.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 57.44; Pure PA: Support-to-Resistance polarity flip @ 57.79; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **1HZ25V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [997944.23-1007312.09] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [1014245.62-1015008.90] reaches/exceeds H4 invalidation 978001.16
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1849.98 pt SL risks $9.25 (9.2%), exceeding $2.00 hard cap.
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 22.32 pt SL risks $4.46 (4.5%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 2676.81; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2635.47; POI: H1 BULLISH_OB [2597.79-2640.07] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [2651.68-2653.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2632.92; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2545.97-2593.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2585.21
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 85611.76; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [85680.88-85712.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85606.63; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_IFVG [116394.27-116582.12] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 115338.29; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.21R <= +0.15R)
- **JD50**: MACRO_INVALIDATED: Liquidity: P4HL swept at 66287.39 (4-candle hold); Liquidity Watch: PDH wicked at 67050.40; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [64906.88-66065.92] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [66287.39-67679.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 67050.40; MACRO_INVALIDATED: BULLISH SL 66128.37 sits beyond H4 invalidation 66148.23
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42231.25 (4-candle hold); POI: H1 BULLISH_IFVG [41620.37-41657.05] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41970.06; Pure PA: Support-to-Resistance polarity flip @ 41917.92; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=-0.06R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Liquidity: EQH swept at 311.88 (3-candle hold); POI: H4 BULLISH_IFVG [307.91-309.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [316.11-320.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 309.57; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 15859.73; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15949.75-16013.15] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 15929.75; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 5392.32; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [5396.97-5401.81] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5409.60-5435.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5402.60; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

