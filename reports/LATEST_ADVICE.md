# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-28 15:52:42 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 37/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: EQL swept at 2792.38 (4-candle hold); POI: M15 BULLISH_IFVG [2779.33-2794.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 44.28 (5-candle hold); M15 MSS: Bullish body close shift above 44.51; POI: H4 BULLISH_FVG [42.23-44.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [44.99-45.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 45.25; Candlestick Trigger: BULLISH_ENGULFING; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.15, H4 conf=0.84); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 998917.28 (3-candle hold); POI: H1 BULLISH_IFVG [1004278.09-1004983.87] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1002159.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [258070.64-259833.25] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256971.67; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2792.38 (4-candle hold); POI: M15 BULLISH_IFVG [2779.33-2794.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 44.28 (5-candle hold); M15 MSS: Bullish body close shift above 44.51; POI: H4 BULLISH_FVG [42.23-44.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [44.99-45.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 45.25; Candlestick Trigger: BULLISH_ENGULFING; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.15, H4 conf=0.84); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 998917.28 (3-candle hold); POI: H1 BULLISH_IFVG [1004278.09-1004983.87] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1002159.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [258070.64-259833.25] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256971.67; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 9863.01; awaiting 2-candle hold; POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 9866.87; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2696.03; awaiting 3-candle hold; POI: H4 BEARISH_BREAKER [2705.14-2795.90] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2709.65
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2380.30-2455.84] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2487.84-2573.94] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2512.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 85090.72 (3-candle hold); POI: H4 BULLISH_OB [84555.87-84869.55] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [85213.04-85328.41] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85283.96; Pure PA: Support-to-Resistance polarity flip @ 85328.41; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [120928.87-120940.63] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 124260.7 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 121622.03
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [59156.31-60806.02] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [61740.41-61776.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 60663.52; Pure PA: Support-to-Resistance polarity flip @ 61183.20; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 43413.08; POI: H4 BULLISH_OB [42279.73-43759.91] (NO_IDM_NEEDED)
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [332.39-334.60] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [340.33-341.90] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 336.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16211.60 (4-candle hold); POI: H1 BULLISH_IFVG [16166.38-16198.20] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16150.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [5463.73-5496.46] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5489.21-5493.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5489.21; Pure PA: Support-to-Resistance polarity flip @ 5493.68; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

