# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-11 04:37:34 UTC***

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
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.07 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.45`** | **1.45%** of $100 equity |
| **Required Margin** | `$0.17` | Leverage 1:1000 |
| **Entry Zone** | **`2493.68 - 2498.53`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2514.44`** | 20.76 points distance |
| **Take Profit 1 (TP1)** | **`2441.78`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2410.64`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2472.92 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: P4HL wicked at 2488.38; awaiting 2-candle hold
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [2507.03-2518.83] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 2518.83
- k-NN Analogs (k=20): 65.0% win rate, +0.74R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Mandate that no limit pullback order be executed without a confirmed M15 inducement sweep and at least 3 displacement candles respecting the H4 bias.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 3082.58 (3-candle hold); POI: H1 BULLISH_IFVG [3118.03-3125.24] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3162.46; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.32; awaiting 3-candle hold; Liquidity: PDH swept at 25.80 (4-candle hold); POI: H1 BULLISH_BREAKER [24.80-25.54] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 980948.73 (5-candle hold); POI: M15 BULLISH_IFVG [985905.79-986308.58] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 986913.59; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [237053.89-237483.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [238392.34-239340.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 237053.89; Pure PA: Support-to-Resistance polarity flip @ 238744.91; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9816.19 (2-candle hold); M15 MSS: Bearish body close shift below 9824.10; POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9824.10-9844.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9794.88; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2298.10 (2-candle hold); POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2349.37-2461.38] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2344.00; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 88476.43 (3-candle hold); M15 MSS: Bullish body close shift above 88464.61; POI: H1 BULLISH_OB [88235.17-88464.61] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88617.55; Pure PA: Support-to-Resistance polarity flip @ 88538.08; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120050.75
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [66447.32-66538.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 66390.37; Pure PA: Support-to-Resistance polarity flip @ 67348.74
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 43547.78; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [43141.20-43572.46] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [43741.08-43937.18] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 43023.94; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 489.51 (4-candle hold); POI: M15 BULLISH_BREAKER [492.76-497.00] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [495.15-507.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 498.48; Pure PA: Support-to-Resistance polarity flip @ 498.28; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 16067.23 (5-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16127.27-16197.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16151.10; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 5549.30 (4-candle hold); M15 MSS: Bearish body close shift below 5563.86; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [5520.72-5572.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5531.46; Pure PA: Support-to-Resistance polarity flip @ 5556.01; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)

