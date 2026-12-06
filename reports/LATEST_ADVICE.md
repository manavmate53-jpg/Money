# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 19:52:35 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `39` W+L trades (`23W / 16L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.19**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.32 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`25.96 - 26.06`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`26.39`** | 0.43 points distance |
| **Take Profit 1 (TP1)** | **`24.89`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`24.24`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`25.53 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: P4HL wicked at 25.87; awaiting 2-candle hold
- Structure: Bearish LL/LH structure progression
- POI: H1 BEARISH_IFVG [26.72-26.80] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 26.14
- k-NN Analogs (k=20): 60.0% win rate, +0.89R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine the break-even and profit-lock trailing logic to prevent premature truncation of winning trades when price action shows clean macro momentum continuation.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [3138.17-3156.98] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3152.28; Pure PA: Support-to-Resistance polarity flip @ 3226.23; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 980155.61 (2-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 974902.17; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: SSL swept at 235119.66 (3-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [235645.05-236270.50] (NO_IDM_NEEDED); MACRO_INVALIDATED: BULLISH entry zone [233489.89-233917.84] reaches/falls below H4 invalidation 235119.66
- **1HZ10V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [9691.94-9716.89] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 9778.31 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 9702.33; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 3263.54 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2779.92
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2117.55 (3-candle hold); M15 MSS: Bearish body close shift below 2155.55; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2136.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 88615.18 (5-candle hold); POI: H4 BEARISH_FVG [88863.50-88924.45] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [115462.63-115735.38] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 115750.83; Pure PA: Support-to-Resistance polarity flip @ 116213.01
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 68298.58 (4-candle hold); POI: M15 BULLISH_IFVG [68586.45-68936.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 69107.69; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 42833.82; POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42937.13-43893.80] (NO_IDM_NEEDED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [488.74-492.05] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 16361.97; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [16367.04-16382.01] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16361.97; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.75 exceeds live advisor $1.50 (1.5%) ceiling

