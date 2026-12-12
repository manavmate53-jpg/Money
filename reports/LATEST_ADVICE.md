# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 02:12:21 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 21/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `58` W+L trades (`34W / 24L / 7BE`)
- **Rolling Win Rate**: **58.6%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.75**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.03 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.31`** | **1.31%** of $100 equity |
| **Required Margin** | `$0.09` | Leverage 1:1000 |
| **Entry Zone** | **`3047.70 - 3057.41`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3076.83`** | 29.13 points distance |
| **Take Profit 1 (TP1)** | **`2974.87`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2931.18`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3018.57 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.2 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: PDL wicked at 3020.89; awaiting 3-candle hold
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 3020.89
- k-NN Analogs (k=20): 60.0% win rate, +1.10R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Enforce mandatory minimum confirmation candles after internal inducement sweeps and widen trailing stop trigger thresholds to allow full execution of planned R:R targets.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 25.62; awaiting 3-candle hold; POI: H1 BULLISH_BREAKER [25.30-25.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Pure PA: Support-to-Resistance polarity flip @ 25.69
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 986913.59 (3-candle hold); POI: H4 BULLISH_IFVG [980883.30-982709.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 985889.28; Pure PA: Support-to-Resistance polarity flip @ 986913.59; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 238877.18; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [239885.37-240126.20] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 238079.84; Pure PA: Support-to-Resistance polarity flip @ 240126.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9783.27 (3-candle hold); POI: H4 BEARISH_IFVG [9794.88-9797.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9794.88; Pure PA: Support-to-Resistance polarity flip @ 9796.96; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [2490.60-2497.92] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2485.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2276.05; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2288.93; POI: H4 BULLISH_IFVG [2247.58-2304.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 88548.78; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [88396.63-88444.34] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [88504.18-88569.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 88474.64; Pure PA: Support-to-Resistance polarity flip @ 88489.04; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 120162.32 (2-candle hold); POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120443.84; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 66998.37; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [65872.82-66003.22] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 66377.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42493.59 (4-candle hold); Liquidity: P4HH swept at 42791.06 (3-candle hold); POI: H4 BULLISH_IFVG [40953.69-41952.82] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43023.94-43058.14] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 481.96 (2-candle hold); POI: H1 BULLISH_OB [478.29-484.45] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [488.20-497.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 486.24; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 16225.01; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16158.64; Pure PA: Support-to-Resistance polarity flip @ 16249.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 5510.40; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [5501.32-5501.38] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5500.05-5516.30] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5501.32; Pure PA: Support-to-Resistance polarity flip @ 5511.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

