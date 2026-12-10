# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-10 02:43:00 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3094.84; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3090.50-3107.68] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3399.55 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 3162.46; Candlestick Trigger: BULLISH_PIN_BAR
- JD100: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.41; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 29.18 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 24.31; Pure PA: Support-to-Resistance polarity flip @ 24.83; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1000419.56 (4-candle hold); POI: H1 BULLISH_IFVG [995026.85-999428.03] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1001312.48; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQH swept at 242764.48 (2-candle hold); POI: H1 BULLISH_OB [239262.85-240633.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [242910.22-245513.13] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 242438.15; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory M15 candle close confirmation and a minimum of 3 sweep candles prior to entering limit pullbacks on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3094.84; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3090.50-3107.68] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3399.55 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 3162.46; Candlestick Trigger: BULLISH_PIN_BAR
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.41; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 29.18 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 24.31; Pure PA: Support-to-Resistance polarity flip @ 24.83; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1000419.56 (4-candle hold); POI: H1 BULLISH_IFVG [995026.85-999428.03] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1001312.48; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 242764.48 (2-candle hold); POI: H1 BULLISH_OB [239262.85-240633.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [242910.22-245513.13] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 242438.15; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [9787.29-9790.09] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9771.71; Pure PA: Support-to-Resistance polarity flip @ 9790.09; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2645.65; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 2660.36; POI: M15 BULLISH_IFVG [2651.12-2663.00] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2668.72-2748.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2684.63; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2328.00-2442.16] (CLEAR_DIRECT_POI); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.00, H4 conf=0.80); k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 88631.13; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [88584.27-88675.16] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 88617.55; Pure PA: Support-to-Resistance polarity flip @ 88697.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [119564.36-122852.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [121695.84-123424.13] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 121695.84
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 67795.11; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [67794.93-68175.12] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 67804.24
- **R_75**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [41900.39-42235.79] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42937.13-43893.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42653.93; Pure PA: Support-to-Resistance polarity flip @ 42519.40; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [478.26-493.13] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [495.15-507.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 489.20
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [16233.39-16252.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16281.72; Pure PA: Support-to-Resistance polarity flip @ 16334.93; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5522.44 (4-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5581.73-5615.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5539.17; Pure PA: Support-to-Resistance polarity flip @ 5555.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

