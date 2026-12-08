# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 16:23:03 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `50` W+L trades (`29W / 21L / 7BE`)
- **Rolling Win Rate**: **58.0%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.65**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3260.24; awaiting 3-candle hold; Liquidity: EQH swept at 3286.91 (3-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3273.09-3274.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3209.94; Pure PA: Support-to-Resistance polarity flip @ 3302.99; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 25.26; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [24.41-24.95] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.57; Pure PA: Support-to-Resistance polarity flip @ 25.00; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [1001740.95-1003765.82] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1006010.77-1006277.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: BSL swept at 247837.50 (4-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [247836.66-248657.76] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247320.24; Pure PA: Support-to-Resistance polarity flip @ 246575.47; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the break-even and profit-lock trailing stop logic to require at least a 1.0R displacement before clamping the stop loss, preventing premature exits on high-probability setups.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3260.24; awaiting 3-candle hold; Liquidity: EQH swept at 3286.91 (3-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3273.09-3274.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3209.94; Pure PA: Support-to-Resistance polarity flip @ 3302.99; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 25.26; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [24.41-24.95] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.57; Pure PA: Support-to-Resistance polarity flip @ 25.00; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [1001740.95-1003765.82] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1006010.77-1006277.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 247837.50 (4-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [247836.66-248657.76] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247320.24; Pure PA: Support-to-Resistance polarity flip @ 246575.47; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9772.37 (3-candle hold); POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9759.62; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2727.16-2756.43] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2779.92-2859.10] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2727.16; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=2.68, H4 conf=0.73); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=-0.15R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2327.98 (4-candle hold); POI: H4 BULLISH_BREAKER [2236.01-2373.90] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2355.52-2383.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Pure PA: Support-to-Resistance polarity flip @ 2339.66; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [88487.83-88675.16] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88389.00; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 122360.40 (2-candle hold); POI: H4 BULLISH_FVG [121885.02-122140.15] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 121885.02; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.15R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 67724.04 (2-candle hold); POI: H1 BULLISH_IFVG [67497.53-67660.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 67991.97; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 40865.36; awaiting 2-candle hold; Liquidity: P4HH swept at 40956.47 (2-candle hold); POI: H4 BULLISH_IFVG [40478.71-40587.87] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [41754.24-42126.69] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 40383.04; Pure PA: Support-to-Resistance polarity flip @ 40799.19; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 490.03 (2-candle hold); POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [488.74-492.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 488.21; Pure PA: Support-to-Resistance polarity flip @ 496.39; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16144.32-16274.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 16289.83; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5572.51-5575.40] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5572.51; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

