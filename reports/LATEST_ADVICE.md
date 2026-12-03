# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-03 03:07:15 UTC***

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
- JD75: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_FVG [3654.83-3655.89] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3877.27-4059.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3694.83; MACRO_INVALIDATED: BULLISH entry zone [3651.70-3659.02] reaches/falls below H4 invalidation 3761.33
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 30.46 (3-candle hold); M15 MSS: Bearish body close shift below 29.76; POI: M15 BULLISH_FVG [28.60-28.95] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 28.93; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.03, H4 conf=0.84); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 971559.63; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 964490.27; Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 967726.80
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 229038.34 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 226598.65

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine trailing protection activation threshold to allow higher R expansion on strong HTF trend days before locking profit.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_FVG [3654.83-3655.89] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3877.27-4059.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3694.83; MACRO_INVALIDATED: BULLISH entry zone [3651.70-3659.02] reaches/falls below H4 invalidation 3761.33
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 30.46 (3-candle hold); M15 MSS: Bearish body close shift below 29.76; POI: M15 BULLISH_FVG [28.60-28.95] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 28.93; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.03, H4 conf=0.84); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 971559.63; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 964490.27; Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 967726.80
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 229038.34 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 226598.65
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 9721.60 (4-candle hold); Liquidity: P4HH swept at 9734.68 (2-candle hold); POI: H4 BULLISH_IFVG [9712.27-9737.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9732.03-9747.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2969.55-3026.44] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3122.56-3263.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3026.44; Pure PA: Support-to-Resistance polarity flip @ 3062.60; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2184.06; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2123.33-2146.14] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 89255.29; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [89192.77-89331.57] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [89266.50-89534.62] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 89245.29; Pure PA: Support-to-Resistance polarity flip @ 89375.09; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 119015.61 (2-candle hold); POI: H4 BULLISH_IFVG [118399.26-118838.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 118775.22; Pure PA: Support-to-Resistance polarity flip @ 119015.61; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [72466.43-73313.07] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 72340.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [41756.20-43016.63] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 391.04 (4-candle hold); POI: H1 BULLISH_OB [376.70-382.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [387.92-391.01] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 379.43; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16092.23 (2-candle hold); POI: H4 BULLISH_IFVG [15957.02-15989.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16040.39; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5550.53-5565.66] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [5565.66-5575.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5570.58; Pure PA: Support-to-Resistance polarity flip @ 5583.20

