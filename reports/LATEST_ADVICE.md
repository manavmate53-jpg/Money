# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-05 17:37:35 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 14/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `34` W+L trades (`21W / 13L / 7BE`)
- **Rolling Win Rate**: **61.8%**
- **Profit Factor**: **0.66** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.04**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3156.98; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 3241.79; POI: M15 BULLISH_IFVG [3141.71-3148.99] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3190.27-3226.23] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3179.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [27.85-28.08] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.08; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 962456.05 (4-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 964019.23; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [232995.96-233939.83] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=337.61, H4 conf=0.72); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.62R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require a minimum hold duration or a higher initial R:R threshold before activating aggressive breakeven ratcheting to prevent clipping winning trades at 0.25R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3156.98; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 3241.79; POI: M15 BULLISH_IFVG [3141.71-3148.99] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3190.27-3226.23] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3179.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [27.85-28.08] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.08; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 962456.05 (4-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 964019.23; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [232995.96-233939.83] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=337.61, H4 conf=0.72); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.62R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 9701.37 (4-candle hold); POI: H4 BULLISH_IFVG [9687.42-9690.96] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [9709.59-9723.16] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9702.33; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2853.65 (4-candle hold); POI: H4 BEARISH_FVG [2886.01-2897.49] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2133.18-2219.20] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2222.50; Pure PA: Support-to-Resistance polarity flip @ 2244.17
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [89731.64-90039.99] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [90069.49-90070.36] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 90127.16; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [115462.63-115735.38] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 115735.38; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.75R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 69911.09; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [71521.31-71715.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 70534.67; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.62R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42175.87 (2-candle hold); Liquidity: PDH swept at 42460.77 (4-candle hold); POI: H4 BULLISH_FVG [41754.24-42126.69] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 41883.23; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [427.30-440.67] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [449.41-451.74] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 441.82; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.75R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 16127.27; POI: H4 BULLISH_BREAKER [15989.52-16117.12] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [16147.98-16157.81] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16105.89; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5549.05-5549.81] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5556.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

