# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-20 23:57:44 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 30/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `75` W+L trades (`45W / 30L / 7BE`)
- **Rolling Win Rate**: **60.0%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.16**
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2950.34-2958.79] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3069.54-3132.84] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3061.12; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [27.07-27.40] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.40; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1037652.32-1037944.99] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1036453.89; Pure PA: Support-to-Resistance polarity flip @ 1037706.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 253040.61; POI: H4 BULLISH_IFVG [247511.95-251268.72] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [249860.70-251475.63] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 252219.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Refine the profit-lock trigger threshold to allow a minimum of 0.5R excursion before engaging break-even ratcheting to prevent premature truncation of winning trades.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2950.34-2958.79] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3069.54-3132.84] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3061.12; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [27.07-27.40] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.40; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1037652.32-1037944.99] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1036453.89; Pure PA: Support-to-Resistance polarity flip @ 1037706.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 253040.61; POI: H4 BULLISH_IFVG [247511.95-251268.72] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [249860.70-251475.63] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 252219.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9907.56-9939.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9950.27-9960.73] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 9908.88; Pure PA: Support-to-Resistance polarity flip @ 9931.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2962.97; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 2958.07; POI: M15 BULLISH_BREAKER [2967.72-2982.05] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2998.09-3005.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2967.86; Pure PA: Support-to-Resistance polarity flip @ 3002.54; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2063.21-2102.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2192.08-2214.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2107.74; Pure PA: Support-to-Resistance polarity flip @ 2126.06
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 85614.95 (5-candle hold); Inducement Warning: Unswept IDM at 85086.16 resting in front of Bullish POI; POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85172.11; Pure PA: Support-to-Resistance polarity flip @ 85255.81; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [121724.31-121982.46] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123159.80-123559.53] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 123258.18; Pure PA: Support-to-Resistance polarity flip @ 123363.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [57592.08-58200.68] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58200.68-59118.04] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 57846.70; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 43666.87; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [42787.04-43226.36] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=71.46, H4 conf=0.70); k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **R_100**: MACRO_INVALIDATED: Liquidity: P4HL swept at 392.68 (3-candle hold); M15 MSS: Bullish body close shift above 396.56; POI: M15 BULLISH_FVG [394.94-398.31] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [401.29-403.04] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 403.04; Candlestick Trigger: BULLISH_ENGULFING; MACRO_INVALIDATED: BULLISH entry zone [396.88-398.06] reaches/falls below H4 invalidation 424.21
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 16220.83; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [16104.75-16181.64] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [16211.21-16250.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16164.45; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5623.46-5641.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5619.86; Pure PA: Support-to-Resistance polarity flip @ 5623.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

