# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 21:48:53 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 39/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2705.20 (3-candle hold); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2731.05
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [45.74-46.17] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [46.87-47.12] (IDM_SWEPT_CONFIRMED)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [985412.99-987880.10] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [988933.15-990481.71] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 990481.71; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.30R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [267366.17-267394.68] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2705.20 (3-candle hold); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2731.05
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [45.74-46.17] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [46.87-47.12] (IDM_SWEPT_CONFIRMED)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [985412.99-987880.10] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [988933.15-990481.71] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 990481.71; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.30R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [267366.17-267394.68] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 9850.91 (4-candle hold); POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9853.04; Pure PA: Support-to-Resistance polarity flip @ 9869.34; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2807.23 (4-candle hold); POI: H4 BULLISH_IFVG [2716.74-2785.09] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2818.85-2857.49] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2799.84; Pure PA: Support-to-Resistance polarity flip @ 2797.93; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [2617.57-2645.60] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [2680.01-2684.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2641.22; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 85231.52; awaiting 3-candle hold; Liquidity Watch: EQH wicked at 85348.29; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [85356.02-85406.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85310.34; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [118529.42-119571.44] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [120927.61-122086.06] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120846.11
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 62734.17 (4-candle hold); M15 MSS: Bearish body close shift below 63000.13; POI: H4 BULLISH_OB [59156.31-60806.02] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [63118.88-63508.57] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 61941.26; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42804.84 (4-candle hold); POI: H4 BULLISH_OB [42279.73-43759.91] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42883.56; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 326.31 (3-candle hold); POI: H1 BULLISH_IFVG [324.52-325.21] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [328.67-335.42] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 331.88; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 15918.11 (4-candle hold); POI: M15 BULLISH_OB [15908.10-15918.20] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15997.33-16022.20] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 5417.56 (4-candle hold); POI: H1 BULLISH_IFVG [5421.98-5422.61] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [5438.57-5474.80] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

