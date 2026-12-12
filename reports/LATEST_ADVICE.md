# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 07:07:49 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2990.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: EQH swept at 26.29 (4-candle hold); POI: M15 BULLISH_IFVG [26.02-26.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.17; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 986913.59; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [980883.30-982709.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 985889.28; Pure PA: Support-to-Resistance polarity flip @ 986913.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 237227.59 (4-candle hold); M15 MSS: Bullish body close shift above 238512.82; POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [239885.37-240126.20] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238079.84; Pure PA: Support-to-Resistance polarity flip @ 240126.20; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Refine the trailing profit-lock ratchet to require at least 1.0R expansion before moving stop-loss to +0.25R, preventing premature exits on high-volatility Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2990.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: EQH swept at 26.29 (4-candle hold); POI: M15 BULLISH_IFVG [26.02-26.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.17; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 986913.59; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [980883.30-982709.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 985889.28; Pure PA: Support-to-Resistance polarity flip @ 986913.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 237227.59 (4-candle hold); M15 MSS: Bullish body close shift above 238512.82; POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [239885.37-240126.20] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238079.84; Pure PA: Support-to-Resistance polarity flip @ 240126.20; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 9717.29 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [9794.88-9797.06] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9796.96; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2507.03-2518.83] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2542.27-2569.50] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2511.86; Pure PA: Support-to-Resistance polarity flip @ 2518.83; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2272.25 (5-candle hold); POI: H4 BULLISH_IFVG [2247.58-2304.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2288.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 88235.17; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [88262.56-88269.03] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [88312.31-88332.06] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88247.69; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 119566.83; POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119314.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 67136.30; POI: H4 BULLISH_IFVG [66963.45-67277.68] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 71356.53 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 66998.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41926.97; Pure PA: Support-to-Resistance polarity flip @ 41964.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 496.10 (2-candle hold); POI: M15 BULLISH_OB [489.72-492.80] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [496.38-499.39] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 490.16; Pure PA: Support-to-Resistance polarity flip @ 493.03; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16158.64; Pure PA: Support-to-Resistance polarity flip @ 16202.81; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5519.21-5524.51] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5531.46; Pure PA: Support-to-Resistance polarity flip @ 5556.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

