# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 09:17:36 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `48` W+L trades (`27W / 21L / 7BE`)
- **Rolling Win Rate**: **56.2%**
- **Profit Factor**: **0.51** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.12**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3249.49 (5-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3447.21-3572.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3359.98; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 23.61 (3-candle hold); POI: H1 BULLISH_IFVG [23.59-24.00] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 23.88; Pure PA: Support-to-Resistance polarity flip @ 23.96; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [999396.61-1000064.34] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [998851.39-1001053.23] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 247702.58; POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247320.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory M15 structural displacement confirmation and require at least 3 sweep confirmation candles prior to limit order deployment on synthetic index pullbacks.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3249.49 (5-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3447.21-3572.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3359.98; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 23.61 (3-candle hold); POI: H1 BULLISH_IFVG [23.59-24.00] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 23.88; Pure PA: Support-to-Resistance polarity flip @ 23.96; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [999396.61-1000064.34] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [998851.39-1001053.23] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 247702.58; POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247320.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9768.28 (4-candle hold); POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9757.90-9758.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9754.54; Pure PA: Support-to-Resistance polarity flip @ 9749.67; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2644.29-2651.40] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2718.28-2756.85] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2715.52; Pure PA: Support-to-Resistance polarity flip @ 2737.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2236.01-2373.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 207.80 pt SL (x1.50 Jump gap buffer=311.70 pt) risks $3.12 (3.1%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 120953.58 (2-candle hold); POI: H4 BULLISH_IFVG [120604.88-121091.20] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.52R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [67149.01-67533.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 67991.97; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [39732.34-40004.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [40383.04-40587.87] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [482.97-502.18] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 16437.47; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [16435.13-16437.04] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [16422.99-16494.06] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16416.99; Pure PA: Support-to-Resistance polarity flip @ 16447.89; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 5529.10; POI: H4 BULLISH_OB [5485.90-5539.34] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5549.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

