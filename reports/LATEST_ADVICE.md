# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-17 06:33:04 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 26/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `69` W+L trades (`41W / 28L / 7BE`)
- **Rolling Win Rate**: **59.4%**
- **Profit Factor**: **0.63** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.66**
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
- JD75: H1_M15_UNALIGNED: Liquidity: EQL swept at 2916.03 (3-candle hold); POI: H4 BULLISH_IFVG [2862.50-2890.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2905.54; Pure PA: Support-to-Resistance polarity flip @ 2926.38; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 25.64; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 25.58; POI: H4 BULLISH_IFVG [24.97-25.40] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 25.83 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 25.27; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1022391.42 (2-candle hold); Liquidity: BSL swept at 1022769.04 (4-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1021618.54; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [257064.60-260228.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 257718.03; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce a mandatory M15 candle close confirmation past the inducement level and require a minimum ATR buffer of 0.50 on stop-loss placements for all Jump indices to prevent noise stop-outs.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2916.03 (3-candle hold); POI: H4 BULLISH_IFVG [2862.50-2890.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2905.54; Pure PA: Support-to-Resistance polarity flip @ 2926.38; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 25.64; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 25.58; POI: H4 BULLISH_IFVG [24.97-25.40] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 25.83 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 25.27; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1022391.42 (2-candle hold); Liquidity: BSL swept at 1022769.04 (4-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1021618.54; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [257064.60-260228.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 257718.03; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 9870.12; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9856.67; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 3019.31 (4-candle hold); POI: H1 BULLISH_FVG [2984.17-2991.52] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2968.97; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2415.95-2464.90] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2464.90-2600.04] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 86077.59 (4-candle hold); POI: H1 BULLISH_IFVG [86299.83-86316.84] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [86515.95-86835.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 86276.84; Pure PA: Support-to-Resistance polarity flip @ 86513.42; MACRO_INVALIDATED: BULLISH entry zone [86253.80-86288.79] reaches/falls below H4 invalidation 87234.29
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [118744.81-120320.59] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 120311.50
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_BREAKER [62294.19-63413.58] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.66R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42063.79 (3-candle hold); POI: H1 BULLISH_OB [42196.46-42702.93] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 43642.2919 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 42678.20; Pure PA: Support-to-Resistance polarity flip @ 43211.23; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [429.47-430.32] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [431.31-435.60] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 422.37; Pure PA: Support-to-Resistance polarity flip @ 432.68; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [16091.06-16111.00] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16158.37-16196.02] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16136.57; Pure PA: Support-to-Resistance polarity flip @ 16124.13; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5597.12 (3-candle hold); POI: H4 BULLISH_IFVG [5581.01-5612.78] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5612.78-5635.60] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5612.37; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)

