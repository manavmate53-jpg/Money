# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 13:12:52 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `45` W+L trades (`26W / 19L / 7BE`)
- **Rolling Win Rate**: **57.8%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.59**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SUPPLY_DEMAND`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.06 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.41`** | **1.41%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`2678.03 - 2683.51`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2701.49`** | 23.46 points distance |
| **Take Profit 1 (TP1)** | **`2619.38`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2584.19`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2654.57 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- POI: H1 BULLISH_IFVG [2656.91-2657.45] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [2671.29-2674.43] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 2674.43
- Candlestick Trigger: BEARISH_PIN_BAR
- k-NN Analogs (k=20): 65.0% win rate, +1.05R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Disable immediate micro-trailing stops on entries exceeding 2.5R planned target; require price to clear internal M15 inducement before locking profit past 1.0R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 3286.91; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3219.10; Pure PA: Support-to-Resistance polarity flip @ 3276.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [26.41-26.67] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [27.59-28.26] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.89; Pure PA: Support-to-Resistance polarity flip @ 27.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-998351.18] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.29R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 242392.19 (3-candle hold); POI: H4 BULLISH_FVG [239463.25-239664.39] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [241939.50-242748.46] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 239921.23; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 9690.32; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9687.42-9690.96] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9732.77-9747.28] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9703.14; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2154.27; Pure PA: Support-to-Resistance polarity flip @ 2198.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BEARISH_IFVG [88655.75-88717.09] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88603.87; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 117168.36 (3-candle hold); M15 MSS: Bullish body close shift above 117724.11; POI: H4 BULLISH_OB [115451.19-116740.32] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117983.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 68124.55 (4-candle hold); POI: M15 BULLISH_IFVG [68071.49-68514.84] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [68476.03-68806.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 68447.31; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 41838.26 (4-candle hold); POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41973.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 16416.72 (3-candle hold); POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [16422.99-16494.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16361.97; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5516.13; awaiting 2-candle hold; Liquidity: BSL swept at 5541.63 (4-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5521.13; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

