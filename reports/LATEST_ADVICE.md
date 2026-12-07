# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 14:12:30 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `46` W+L trades (`26W / 20L / 7BE`)
- **Rolling Win Rate**: **56.5%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.1%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.96**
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
- JD75: MACRO_INVALIDATED: Liquidity: P4HL swept at 3275.02 (4-candle hold); POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BULLISH entry zone [3211.80-3222.68] reaches/falls below H4 invalidation 3243.09
- JD100: H1_M15_UNALIGNED: Liquidity: PDL swept at 26.14 (3-candle hold); Liquidity: BSL swept at 26.89 (4-candle hold); M15 MSS: Bearish body close shift below 26.84; POI: H1 BULLISH_IFVG [25.89-26.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 26.82; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.35R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1000302.35 (2-candle hold); POI: H4 BULLISH_FVG [991533.51-997054.49] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [999584.22-1001265.04] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 240471.17 (4-candle hold); POI: H4 BULLISH_FVG [239463.25-239664.39] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [241939.50-242748.46] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.37R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict maximum position sizing parameters and mandate M15 inducement sweep confirmation prior to POI limit execution.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: P4HL swept at 3275.02 (4-candle hold); POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BULLISH entry zone [3211.80-3222.68] reaches/falls below H4 invalidation 3243.09
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 26.14 (3-candle hold); Liquidity: BSL swept at 26.89 (4-candle hold); M15 MSS: Bearish body close shift below 26.84; POI: H1 BULLISH_IFVG [25.89-26.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 26.82; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.35R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1000302.35 (2-candle hold); POI: H4 BULLISH_FVG [991533.51-997054.49] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [999584.22-1001265.04] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 240471.17 (4-candle hold); POI: H4 BULLISH_FVG [239463.25-239664.39] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [241939.50-242748.46] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.37R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [9671.96-9674.07] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9732.77-9747.28] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9693.50; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2657.45 (3-candle hold); POI: H1 BULLISH_IFVG [2663.36-2670.76] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2756.85 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2674.43; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2154.27; Pure PA: Support-to-Resistance polarity flip @ 2198.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 88475.03; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [88483.13-88515.12] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 88900.53 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 88627.15; Candlestick Trigger: BEARISH_PIN_BAR
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 117724.11; POI: H4 BULLISH_IFVG [117741.72-118597.74] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117983.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [68071.49-68514.84] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [68829.95-69665.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 69107.69; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 41838.26 (4-candle hold); POI: H4 BULLISH_IFVG [42147.54-42164.16] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [42459.83-42813.70] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 42501.06; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 501.78; Candlestick Trigger: BULLISH_PIN_BAR
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [16353.31-16392.61] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 16388.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5516.13 (3-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5532.19; Pure PA: Support-to-Resistance polarity flip @ 5545.91; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

