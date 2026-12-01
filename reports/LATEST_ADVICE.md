# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 09:27:09 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `20` W+L trades (`9W / 11L / 7BE`)
- **Rolling Win Rate**: **45.0%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.72**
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
- JD75: H1_M15_UNALIGNED: Liquidity: EQH swept at 3874.89 (4-candle hold); M15 MSS: Bearish body close shift below 3789.79; POI: H1 BULLISH_IFVG [3727.58-3738.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3775.07-3788.29] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3802.25; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 32.42; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 32.98; POI: H4 BEARISH_FVG [33.52-34.58] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 962934.45 (5-candle hold); POI: H4 BULLISH_FVG [953658.21-954729.26] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [954849.51-957778.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 953658.21; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: MACRO_INVALIDATED: Liquidity: P4HH swept at 234640.33 (4-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [234775.63-234990.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 233137.82; MACRO_INVALIDATED: BEARISH SL 235947.74 sits beyond H4 invalidation 235209.83

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 3874.89 (4-candle hold); M15 MSS: Bearish body close shift below 3789.79; POI: H1 BULLISH_IFVG [3727.58-3738.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3775.07-3788.29] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3802.25; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 32.42; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 32.98; POI: H4 BEARISH_FVG [33.52-34.58] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 962934.45 (5-candle hold); POI: H4 BULLISH_FVG [953658.21-954729.26] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [954849.51-957778.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 953658.21; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 234640.33 (4-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [234775.63-234990.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 233137.82; MACRO_INVALIDATED: BEARISH SL 235947.74 sits beyond H4 invalidation 235209.83
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9696.75 (4-candle hold); POI: M15 BULLISH_OB [9690.96-9699.36] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9711.02; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2984.91 (2-candle hold); POI: M15 BULLISH_IFVG [2998.25-2998.66] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3027.71-3056.68] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1967.29-1971.75] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1944.34
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [89051.50-89109.86] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89245.29; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [119923.31-120856.15] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 120396.85; Pure PA: Support-to-Resistance polarity flip @ 121118.46
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [73871.31-75249.73] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 80376.08 resting in front of Bearish POI
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42175.87 (3-candle hold); Inducement Warning: Unswept IDM at 45922.3486 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 42517.65
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 4.84 pt SL risks $2.42 (2.4%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 15810.87 (4-candle hold); POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; Pure PA: Support-to-Resistance polarity flip @ 15812.62; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5609.29 (5-candle hold); POI: H1 BULLISH_IFVG [5622.68-5623.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5644.88-5653.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

