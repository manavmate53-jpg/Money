# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-26 04:48:05 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 35/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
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
- JD75: H1_M15_UNALIGNED: Liquidity: BSL swept at 2849.99 (4-candle hold); POI: H1 BULLISH_BREAKER [2775.36-2849.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Pure PA: Support-to-Resistance polarity flip @ 2827.11; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 39.94; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [35.93-37.36] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BULLISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.01, H4 conf=0.84); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 1019284.47; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [1011768.48-1015961.18] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Pure PA: Support-to-Resistance polarity flip @ 1022556.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 258024.23

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2849.99 (4-candle hold); POI: H1 BULLISH_BREAKER [2775.36-2849.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Pure PA: Support-to-Resistance polarity flip @ 2827.11; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 39.94; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [35.93-37.36] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BULLISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.01, H4 conf=0.84); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 1019284.47; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [1011768.48-1015961.18] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Pure PA: Support-to-Resistance polarity flip @ 1022556.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 258024.23
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9865.83-9885.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2784.05 (3-candle hold); POI: H1 BULLISH_IFVG [2731.88-2748.05] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2746.54; Pure PA: Support-to-Resistance polarity flip @ 2777.91; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2609.64 (2-candle hold); Inducement Warning: Unswept IDM at 2391.7 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 2591.49; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 84943.64 (4-candle hold); POI: M15 BULLISH_IFVG [84936.43-84936.54] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [85053.72-85069.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 84943.64; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [120635.63-122369.21] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [122705.46-123187.83] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [122576.51-122711.35] reaches/exceeds H4 invalidation 120475.81
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 61226.29 (5-candle hold); M15 MSS: Bearish body close shift below 60129.11; POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [59952.83-60038.84] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 60038.84; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42098.98 (2-candle hold); M15 MSS: Bearish body close shift below 42377.86; POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42225.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [345.00-345.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [356.42-360.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 348.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [15948.11-16032.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16107.85-16142.78] (NO_IDM_NEEDED)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [5438.51-5457.55] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [5496.63-5519.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5467.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

