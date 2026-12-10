# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-10 14:33:08 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 19/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `54` W+L trades (`31W / 23L / 7BE`)
- **Rolling Win Rate**: **57.4%**
- **Profit Factor**: **0.52** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.66**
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
| **Recommended Lot Size** | **`0.06 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.37`** | **1.37%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2549.44 - 2554.77`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2572.29`** | 22.85 points distance |
| **Take Profit 1 (TP1)** | **`2492.32`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2458.04`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2526.59 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.4 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_FVG [2535.06-2537.85] (NO_IDM_NEEDED)
- POI: H4 BEARISH_OB [2623.41-2692.43] (CLEAR_DIRECT_POI)
- Candlestick Trigger: BULLISH_PIN_BAR
- k-NN Analogs (k=20): 60.0% win rate, +1.10R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory M15 candle close confirmation and a minimum of 3 sweep candles prior to entering limit pullbacks on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3191.44; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 3273.66; POI: H4 BULLISH_OB [3094.84-3212.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3286.73-3357.81] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 3167.82; Pure PA: Support-to-Resistance polarity flip @ 3239.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: SSL swept at 991066.53 (3-candle hold); POI: H4 BULLISH_FVG [987192.90-988392.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [991533.51-994166.09] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 995878.83; MACRO_INVALIDATED: BULLISH entry zone [987750.70-988434.09] reaches/falls below H4 invalidation 991066.53
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [234765.17-236270.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [238392.34-239340.44] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 238744.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9811.76 (3-candle hold); POI: H4 BULLISH_FVG [9794.88-9799.56] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [9813.24-9816.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9794.88; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2298.10-2349.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2464.90-2600.04] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2340.89; Pure PA: Support-to-Resistance polarity flip @ 2366.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 88603.90 (3-candle hold); Liquidity: PDH swept at 88631.13 (4-candle hold); POI: H1 BULLISH_IFVG [88527.59-88675.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88617.55; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 119490.05 (3-candle hold); POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 119777.75; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 67277.68 (3-candle hold); POI: H1 BULLISH_IFVG [66621.98-67380.12] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 67774.27; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 42746.16 (3-candle hold); POI: M15 BULLISH_IFVG [42152.66-42341.72] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42937.13-43893.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42653.93; Pure PA: Support-to-Resistance polarity flip @ 42519.40; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 501.52; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [490.95-497.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [495.15-507.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 493.13; Pure PA: Support-to-Resistance polarity flip @ 499.56
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 16183.80 (4-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16223.53; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5513.03-5555.74] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5564.32; Pure PA: Support-to-Resistance polarity flip @ 5581.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

