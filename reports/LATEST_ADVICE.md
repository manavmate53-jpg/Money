# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 17:47:23 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `38` W+L trades (`22W / 16L / 7BE`)
- **Rolling Win Rate**: **57.9%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.88**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 3170.19; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3138.17-3156.98] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3133.19; Pure PA: Support-to-Resistance polarity flip @ 3226.23; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 26.14 (2-candle hold); M15 MSS: Bullish body close shift above 26.41; POI: H1 BULLISH_IFVG [26.41-26.42] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [26.72-26.80] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 27.18; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [964019.23-966158.07] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [974357.67-976563.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 971621.87; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: MACRO_INVALIDATED: Liquidity: P4HL swept at 235803.86 (2-candle hold); POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [238476.16-239510.10] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH SL 234367.28 sits beyond H4 invalidation 235119.66

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require an explicit M15 candle close below the inducement level prior to filling limit pullback orders on synthetic jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 3170.19; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3138.17-3156.98] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3133.19; Pure PA: Support-to-Resistance polarity flip @ 3226.23; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 26.14 (2-candle hold); M15 MSS: Bullish body close shift above 26.41; POI: H1 BULLISH_IFVG [26.41-26.42] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [26.72-26.80] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 27.18; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [964019.23-966158.07] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [974357.67-976563.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 971621.87; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 235803.86 (2-candle hold); POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [238476.16-239510.10] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH SL 234367.28 sits beyond H4 invalidation 235119.66
- **1HZ10V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [9691.94-9716.89] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 9778.31 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 9725.68
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2816.67 (4-candle hold); POI: M15 BULLISH_IFVG [2820.83-2822.67] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2916.87-2984.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2866.02; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2204.92 (3-candle hold); POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2198.81; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 88675.45 (2-candle hold); POI: H4 BEARISH_FVG [88826.28-88924.45] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [115567.10-116022.56] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [117741.72-118597.74] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 115750.83; Pure PA: Support-to-Resistance polarity flip @ 116436.74
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [69203.50-69214.88] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 69300.87; Pure PA: Support-to-Resistance polarity flip @ 70113.12; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42937.13-43893.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43572.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 512.73 (2-candle hold); POI: H4 BULLISH_FVG [498.96-505.70] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 489.79; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16411.21 (5-candle hold); M15 MSS: Bearish body close shift below 16366.51; POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16278.04-16340.61] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5528.74 (4-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5545.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

