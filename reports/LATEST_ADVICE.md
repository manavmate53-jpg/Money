# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 08:03:40 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `20` W+L trades (`9W / 11L / 7BE`)
- **Rolling Win Rate**: **45.0%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.72**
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
| **Dollar Risk ($)** | **`$1.25`** | **1.25%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`3036.74 - 3042.58`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3061.78`** | 25.04 points distance |
| **Take Profit 1 (TP1)** | **`2974.14`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2936.58`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3011.70 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_BREAKER [3007.79-3022.55] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_FVG [3016.87-3056.68] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3056.68
- k-NN Analogs (k=20): 60.0% win rate, +1.10R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 3874.89 (2-candle hold); POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3850.36; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [33.22-33.46] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [33.52-34.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 33.39; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 962256.10 (4-candle hold); POI: H4 BULLISH_FVG [953658.21-954729.26] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [959652.15-962934.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 953658.21; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 234640.33; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 234109.38; POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [234775.63-234990.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 233137.82; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [9697.74-9698.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9711.02
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1942.04 (4-candle hold); POI: H1 BULLISH_IFVG [1943.20-1955.71] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [1967.29-1971.75] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1951.47; Pure PA: Support-to-Resistance polarity flip @ 1971.75; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 89051.50; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89075.92-89376.70] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89020.68; Pure PA: Support-to-Resistance polarity flip @ 89202.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [119923.31-120856.15] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [122658.22-123823.79] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 120856.15; Pure PA: Support-to-Resistance polarity flip @ 121118.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 565.92 pt SL (x1.50 Jump gap buffer=848.88 pt) risks $8.49 (8.5%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: POI: M15 BEARISH_OB [42543.64-42753.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42517.65; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 358.59 (4-candle hold); POI: H1 BULLISH_FVG [351.95-353.53] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [359.43-365.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 353.87; Pure PA: Support-to-Resistance polarity flip @ 356.86; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 15814.87 (3-candle hold); Liquidity: PDH swept at 15827.60 (3-candle hold); POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15806.06; Pure PA: Support-to-Resistance polarity flip @ 15812.62; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5610.35 (5-candle hold); POI: H1 BULLISH_IFVG [5630.85-5644.16] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5644.88-5653.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Pure PA: Support-to-Resistance polarity flip @ 5653.78; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

