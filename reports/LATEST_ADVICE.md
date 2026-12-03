# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-03 02:17:28 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 12/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `26` W+L trades (`15W / 11L / 7BE`)
- **Rolling Win Rate**: **57.7%**
- **Profit Factor**: **0.44** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.08**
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 4104.22 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 3694.83
- JD100: H1_M15_UNALIGNED: Liquidity: BSL swept at 29.57 (2-candle hold); M15 MSS: Bearish body close shift below 29.76; POI: M15 BULLISH_OB [29.22-29.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 29.16; Pure PA: Support-to-Resistance polarity flip @ 29.89; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.03, H4 conf=0.84); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=15.0% < 42% or avg_r=-0.47R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDH swept at 971559.63 (2-candle hold); M15 MSS: Bullish body close shift above 964490.27; POI: H4 BULLISH_OB [958531.84-964622.73] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 967726.80; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 226654.33; POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [227348.83-227802.63] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 229467.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine trailing protection activation threshold to allow higher R expansion on strong HTF trend days before locking profit.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 4104.22 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 3694.83
- **JD100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 29.57 (2-candle hold); M15 MSS: Bearish body close shift below 29.76; POI: M15 BULLISH_OB [29.22-29.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 29.16; Pure PA: Support-to-Resistance polarity flip @ 29.89; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.03, H4 conf=0.84); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=15.0% < 42% or avg_r=-0.47R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 971559.63 (2-candle hold); M15 MSS: Bullish body close shift above 964490.27; POI: H4 BULLISH_OB [958531.84-964622.73] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 967726.80; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 226654.33; POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [227348.83-227802.63] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 229467.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9716.14 (3-candle hold); POI: H4 BULLISH_IFVG [9712.27-9737.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9732.03-9747.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9721.34; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2969.55-3026.44] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3122.56-3263.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3026.44; Pure PA: Support-to-Resistance polarity flip @ 3062.60; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 2172.71; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2123.33-2146.14] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2123.33; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [89051.50-89109.86] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89245.29-89255.29] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89375.09; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 119309.99 (4-candle hold); POI: H4 BULLISH_IFVG [118399.26-118838.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 118775.22; Pure PA: Support-to-Resistance polarity flip @ 119015.61; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [72103.02-72219.54] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 72340.36; Pure PA: Support-to-Resistance polarity flip @ 72160.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [41756.20-43016.63] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41387.47; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 386.41; POI: H4 BULLISH_IFVG [384.32-391.01] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 399.82 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 388.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16092.23 (4-candle hold); POI: H4 BULLISH_IFVG [15957.02-15989.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16040.39; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 13.16 pt SL risks $2.63 (2.6%), exceeding $2.00 hard cap.

