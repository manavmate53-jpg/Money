# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 02:37:38 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 21/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `58` W+L trades (`34W / 24L / 7BE`)
- **Rolling Win Rate**: **58.6%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.75**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3020.89; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 3027.97; POI: M15 BULLISH_IFVG [3024.34-3031.17] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3088.58; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: SSL swept at 25.62 (4-candle hold); Liquidity Watch: P4HH wicked at 26.07; awaiting 3-candle hold; POI: H1 BULLISH_BREAKER [25.30-25.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [980883.30-982709.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 985889.28; Pure PA: Support-to-Resistance polarity flip @ 986913.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 238016.29; awaiting 2-candle hold; Liquidity: EQH swept at 238877.18 (3-candle hold); POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [239885.37-240126.20] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 238079.84; Pure PA: Support-to-Resistance polarity flip @ 240126.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Enforce mandatory minimum confirmation candles after internal inducement sweeps and widen trailing stop trigger thresholds to allow full execution of planned R:R targets.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3020.89; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 3027.97; POI: M15 BULLISH_IFVG [3024.34-3031.17] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3088.58; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 25.62 (4-candle hold); Liquidity Watch: P4HH wicked at 26.07; awaiting 3-candle hold; POI: H1 BULLISH_BREAKER [25.30-25.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [980883.30-982709.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 985889.28; Pure PA: Support-to-Resistance polarity flip @ 986913.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 238016.29; awaiting 2-candle hold; Liquidity: EQH swept at 238877.18 (3-candle hold); POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [239885.37-240126.20] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 238079.84; Pure PA: Support-to-Resistance polarity flip @ 240126.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 9717.29 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [9794.88-9797.06] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9796.96
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2469.62-2469.89] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2490.60-2497.92] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2485.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2276.05 (3-candle hold); POI: H4 BULLISH_IFVG [2247.58-2304.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2337.54; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 88476.43 (4-candle hold); POI: H1 BULLISH_IFVG [88396.63-88444.34] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [88526.40-88803.45] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88474.64; Pure PA: Support-to-Resistance polarity flip @ 88538.08; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 119585.69; awaiting 2-candle hold; Liquidity: P4HH swept at 120162.32 (4-candle hold); POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120443.84; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 66998.37 (3-candle hold); POI: H4 BULLISH_FVG [65872.82-66003.22] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 66377.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 42804.88 (3-candle hold); POI: H4 BULLISH_IFVG [40953.69-41952.82] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43023.94-43058.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41926.97; Pure PA: Support-to-Resistance polarity flip @ 42486.11; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 481.96 (4-candle hold); POI: H1 BULLISH_OB [478.29-484.45] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [488.20-497.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 493.03; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16225.01 (2-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16158.64; Pure PA: Support-to-Resistance polarity flip @ 16202.81; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: PDL swept at 5513.03 (2-candle hold); POI: H4 BULLISH_IFVG [5501.32-5511.10] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [5520.72-5572.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5501.32; Pure PA: Support-to-Resistance polarity flip @ 5524.51; MACRO_INVALIDATED: BULLISH entry zone [5512.85-5514.78] reaches/falls below H4 invalidation 5587.90

