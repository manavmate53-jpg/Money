# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-29 12:27:04 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 8/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `2` W+L trades (`0W / 2L / 7BE`)
- **Rolling Win Rate**: **0.0%**
- **Profit Factor**: **0.00** (Target: $\ge 1.50$)
- **Max Drawdown**: **2.2%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$97.82**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: EQH Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.80`** | **0.8%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`3755.38 - 3765.80`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3813.71`** | 53.12 points distance |
| **Take Profit 1 (TP1)** | **`3627.79`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3548.11`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3697.05 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.9 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HL swept at 3756.19 (2-candle hold)
- Liquidity: EQH swept at 3797.68 (4-candle hold)
- M15 MSS: Bearish body close shift below 3771.63
- POI: H1 BULLISH_OB [3687.89-3796.54] (CLEAR_DIRECT_POI)
- POI: H1 BEARISH_IFVG [3786.32-3806.37] (NO_IDM_NEEDED)
- Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- Pure PA: Support-to-Resistance polarity flip @ 3758.47
- Candlestick Trigger: BEARISH_PIN_BAR
- Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=18.35, H4 conf=0.83)
- k-NN Analogs (k=20): 50.0% win rate, +0.75R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on 1HZ75V.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 36.58; awaiting 2-candle hold; POI: H4 BULLISH_FVG [36.40-36.58] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.53; Pure PA: Support-to-Resistance polarity flip @ 37.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2820.39 pt SL risks $14.10 (14.1%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 230959.97 (2-candle hold); M15 MSS: Bullish body close shift above 230370.22; POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 231809.32; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9727.05-9733.93] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9763.92; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [3317.45-3377.70] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3452.67-3496.75] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3395.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 1902.79 (4-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1882.67; Pure PA: Support-to-Resistance polarity flip @ 1935.52; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 89224.69; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [89302.98-89415.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89396.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 121175.21 (3-candle hold); POI: H1 BULLISH_BREAKER [120064.99-120844.58] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [120760.71-121846.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 121016.31; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 80088.58 (2-candle hold); POI: H4 BEARISH_IFVG [80792.29-81366.52] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 81176.92; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42719.43-43342.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43001.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 371.60 (2-candle hold); POI: H4 BULLISH_IFVG [364.37-381.76] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [378.64-379.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 371.60; Pure PA: Support-to-Resistance polarity flip @ 373.19; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 15595.33 (2-candle hold); POI: M15 BULLISH_OB [15586.13-15600.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15657.46-15810.37] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15648.50; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.84 exceeds live advisor $1.50 (1.5%) ceiling

