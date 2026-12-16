# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-16 16:12:58 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 25/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `68` W+L trades (`41W / 27L / 7BE`)
- **Rolling Win Rate**: **60.3%**
- **Profit Factor**: **0.66** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.80**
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
- JD75: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [2815.53-2890.27] (NO_IDM_NEEDED)
- JD100: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [24.10-24.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: SSL swept at 1017887.50 (4-candle hold); Liquidity Watch: BSL wicked at 1019097.57; awaiting 2-candle hold; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018878.06; Pure PA: Support-to-Resistance polarity flip @ 1017887.50; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.64R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 249322.42 resting in front of Bullish POI; POI: H4 BEARISH_FVG [260354.76-263074.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 260633.12; Pure PA: Support-to-Resistance polarity flip @ 261542.79

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory post-IDM sweep confirmation candles and widen M15 pullback ATR spacing on Jump indices to absorb micro-spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [2815.53-2890.27] (NO_IDM_NEEDED)
- **JD100**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [24.10-24.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 1017887.50 (4-candle hold); Liquidity Watch: BSL wicked at 1019097.57; awaiting 2-candle hold; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018878.06; Pure PA: Support-to-Resistance polarity flip @ 1017887.50; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.64R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 249322.42 resting in front of Bullish POI; POI: H4 BEARISH_FVG [260354.76-263074.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 260633.12; Pure PA: Support-to-Resistance polarity flip @ 261542.79
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 9861.45; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [9833.52-9848.90] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [9863.71-9878.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9843.60; Pure PA: Support-to-Resistance polarity flip @ 9867.50
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2939.24; awaiting 3-candle hold; POI: H1 BULLISH_OB [2889.97-2920.94] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [2947.30-2969.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2939.24
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: EQL swept at 2273.63 (4-candle hold); POI: H4 BULLISH_IFVG [2248.14-2261.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2301.60; Pure PA: Support-to-Resistance polarity flip @ 2297.23; MACRO_INVALIDATED: BULLISH entry zone [2255.33-2261.57] reaches/falls below H4 invalidation 2272.33
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 86207.78 resting in front of Bullish POI; POI: H4 BEARISH_FVG [86283.23-86375.48] (NO_IDM_NEEDED)
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 119880.98 (2-candle hold); POI: H4 BULLISH_IFVG [117618.30-118744.81] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [119607.51-119811.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 119314.73; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 62505.99; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [62341.53-62628.51] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [62294.19-63413.58] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 62365.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 42192.79 (4-candle hold); POI: H1 BEARISH_BREAKER [42192.79-43053.81] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42287.24
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [415.45-418.22] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 420.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 16158.51; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16091.06-16111.00] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16158.37-16196.02] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16120.44; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 5565.71; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5549.96-5565.60] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 5573.62 resting in front of Bearish POI; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

