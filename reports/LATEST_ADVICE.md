# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-11 09:42:50 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 20/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `57` W+L trades (`33W / 24L / 7BE`)
- **Rolling Win Rate**: **57.9%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.36**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3226.07 (3-candle hold); POI: H4 BULLISH_FVG [3097.86-3151.04] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3168.77; Pure PA: Support-to-Resistance polarity flip @ 3162.46; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 26.30 (3-candle hold); POI: H1 BULLISH_IFVG [25.64-25.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 989708.85 (4-candle hold); M15 MSS: Bearish body close shift below 986557.58; POI: M15 BULLISH_FVG [984284.80-985791.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 986913.59; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQL swept at 235039.08 (4-candle hold); POI: H1 BULLISH_IFVG [234310.56-235857.59] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [238392.34-239340.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 237053.89; Pure PA: Support-to-Resistance polarity flip @ 238744.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Mandate that no limit pullback order be executed without a confirmed M15 inducement sweep and at least 3 displacement candles respecting the H4 bias.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3226.07 (3-candle hold); POI: H4 BULLISH_FVG [3097.86-3151.04] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3168.77; Pure PA: Support-to-Resistance polarity flip @ 3162.46; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 26.30 (3-candle hold); POI: H1 BULLISH_IFVG [25.64-25.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 989708.85 (4-candle hold); M15 MSS: Bearish body close shift below 986557.58; POI: M15 BULLISH_FVG [984284.80-985791.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 986913.59; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 235039.08 (4-candle hold); POI: H1 BULLISH_IFVG [234310.56-235857.59] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [238392.34-239340.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 237053.89; Pure PA: Support-to-Resistance polarity flip @ 238744.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9816.19 (2-candle hold); Inducement Warning: Unswept IDM at 9717.29 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [9817.23-9822.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9794.88; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2460.45-2474.32] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2507.03-2518.83] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2497.21; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2349.37-2461.38] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2392.12; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [88451.54-88556.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88547.14; Pure PA: Support-to-Resistance polarity flip @ 88538.08; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 120513.62 (2-candle hold); M15 MSS: Bearish body close shift below 120220.14; POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120055.73; Pure PA: Support-to-Resistance polarity flip @ 120050.75; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [65639.87-65721.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 65989.72; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [41059.27-41727.37] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [41695.87-41790.49] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42305.56; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 510.60 (4-candle hold); POI: M15 BULLISH_IFVG [498.34-500.39] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [505.15-506.30] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 504.50; Pure PA: Support-to-Resistance polarity flip @ 510.80; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 16147.50; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 16133.78; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16151.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5525.45 (5-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5531.46; Pure PA: Support-to-Resistance polarity flip @ 5556.01; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

