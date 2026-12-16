# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-16 01:37:57 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 25/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `68` W+L trades (`41W / 27L / 7BE`)
- **Rolling Win Rate**: **60.3%**
- **Profit Factor**: **0.66** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.80**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.47`** | **1.47%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2969.24 - 2977.06`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2943.81`** | 29.34 points distance |
| **Take Profit 1 (TP1)** | **`3061.17`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`3105.18`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3010.31 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.9 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- M15 MSS: Bullish body close shift above 2940.85
- POI: H1 BULLISH_FVG [2914.84-2935.13] (NO_IDM_NEEDED)
- Pure PA: Resistance-to-Support polarity flip @ 2945.65
- Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=5.10, H4 conf=0.83)
- k-NN Analogs (k=20): 55.0% win rate, +0.45R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory post-IDM sweep confirmation candles and widen M15 pullback ATR spacing on Jump indices to absorb micro-spikes.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD100` | BEARISH | `LIMIT_PULLBACK` | 2.85 | $1.50 | 23.71 - 23.83 | 24.06 | 22.66 | 1:3.0 |


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3055.59 (5-candle hold); POI: H4 BULLISH_FVG [2962.94-2969.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2980.86; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 1027430.96; POI: H1 BULLISH_OB [1017691.20-1021328.36] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1021737.22-1035057.51] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 1021354.72; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 264459.55 (5-candle hold); POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [264261.13-265054.55] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 260633.12; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9824.36 (4-candle hold); POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9818.40-9834.29] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9819.01; Pure PA: Support-to-Resistance polarity flip @ 9834.29; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2321.16 (3-candle hold); POI: H4 BULLISH_IFVG [2248.14-2261.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2301.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [86871.26-86986.19] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [87029.95-87234.29] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 86986.19; Candlestick Trigger: BULLISH_PIN_BAR
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 118980.98; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [117618.30-118744.81] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118744.81-120320.59] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 119291.49; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 63716.90 (3-candle hold); POI: H1 BULLISH_OB [63280.65-63827.59] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [64458.65-64771.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 64258.44; Pure PA: Support-to-Resistance polarity flip @ 64246.06; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 43981.51 (3-candle hold); POI: H4 BULLISH_IFVG [42427.35-43547.78] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [43830.74-43904.76] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43525.46; Pure PA: Support-to-Resistance polarity flip @ 43934.26; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 435.60; awaiting 2-candle hold; POI: H4 BEARISH_FVG [448.15-448.84] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 16013.84; awaiting 2-candle hold; POI: H1 BULLISH_OB [15985.67-16011.19] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16085.67-16090.48] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16013.88; Candlestick Trigger: BULLISH_PIN_BAR
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5486.56-5488.83] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5521.40-5538.27] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5499.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

