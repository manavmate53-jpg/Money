# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 14:57:01 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: PDL swept at 3020.89 (4-candle hold); POI: H1 BULLISH_IFVG [2951.05-3009.90] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [3046.96-3097.86] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3088.58; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.72; awaiting 3-candle hold; Liquidity: EQH swept at 26.29 (3-candle hold); POI: M15 BULLISH_OB [25.45-25.86] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 25.69; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [980883.30-982709.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 988903.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 241541.62 (3-candle hold); Liquidity: EQH swept at 242764.48 (4-candle hold); M15 MSS: Bearish body close shift below 242778.16; POI: H4 BULLISH_FVG [241494.16-241541.62] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 242864.64; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine the break-even and profit-lock ratchet to require a full M15 candle close beyond the +1.0R threshold before engaging tight trailing protections, ensuring trades capture expansion targets.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 3020.89 (4-candle hold); POI: H1 BULLISH_IFVG [2951.05-3009.90] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [3046.96-3097.86] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3088.58; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.72; awaiting 3-candle hold; Liquidity: EQH swept at 26.29 (3-candle hold); POI: M15 BULLISH_OB [25.45-25.86] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 25.69; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [980883.30-982709.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 988903.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 241541.62 (3-candle hold); Liquidity: EQH swept at 242764.48 (4-candle hold); M15 MSS: Bearish body close shift below 242778.16; POI: H4 BULLISH_FVG [241494.16-241541.62] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 242864.64; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 9782.16 (4-candle hold); POI: H1 BEARISH_IFVG [9801.40-9807.23] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 9787.06; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2555.72-2586.54] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2623.41-2692.43] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2603.19; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 2357.84; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [2329.83-2337.54] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2349.37-2461.38] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2357.84; Pure PA: Support-to-Resistance polarity flip @ 2344.00
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 88476.43; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [88412.01-88417.52] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [88526.40-88803.45] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88548.78; Pure PA: Support-to-Resistance polarity flip @ 88489.04; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 411.91 pt SL (x1.50 Jump gap buffer=617.87 pt) risks $6.18 (6.2%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 68385.61 (4-candle hold); POI: H4 BULLISH_IFVG [66963.45-67277.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 67782.68; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 41338.15 (3-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40953.69; Pure PA: Support-to-Resistance polarity flip @ 41964.23; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 488.21 (3-candle hold); POI: M15 BULLISH_IFVG [490.41-491.35] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [491.35-493.73] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 490.16; Pure PA: Support-to-Resistance polarity flip @ 493.03; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 16089.30 (3-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16133.67; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 5590.49 (2-candle hold); M15 MSS: Bullish body close shift above 5558.36; POI: H4 BULLISH_IFVG [5564.32-5581.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5576.29; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

