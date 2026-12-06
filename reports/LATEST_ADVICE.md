# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 01:03:23 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `36` W+L trades (`22W / 14L / 7BE`)
- **Rolling Win Rate**: **61.1%**
- **Profit Factor**: **0.65** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.62**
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
| **Required Margin** | `$0.17` | Leverage 1:1000 |
| **Entry Zone** | **`2869.51 - 2874.85`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2892.38`** | 22.87 points distance |
| **Take Profit 1 (TP1)** | **`2812.34`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2778.03`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2846.64 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [2844.99-2849.63] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 2850.92
- k-NN Analogs (k=20): 55.0% win rate, +0.50R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce a mandatory 3-candle confirmation rule following any liquidity sweep on M15 and expand stop-loss padding by 0.5 ATR on all synthetic index instruments.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD75` | BEARISH | `MARKET_CONFIRMATION` | 0.03 | $1.26 | 3043.39 - 3050.87 | 3075.17 | 2977.03 | 1:2.5 |


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 966146.51 (4-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 968380.38; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1554.40 pt SL risks $7.77 (7.8%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9687.42-9690.96] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 9778.31 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 9725.68; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2222.50-2244.17] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2276.53; Pure PA: Support-to-Resistance polarity flip @ 2304.45
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 89674.09; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [89602.66-89750.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [90261.10-90674.54] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 89711.60; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 115567.10 (2-candle hold); POI: H1 BULLISH_IFVG [114940.06-114976.55] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [116529.27-116696.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 115379.03; Pure PA: Support-to-Resistance polarity flip @ 115248.25; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.74R <= +0.15R)
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 834.80 pt SL (x1.50 Jump gap buffer=1252.20 pt) risks $12.52 (12.5%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 44608.26 (3-candle hold); POI: H4 BULLISH_FVG [42937.13-44476.73] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [44056.81-45047.19] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 449.74; POI: H4 BULLISH_FVG [454.58-467.15] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BULLISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.96, H4 conf=0.86); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16318.67 (4-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [16236.65-16261.62] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 16173.43; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5572.19-5573.01] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5579.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

