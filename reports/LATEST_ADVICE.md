# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 14:03:25 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 21/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `60` W+L trades (`36W / 24L / 7BE`)
- **Rolling Win Rate**: **60.0%**
- **Profit Factor**: **0.56** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.02**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3020.89; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2951.05-3009.90] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 3251.31 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 3088.58; Candlestick Trigger: BEARISH_PIN_BAR
- JD100: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 26.29; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [25.76-26.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 990637.59; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [980883.30-982709.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 988086.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQH swept at 242764.48 (4-candle hold); M15 MSS: Bearish body close shift below 242778.16; POI: H4 BULLISH_FVG [241759.74-241838.50] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [243337.59-243396.81] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 242864.64; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine the break-even and profit-lock ratchet to require a full M15 candle close beyond the +1.0R threshold before engaging tight trailing protections, ensuring trades capture expansion targets.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3020.89; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2951.05-3009.90] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 3251.31 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 3088.58; Candlestick Trigger: BEARISH_PIN_BAR
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 26.29; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [25.76-26.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 990637.59; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [980883.30-982709.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 988086.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 242764.48 (4-candle hold); M15 MSS: Bearish body close shift below 242778.16; POI: H4 BULLISH_FVG [241759.74-241838.50] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [243337.59-243396.81] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 242864.64; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 9782.16; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 9717.29 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [9801.40-9807.23] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 9787.06
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2555.72-2586.54] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2623.41-2692.43] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2603.19
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [2236.01-2373.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2349.37-2461.38] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2357.84
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 88476.43 (3-candle hold); POI: H1 BULLISH_FVG [88412.01-88545.64] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [88526.40-88803.45] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88548.78; Pure PA: Support-to-Resistance polarity flip @ 88538.08; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 437.05 pt SL (x1.50 Jump gap buffer=655.58 pt) risks $6.56 (6.6%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [66963.45-67277.68] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 67782.68; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 41101.38 (4-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40953.69; Pure PA: Support-to-Resistance polarity flip @ 41964.23; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 488.21; awaiting 2-candle hold; POI: M15 BULLISH_IFVG [483.63-488.23] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [487.17-489.73] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 490.16; Pure PA: Support-to-Resistance polarity flip @ 493.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 16086.42 (2-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16133.67; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 5558.36; POI: H4 BULLISH_IFVG [5519.21-5524.51] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5561.70; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

