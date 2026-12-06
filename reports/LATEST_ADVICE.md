# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 00:03:28 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `35` W+L trades (`22W / 13L / 7BE`)
- **Rolling Win Rate**: **62.9%**
- **Profit Factor**: **0.69** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.34**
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
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.26`** | **1.26%** of $100 equity |
| **Required Margin** | `$0.14` | Leverage 1:1000 |
| **Entry Zone** | **`2838.51 - 2844.38`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2863.67`** | 25.16 points distance |
| **Take Profit 1 (TP1)** | **`2775.61`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2737.87`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2813.35 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- M15 MSS: Bearish body close shift below 2850.92
- POI: H4 BEARISH_FVG [2835.15-2849.63] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 2850.92
- k-NN Analogs (k=20): 55.0% win rate, +0.50R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the trailing stop-loss ratcheting algorithm to delay profit-lock activation until price surpasses 1.0R to prevent premature exits on strong directional momentum.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD75` | BEARISH | `MARKET_CONFIRMATION` | 0.03 | $1.36 | 3080.90 - 3088.94 | 3115.08 | 3009.52 | 1:2.5 |


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: MACRO_INVALIDATED: Liquidity: EQH swept at 29.08 (4-candle hold); POI: H1 BULLISH_FVG [28.11-28.37] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH SL 29.27 sits beyond H4 invalidation 29.08
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 968745.06 (4-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 964019.23; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 241230.23 (5-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [237856.45-238968.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9687.42-9690.96] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 9778.31 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 9723.30; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.62R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2222.50-2244.17] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2276.53; Pure PA: Support-to-Resistance polarity flip @ 2304.45
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 89703.33 (5-candle hold); POI: H4 BULLISH_FVG [89602.66-89750.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [90261.10-90674.54] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 90070.36; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 115349.96 (2-candle hold); POI: H1 BULLISH_FVG [114875.29-115338.38] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [115462.63-115735.38] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 115379.03; Pure PA: Support-to-Resistance polarity flip @ 115248.25; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 70534.67 (2-candle hold); POI: H1 BULLISH_FVG [70421.73-70491.78] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 80376.08 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 70534.67; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [42937.13-44476.73] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [44056.81-45047.19] (IDM_SWEPT_CONFIRMED)
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 469.78; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 449.74; POI: H4 BULLISH_FVG [454.58-469.01] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.57, H4 conf=0.86); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=25.0% < 52% or avg_r=-0.12R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [16261.58-16306.09] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5572.19-5583.76] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5579.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

