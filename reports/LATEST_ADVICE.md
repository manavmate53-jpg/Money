# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-02 10:28:36 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: EQH swept at 2848.64 (4-candle hold); POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2848.10; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 60.86 (4-candle hold); POI: H4 BULLISH_FVG [58.99-59.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 59.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: MACRO_INVALIDATED: Liquidity Watch: P4HH wicked at 1018066.25; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1014203.29-1016088.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1014203.29; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [1019258.78-1019904.25] reaches/exceeds H4 invalidation 978001.16
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 281777.19; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [283052.47-283560.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 280624.19; Pure PA: Support-to-Resistance polarity flip @ 282882.10; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2848.64 (4-candle hold); POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2848.10; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 60.86 (4-candle hold); POI: H4 BULLISH_FVG [58.99-59.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 59.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: MACRO_INVALIDATED: Liquidity Watch: P4HH wicked at 1018066.25; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1014203.29-1016088.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1014203.29; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [1019258.78-1019904.25] reaches/exceeds H4 invalidation 978001.16
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 281777.19; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [283052.47-283560.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 280624.19; Pure PA: Support-to-Resistance polarity flip @ 282882.10; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9721.30 (3-candle hold); POI: H1 BULLISH_IFVG [9733.58-9741.12] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9748.67; Pure PA: Support-to-Resistance polarity flip @ 9740.89; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2689.98-2695.19] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2734.02 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2683.34
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2545.97-2593.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2585.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [85077.34-85237.89] (NO_IDM_NEEDED); k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [115395.29-115626.34] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [116394.27-116582.12] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 115990.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: EQH swept at 67089.46 (2-candle hold); POI: H1 BULLISH_IFVG [65735.92-66345.70] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_BREAKER [66675.66-66888.33] (NO_IDM_NEEDED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 41327.81 (2-candle hold); POI: M15 BULLISH_IFVG [41170.41-41347.25] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41848.14; Pure PA: Support-to-Resistance polarity flip @ 41725.29; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 318.77 (4-candle hold); Liquidity Watch: BSL wicked at 320.08; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [316.11-320.39] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [321.18-322.16] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 317.75; Pure PA: Support-to-Resistance polarity flip @ 318.77; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15949.75-16013.15] (CLEAR_DIRECT_POI); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 5423.92; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [5416.34-5416.72] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5436.02-5448.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5416.34; Pure PA: Support-to-Resistance polarity flip @ 5421.80; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

