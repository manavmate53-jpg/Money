# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 07:42:31 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: PDL swept at 2916.87 (3-candle hold); POI: M15 BULLISH_IFVG [2921.19-2926.62] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 3251.31 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2932.53; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Liquidity: PDL swept at 25.10 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 25.31; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 974707.29 (5-candle hold); POI: H4 BULLISH_IFVG [979865.23-980306.33] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [985081.73-993819.28] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 985303.05; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [238778.97-243403.44] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce strict M15 candle close confirmation and displacement prior to POI limit order execution to prevent premature entry traps.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2916.87 (3-candle hold); POI: M15 BULLISH_IFVG [2921.19-2926.62] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 3251.31 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2932.53; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 25.10 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 25.31; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 974707.29 (5-candle hold); POI: H4 BULLISH_IFVG [979865.23-980306.33] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [985081.73-993819.28] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 985303.05; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [238778.97-243403.44] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [9742.01-9787.63] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [9806.73-9824.34] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9807.86
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2623.41-2692.43] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2727.16-2741.20] (IDM_SWEPT_CONFIRMED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=5.62, H4 conf=0.71); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2216.30 (3-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2274.95-2340.89] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 2269.64; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [87983.09-88011.74] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 87897.32; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 116868.91 (4-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [116823.55-117158.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 116868.91; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 531.08 pt SL (x1.50 Jump gap buffer=796.62 pt) risks $7.97 (8.0%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 42415.01; awaiting 2-candle hold; POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 41772.83; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 488.21 (4-candle hold); M15 MSS: Bullish body close shift above 486.37; POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [478.26-493.13] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 485.96; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 16238.09 (2-candle hold); M15 MSS: Bearish body close shift below 16222.13; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16158.37; Pure PA: Support-to-Resistance polarity flip @ 16202.81; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.98 exceeds live advisor $1.50 (1.5%) ceiling

