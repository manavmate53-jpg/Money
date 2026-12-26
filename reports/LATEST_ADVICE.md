# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-26 21:07:53 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 36/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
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
- JD75: H1_M15_UNALIGNED: Liquidity: PDH swept at 2945.27 (3-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2947.05-2982.41] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2945.27; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 38.65 (5-candle hold); Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.24, H4 conf=0.86); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=-0.23R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1002550.51 (2-candle hold); POI: M15 BULLISH_IFVG [1002669.93-1002688.51] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 261232.85 (4-candle hold); POI: H4 BULLISH_BREAKER [259732.96-262279.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 265084.91; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 2945.27 (3-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2947.05-2982.41] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2945.27; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 38.65 (5-candle hold); Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.24, H4 conf=0.86); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=-0.23R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1002550.51 (2-candle hold); POI: M15 BULLISH_IFVG [1002669.93-1002688.51] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 261232.85 (4-candle hold); POI: H4 BULLISH_BREAKER [259732.96-262279.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 265084.91; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9893.29 (3-candle hold); POI: H4 BULLISH_IFVG [9885.03-9898.38] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [9906.82-9911.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9899.74; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [2746.42-2746.84] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2761.02; Pure PA: Support-to-Resistance polarity flip @ 2777.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2491.49 (3-candle hold); POI: H4 BULLISH_IFVG [2449.92-2459.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2508.03-2536.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2504.32; Pure PA: Support-to-Resistance polarity flip @ 2536.85; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 85105.18 (4-candle hold); Liquidity Watch: BSL wicked at 85249.70; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [85105.59-85253.44] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [85219.78-85237.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85105.62; Pure PA: Support-to-Resistance polarity flip @ 85237.26; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 123032.29; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [121436.03-122479.33] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [123082.41-123477.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 122982.53
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [57924.14-58408.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [59150.33-59831.54] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 59048.64; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 403.15 pt SL risks $4.03 (4.0%), exceeding $2.00 hard cap.
- **R_100**: RISK_CAP_EXCEEDED: Risk $2.00 exceeds live advisor $1.50 (1.5%) ceiling
- **BOOM1000**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 16086.84; POI: H4 BULLISH_OB [15948.11-16032.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16107.85-16142.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16092.52; Pure PA: Support-to-Resistance polarity flip @ 16103.09; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5504.65 (5-candle hold); M15 MSS: Bullish body close shift above 5493.37; POI: H4 BULLISH_OB [5438.57-5474.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [5496.63-5519.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5488.44; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

