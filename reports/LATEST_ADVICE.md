# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 19:12:35 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 11/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `22` W+L trades (`11W / 11L / 7BE`)
- **Rolling Win Rate**: **50.0%**
- **Profit Factor**: **0.34** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.99**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.12 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`30.70 - 30.81`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`31.17`** | 0.47 points distance |
| **Take Profit 1 (TP1)** | **`29.52`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`28.82`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`30.23 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI)
- Candlestick Trigger: BEARISH_ENGULFING
- k-NN Analogs (k=20): 55.0% win rate, +0.89R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 3776.75 (3-candle hold); POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3801.39; Pure PA: Support-to-Resistance polarity flip @ 3789.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [233481.27-234990.18] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 9713.24; POI: M15 BULLISH_IFVG [9703.52-9705.02] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9710.06; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2969.55 (2-candle hold); POI: H1 BULLISH_IFVG [2967.74-2969.55] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3043.54-3056.68] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2970.55; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2045.68 (2-candle hold); POI: H4 BULLISH_BREAKER [1935.52-2028.89] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [2035.74-2047.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2038.96; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 89609.67 (2-candle hold); POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [89567.26-89621.49] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89395.73; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 119516.58; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [119561.20-119608.23] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119516.58; Candlestick Trigger: BULLISH_ENGULFING
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 72849.59 (4-candle hold); POI: M15 BULLISH_IFVG [72655.17-73051.15] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73352.80-73553.06] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 399.36 pt SL risks $3.99 (4.0%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 363.61; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [361.04-361.75] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [364.32-370.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 356.88; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 15668.19 (4-candle hold); Liquidity Watch: P4HH wicked at 15713.30; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15752.54; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5594.32; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.29R <= +0.15R)

