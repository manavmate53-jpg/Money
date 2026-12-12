# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 21:42:34 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 22/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `61` W+L trades (`37W / 24L / 7BE`)
- **Rolling Win Rate**: **60.7%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.26**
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
- JD75: H1_M15_UNALIGNED: Liquidity: SSL swept at 2990.99 (3-candle hold); POI: M15 BULLISH_IFVG [2992.73-3006.01] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2991.64-3037.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3020.89; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for JD100 by active_filters.json
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 981162.56 (3-candle hold); POI: H4 BULLISH_IFVG [980883.30-982709.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 979492.56; Pure PA: Support-to-Resistance polarity flip @ 983850.53; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 243403.44 (4-candle hold); Inducement Warning: Unswept IDM at 238778.97 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 242864.64; Candlestick Trigger: BULLISH_PIN_BAR

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce strict M15 candle close confirmation and displacement prior to POI limit order execution to prevent premature entry traps.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2990.99 (3-candle hold); POI: M15 BULLISH_IFVG [2992.73-3006.01] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2991.64-3037.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3020.89; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for JD100 by active_filters.json
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 981162.56 (3-candle hold); POI: H4 BULLISH_IFVG [980883.30-982709.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 979492.56; Pure PA: Support-to-Resistance polarity flip @ 983850.53; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 243403.44 (4-candle hold); Inducement Warning: Unswept IDM at 238778.97 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 242864.64; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9772.37 (2-candle hold); M15 MSS: Bearish body close shift below 9783.92; POI: H4 BULLISH_IFVG [9711.58-9721.74] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [9773.91-9777.16] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9781.63; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2555.72-2586.54] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2623.41-2692.43] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2569.50; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 2271.87 (3-candle hold); POI: H4 BULLISH_IFVG [2247.58-2304.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2299.91; Pure PA: Support-to-Resistance polarity flip @ 2338.28; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH SL 2250.51 sits beyond H4 invalidation 2269.64
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 88107.42 (4-candle hold); POI: H1 BEARISH_FVG [88199.40-88417.52] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88310.02; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 117216.70 (3-candle hold); POI: H4 BULLISH_IFVG [117004.88-117639.52] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [118061.30-118357.93] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 118985.84; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [65416.56-65577.54] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [65872.82-66003.22] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 65504.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 40799.19 (2-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [40953.69-41964.23] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 40953.69; Pure PA: Support-to-Resistance polarity flip @ 41244.09; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 485.64 (4-candle hold); Liquidity Watch: P4HH wicked at 496.07; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [490.61-490.90] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 501.02 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 493.03; Pure PA: Support-to-Resistance polarity flip @ 493.03; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16133.67; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 5587.29; POI: H4 BULLISH_IFVG [5564.32-5581.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5587.90; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

