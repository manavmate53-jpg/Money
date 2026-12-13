# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 11:57:50 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 22/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `63` W+L trades (`38W / 25L / 7BE`)
- **Rolling Win Rate**: **60.3%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.38**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3065.93; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [3021.82-3052.56] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3030.55; Pure PA: Support-to-Resistance polarity flip @ 3088.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 24.87 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 28.14 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 25.28; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 993838.53; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [979865.23-980306.33] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 993819.28; Candlestick Trigger: BEARISH_PIN_BAR
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [247644.35-250038.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 251111.54; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce strict M15 inducement clearance and a mandatory 3-candle confirmation sequence prior to entering any SMC liquidity POI.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3065.93; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [3021.82-3052.56] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3030.55; Pure PA: Support-to-Resistance polarity flip @ 3088.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 24.87 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 28.14 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 25.28; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 993838.53; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [979865.23-980306.33] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 993819.28; Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [247644.35-250038.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 251111.54; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9717.29-9751.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [9776.29-9782.37] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9772.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2740.54 (3-candle hold); POI: H4 BULLISH_IFVG [2692.43-2748.70] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2917.98 resting in front of Bearish POI; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=8.92, H4 conf=0.72); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2271.87 (3-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2299.91; Pure PA: Support-to-Resistance polarity flip @ 2338.28; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [87686.34-87897.32] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 116868.91 (2-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [116823.55-117158.79] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 116868.91; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [63935.54-64580.19] (NO_IDM_NEEDED)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42415.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_BREAKER [488.57-492.94] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 501.02 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 486.37; Pure PA: Support-to-Resistance polarity flip @ 497.08
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 16158.51 (3-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16131.93; Pure PA: Support-to-Resistance polarity flip @ 16133.67; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5594.12 (4-candle hold); POI: H4 BULLISH_IFVG [5564.32-5581.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5591.06-5591.53] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5591.05; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

