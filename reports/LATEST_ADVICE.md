# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 04:07:24 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 21/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `59` W+L trades (`35W / 24L / 7BE`)
- **Rolling Win Rate**: **59.3%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.89**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3020.89; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [3024.34-3031.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3088.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: PDH swept at 26.30 (4-candle hold); POI: H1 BULLISH_BREAKER [24.80-25.54] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Pure PA: Support-to-Resistance polarity flip @ 25.69; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [980883.30-982709.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 985889.28; Pure PA: Support-to-Resistance polarity flip @ 986913.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQL swept at 238016.29 (2-candle hold); POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [239885.37-240126.20] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238079.84; Pure PA: Support-to-Resistance polarity flip @ 240126.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Refine the trailing profit-lock ratchet to require at least 1.0R expansion before moving stop-loss to +0.25R, preventing premature exits on high-volatility Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3020.89; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [3024.34-3031.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3088.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 26.30 (4-candle hold); POI: H1 BULLISH_BREAKER [24.80-25.54] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Pure PA: Support-to-Resistance polarity flip @ 25.69; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [980883.30-982709.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 985889.28; Pure PA: Support-to-Resistance polarity flip @ 986913.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 238016.29 (2-candle hold); POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [239885.37-240126.20] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238079.84; Pure PA: Support-to-Resistance polarity flip @ 240126.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9783.27 (3-candle hold); POI: H4 BEARISH_IFVG [9794.88-9797.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9794.88; Pure PA: Support-to-Resistance polarity flip @ 9796.96; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2477.63; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 2482.09; POI: H1 BULLISH_IFVG [2482.09-2484.52] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2490.60-2497.92] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2490.60; Pure PA: Support-to-Resistance polarity flip @ 2485.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2280.15 (3-candle hold); POI: H4 BULLISH_IFVG [2247.58-2304.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2288.93; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 88603.90; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [88548.78-88591.12] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [88526.40-88803.45] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88548.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 119585.69 (4-candle hold); POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [119967.76-120467.77] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120443.84; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [66998.37-67001.97] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 66998.37; Pure PA: Support-to-Resistance polarity flip @ 67774.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 42791.06 (5-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41926.97; Pure PA: Support-to-Resistance polarity flip @ 42486.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 488.21; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [478.29-484.45] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [488.20-497.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 493.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16158.64; Pure PA: Support-to-Resistance polarity flip @ 16202.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 5521.40; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5501.32-5511.10] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [5520.72-5572.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5501.32; Pure PA: Support-to-Resistance polarity flip @ 5511.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

