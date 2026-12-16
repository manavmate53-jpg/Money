# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-16 17:57:32 UTC***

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
- JD75: H1_M15_UNALIGNED: POI: M15 BULLISH_BREAKER [2835.52-2857.53] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2890.27
- JD100: H1_M15_UNALIGNED: Liquidity: BSL swept at 25.14 (4-candle hold); POI: H1 BULLISH_OB [24.05-24.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 24.84; Pure PA: Support-to-Resistance polarity flip @ 25.40; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1017618.63 (2-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018878.06; Pure PA: Support-to-Resistance polarity flip @ 1020845.08; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 249322.42 resting in front of Bullish POI; POI: H4 BEARISH_FVG [261198.75-263074.72] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 261542.79

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory post-IDM sweep confirmation candles and widen M15 pullback ATR spacing on Jump indices to absorb micro-spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: M15 BULLISH_BREAKER [2835.52-2857.53] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2890.27
- **JD100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 25.14 (4-candle hold); POI: H1 BULLISH_OB [24.05-24.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 24.84; Pure PA: Support-to-Resistance polarity flip @ 25.40; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1017618.63 (2-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018878.06; Pure PA: Support-to-Resistance polarity flip @ 1020845.08; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 249322.42 resting in front of Bullish POI; POI: H4 BEARISH_FVG [261198.75-263074.72] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 261542.79
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 9861.45; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [9833.52-9848.90] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [9863.71-9878.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9843.60; Pure PA: Support-to-Resistance polarity flip @ 9867.50
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2982.37 (4-candle hold); POI: M15 BULLISH_BREAKER [2927.37-2946.33] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_BREAKER [2947.30-2969.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2955.53; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2272.33 (3-candle hold); POI: H4 BULLISH_IFVG [2248.14-2261.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2336.75; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 86281.02; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [86230.60-86281.02] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [86515.95-86835.68] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 86513.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 119405.55 (2-candle hold); POI: H4 BULLISH_IFVG [117618.30-118744.81] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [119607.51-119811.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 119314.73; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.49R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 63200.57; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 62677.80; POI: M15 BULLISH_IFVG [62781.74-62865.75] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [63716.90-65209.04] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 63671.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 42192.79; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 41375.2729 resting in front of Bullish POI; POI: H1 BEARISH_BREAKER [42381.66-42861.10] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42886.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 412.85 (3-candle hold); M15 MSS: Bullish body close shift above 416.35; POI: H1 BULLISH_IFVG [416.35-417.82] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [431.31-435.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 420.03; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: PDH swept at 16220.52 (3-candle hold); POI: H4 BULLISH_IFVG [16091.06-16111.00] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16158.37-16196.02] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16136.57; Candlestick Trigger: BULLISH_ENGULFING; MACRO_INVALIDATED: BEARISH entry zone [16172.56-16181.84] reaches/exceeds H4 invalidation 15931.70
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5504.11-5571.67] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5612.78-5635.60] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)

