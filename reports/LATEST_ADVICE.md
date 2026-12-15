# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-15 16:52:53 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 24/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `66` W+L trades (`40W / 26L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.48**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2969.88; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2962.94-2969.88] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: EQL swept at 25.64 (4-candle hold); Liquidity Watch: P4HH wicked at 26.26; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 25.82; POI: H4 BULLISH_IFVG [25.23-26.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 25.88; Pure PA: Support-to-Resistance polarity flip @ 26.66; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [1021354.72-1021737.22] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [1024994.89-1026902.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021354.72; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 258311.82 (4-candle hold); M15 MSS: Bullish body close shift above 260633.12; POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [258920.62-261247.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 259762.30; Pure PA: Support-to-Resistance polarity flip @ 260716.76; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=780.65, H4 conf=0.80); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2969.88; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2962.94-2969.88] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: EQL swept at 25.64 (4-candle hold); Liquidity Watch: P4HH wicked at 26.26; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 25.82; POI: H4 BULLISH_IFVG [25.23-26.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 25.88; Pure PA: Support-to-Resistance polarity flip @ 26.66; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [1021354.72-1021737.22] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [1024994.89-1026902.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021354.72; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 258311.82 (4-candle hold); M15 MSS: Bullish body close shift above 260633.12; POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [258920.62-261247.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 259762.30; Pure PA: Support-to-Resistance polarity flip @ 260716.76; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=780.65, H4 conf=0.80); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9815.49 (4-candle hold); POI: H4 BULLISH_OB [9757.17-9798.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9818.40-9834.29] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9800.05; Pure PA: Support-to-Resistance polarity flip @ 9809.12; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2873.20 (4-candle hold); POI: H4 BULLISH_BREAKER [2779.92-2859.10] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2889.97-2906.53] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2891.23; MACRO_INVALIDATED: BULLISH SL 2829.31 sits beyond H4 invalidation 2848.23
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2275.11 (2-candle hold); POI: H4 BULLISH_IFVG [2248.14-2261.89] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2275.11; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 86730.93; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [86708.05-86736.49] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [86781.88-86823.06] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 86986.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 117493.56 (2-candle hold); POI: H4 BULLISH_FVG [117021.16-117293.55] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118744.81-120320.59] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 117695.71; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 63847.61 (4-candle hold); POI: H1 BULLISH_OB [63280.65-63827.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [64258.44-64328.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 64258.44; Pure PA: Support-to-Resistance polarity flip @ 64617.38; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 691.83 pt SL risks $6.92 (6.9%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 448.84 (2-candle hold); POI: H4 BEARISH_IFVG [450.74-451.32] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 452.23; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 16022.07 (3-candle hold); M15 MSS: Bullish body close shift above 16053.07; POI: H4 BULLISH_OB [16011.21-16085.67] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16085.67-16090.48] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16119.81; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5414.30 (2-candle hold); POI: H1 BULLISH_IFVG [5432.63-5432.98] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5437.32-5469.81] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5429.71; Pure PA: Support-to-Resistance polarity flip @ 5449.11; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=2.26, H4 conf=0.70); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)

