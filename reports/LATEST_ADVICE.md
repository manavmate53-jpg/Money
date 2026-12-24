# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-24 01:50:34 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 33/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `79` W+L trades (`46W / 33L / 7BE`)
- **Rolling Win Rate**: **58.2%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$87.02**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.32 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`31.08 - 31.22`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`30.79`** | 0.43 points distance |
| **Take Profit 1 (TP1)** | **`32.51`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`33.16`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`31.65 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.9 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: P4HH wicked at 31.34; awaiting 3-candle hold
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 30.70
- k-NN Analogs (k=20): 60.0% win rate, +0.18R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2795.46 (3-candle hold); M15 MSS: Bullish body close shift above 2778.94; POI: M15 BULLISH_IFVG [2773.96-2797.98] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2834.80; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1019389.07 (2-candle hold); POI: H4 BULLISH_IFVG [1019607.27-1019819.81] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 250964.41 (2-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 249856.78; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9948.88-9970.26] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9974.51-9998.66] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [2804.46-2814.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2809.57; MACRO_INVALIDATED: BEARISH SL 2827.83 sits beyond H4 invalidation 2814.32
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2257.50-2287.94] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2386.06-2452.98] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2342.28; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 85773.72; awaiting 3-candle hold; POI: H4 BULLISH_BREAKER [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [86115.36-86162.85] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 86056.21; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [122705.46-123187.83] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: EQH swept at 57795.54 (2-candle hold); POI: H4 BULLISH_OB [56020.67-56958.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [57673.40-57868.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 57673.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 43309.07; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [43082.91-43171.82] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [43470.30-43854.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43082.91; Pure PA: Support-to-Resistance polarity flip @ 43324.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 334.64 (2-candle hold); POI: M15 BULLISH_OB [330.00-334.32] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [336.43-339.76] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 334.64; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 51.30 pt SL risks $10.26 (10.3%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5465.96 (2-candle hold); POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5472.79-5501.73] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

