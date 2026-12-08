# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 06:22:38 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `47` W+L trades (`27W / 20L / 7BE`)
- **Rolling Win Rate**: **57.4%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.1%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.12**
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
- JD75: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 3339.90 (5-candle hold); POI: H4 BULLISH_IFVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [3310.02-3359.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3209.94; Pure PA: Support-to-Resistance polarity flip @ 3256.55; MACRO_INVALIDATED: BEARISH entry zone [3274.35-3284.70] reaches/exceeds H4 invalidation 3140.07
- JD100: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [23.59-24.00] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 23.88; Pure PA: Support-to-Resistance polarity flip @ 23.96; Candlestick Trigger: BEARISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 997124.46 (4-candle hold); POI: H4 BULLISH_FVG [991533.51-994166.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [998851.39-1001053.23] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=355.86, H4 conf=0.80); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 247320.24 (2-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [246507.90-246881.84] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict position sizing caps limiting utilized margin per trade to a maximum of 0.5% of total fund equity to mitigate jump index gap risks, and widen trailing activation thresholds to let winning trades develop toward their full planned R:R targets.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 3339.90 (5-candle hold); POI: H4 BULLISH_IFVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [3310.02-3359.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3209.94; Pure PA: Support-to-Resistance polarity flip @ 3256.55; MACRO_INVALIDATED: BEARISH entry zone [3274.35-3284.70] reaches/exceeds H4 invalidation 3140.07
- **JD100**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [23.59-24.00] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 23.88; Pure PA: Support-to-Resistance polarity flip @ 23.96; Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 997124.46 (4-candle hold); POI: H4 BULLISH_FVG [991533.51-994166.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [998851.39-1001053.23] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=355.86, H4 conf=0.80); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 247320.24 (2-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [246507.90-246881.84] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9754.54; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: RISK_CAP_EXCEEDED: Risk $1.52 exceeds live advisor $1.50 (1.5%) ceiling
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2339.66 (4-candle hold); POI: H4 BULLISH_BREAKER [2236.01-2373.90] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [88863.50-88924.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [89007.31-89510.83] (IDM_SWEPT_CONFIRMED)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [120604.88-121091.20] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 120785.90; Candlestick Trigger: BEARISH_PIN_BAR
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_BREAKER [68162.07-68543.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 68264.20; Pure PA: Support-to-Resistance polarity flip @ 68447.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [41754.24-42126.69] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 484.74 (3-candle hold); POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [502.18-514.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 492.75; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.62R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [16300.26-16340.61] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [16414.89-16512.70] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16368.38; Pure PA: Support-to-Resistance polarity flip @ 16409.40; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5491.53 (5-candle hold); M15 MSS: Bullish body close shift above 5529.10; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5532.19; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

