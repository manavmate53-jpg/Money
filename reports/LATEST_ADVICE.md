# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 12:37:40 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `44` W+L trades (`25W / 19L / 7BE`)
- **Rolling Win Rate**: **56.8%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.34**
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [3243.09-3282.63] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [26.41-26.67] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [27.59-28.26] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.21; Pure PA: Support-to-Resistance polarity flip @ 27.26; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-998351.18] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 242392.19; awaiting 2-candle hold; POI: H4 BULLISH_FVG [239463.25-239664.39] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [242284.30-243085.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Implement a trailing ATR buffer for break-even ratcheting to prevent premature stop-outs during minor synthetic index retracements while maintaining a minimum planned R:R of 3.0.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [3243.09-3282.63] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [26.41-26.67] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [27.59-28.26] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.21; Pure PA: Support-to-Resistance polarity flip @ 27.26; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-998351.18] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 242392.19; awaiting 2-candle hold; POI: H4 BULLISH_FVG [239463.25-239664.39] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [242284.30-243085.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 9701.92; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [9691.94-9716.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9732.77-9747.28] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9721.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [2644.78-2645.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2669.12-2674.43] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2674.43; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2152.64 (2-candle hold); POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2154.27; Pure PA: Support-to-Resistance polarity flip @ 2155.55; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDL swept at 88675.45 (3-candle hold); POI: M15 BULLISH_IFVG [88665.38-88692.40] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [88721.17-88799.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88749.07; Pure PA: Support-to-Resistance polarity flip @ 88715.89; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: MACRO_INVALIDATED: Liquidity: BSL swept at 117483.58 (2-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 116823.55; MACRO_INVALIDATED: BEARISH entry zone [117423.68-117520.42] reaches/exceeds H4 invalidation 114335.41
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 68124.55 (2-candle hold); POI: M15 BULLISH_IFVG [68071.49-68514.84] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [68476.03-68806.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 68447.31; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 41838.26 (2-candle hold); POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41973.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 501.78
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 16421.25; awaiting 2-candle hold; POI: M15 BULLISH_IFVG [16403.92-16415.32] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [16414.89-16512.70] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16421.25; Pure PA: Support-to-Resistance polarity flip @ 16447.89; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5541.63 (2-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5521.13; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

