# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-14 16:38:18 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 23/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `66` W+L trades (`40W / 26L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.48**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3254.29; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3212.31-3262.75] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [3274.39-3277.48] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3240.66; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [25.23-26.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.37; Candlestick Trigger: BEARISH_PIN_BAR
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2921.55 pt SL risks $14.61 (14.6%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [257064.60-260228.47] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [258709.84-258904.65] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 260716.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3254.29; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3212.31-3262.75] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [3274.39-3277.48] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3240.66; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [25.23-26.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.37; Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2921.55 pt SL risks $14.61 (14.6%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [257064.60-260228.47] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [258709.84-258904.65] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 260716.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9852.01 (3-candle hold); POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9830.39; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 2837.33 (3-candle hold); POI: M15 BULLISH_IFVG [2785.32-2785.92] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2840.54-2875.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2821.77; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [2179.45-2216.22] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2192.60; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 87168.13; awaiting 3-candle hold; POI: M15 BULLISH_IFVG [87143.76-87219.67] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [87404.40-87439.27] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 87202.41
- **JD25**: MACRO_INVALIDATED: Liquidity Watch: EQL wicked at 118980.98; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [118320.78-118854.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [118921.70-119688.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 118667.28; MACRO_INVALIDATED: BULLISH entry zone [118337.81-118424.18] reaches/falls below H4 invalidation 118621.91
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 65321.40; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 64089.23; POI: H4 BULLISH_IFVG [64718.04-65065.16] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [65872.82-66003.22] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 64573.31; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [42427.35-43547.78] (NO_IDM_NEEDED)
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [460.83-461.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [469.78-476.15] (CLEAR_DIRECT_POI); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.26, H4 conf=0.74); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 16087.68 (3-candle hold); POI: H1 BULLISH_OB [16017.26-16059.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16093.87-16112.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16083.61; Pure PA: Support-to-Resistance polarity flip @ 16099.85; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [5409.72-5453.95] (NO_IDM_NEEDED); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)

