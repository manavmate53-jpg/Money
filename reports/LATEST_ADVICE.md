# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-16 22:04:04 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 26/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2890.27; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2862.50-2890.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2862.50; Pure PA: Support-to-Resistance polarity flip @ 2890.27; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 25.20; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [24.39-24.92] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [25.92-26.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.27; Pure PA: Support-to-Resistance polarity flip @ 25.40; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1025506.74 (4-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1021618.54; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 261035.52 (3-candle hold); Liquidity Watch: P4HH wicked at 261198.75; awaiting 2-candle hold; POI: H4 BULLISH_OB [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [263074.72-267008.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 261198.75; Pure PA: Support-to-Resistance polarity flip @ 263074.72; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory post-IDM sweep confirmation candles and widen M15 pullback ATR spacing on Jump indices to absorb micro-spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2890.27; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2862.50-2890.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2862.50; Pure PA: Support-to-Resistance polarity flip @ 2890.27; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 25.20; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [24.39-24.92] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [25.92-26.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.27; Pure PA: Support-to-Resistance polarity flip @ 25.40; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1025506.74 (4-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1021618.54; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 261035.52 (3-candle hold); Liquidity Watch: P4HH wicked at 261198.75; awaiting 2-candle hold; POI: H4 BULLISH_OB [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [263074.72-267008.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 261198.75; Pure PA: Support-to-Resistance polarity flip @ 263074.72; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [9833.52-9848.90] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [9863.71-9878.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9856.67; Pure PA: Support-to-Resistance polarity flip @ 9867.50
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [2967.00-2984.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2977.39; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2344.10 (2-candle hold); POI: H4 BULLISH_IFVG [2248.14-2261.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2336.75; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 86095.23 (4-candle hold); POI: H4 BEARISH_FVG [86515.95-86835.68] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 118994.04 (3-candle hold); Liquidity: PDH swept at 119374.12 (4-candle hold); POI: H4 BULLISH_IFVG [117618.30-118744.81] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [119252.66-119500.81] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 119314.73; Pure PA: Support-to-Resistance polarity flip @ 119216.78; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [62365.69-62420.39] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [62294.19-63413.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 62365.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42924.22 (2-candle hold); POI: H1 BULLISH_IFVG [42661.29-42795.44] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [42861.10-43193.76] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42678.20; Pure PA: Support-to-Resistance polarity flip @ 42886.21; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [410.47-414.09] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [431.31-435.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 420.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 16087.68 (2-candle hold); POI: H4 BULLISH_IFVG [16091.06-16111.00] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16158.37-16196.02] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16050.33; Pure PA: Support-to-Resistance polarity flip @ 16124.13; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5504.11-5571.67] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5612.78-5635.60] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.55R <= +0.15R)

