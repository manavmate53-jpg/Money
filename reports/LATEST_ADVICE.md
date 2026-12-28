# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-28 13:56:38 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 37/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2792.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2779.33-2794.73] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [42.23-44.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [44.99-45.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 45.25; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2849.88 pt SL risks $14.25 (14.2%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [258070.64-259833.25] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256971.67

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2792.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2779.33-2794.73] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [42.23-44.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [44.99-45.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 45.25; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2849.88 pt SL risks $14.25 (14.2%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [258070.64-259833.25] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256971.67
- **1HZ10V**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [9876.45-9878.40] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9880.38; Pure PA: Support-to-Resistance polarity flip @ 9888.21
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2710.26; awaiting 3-candle hold; POI: H4 BEARISH_BREAKER [2705.14-2795.90] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2742.30; Candlestick Trigger: BULLISH_ENGULFING
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 2537.41 (4-candle hold); M15 MSS: Bearish body close shift below 2492.61; POI: H4 BULLISH_FVG [2455.84-2477.49] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2487.84-2573.94] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2455.84; Pure PA: Support-to-Resistance polarity flip @ 2487.84; MACRO_INVALIDATED: BEARISH entry zone [2498.39-2506.36] reaches/exceeds H4 invalidation 2380.30
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 85116.10; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [84555.87-84869.55] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [85213.04-85328.41] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 85328.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: MACRO_INVALIDATED: Liquidity: PDL swept at 121729.76 (3-candle hold); POI: H4 BULLISH_IFVG [121436.03-122479.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [123503.17-123702.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 122009.06; MACRO_INVALIDATED: BULLISH SL 121424.18 sits beyond H4 invalidation 121622.03
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 61300.13; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [59156.31-60806.02] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [61865.42-62670.20] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 60663.52; Pure PA: Support-to-Resistance polarity flip @ 61183.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42087.87 (5-candle hold); POI: H4 BULLISH_BREAKER [41856.20-43192.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42626.72; Pure PA: Support-to-Resistance polarity flip @ 43185.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [337.53-338.01] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [340.33-341.90] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 340.87; Pure PA: Support-to-Resistance polarity flip @ 341.96; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 16240.54 (2-candle hold); M15 MSS: Bullish body close shift above 16206.07; POI: H1 BULLISH_BREAKER [16072.75-16227.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16214.81-16294.12] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 5493.68; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [5482.12-5490.52] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5521.69-5545.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5489.21; Pure PA: Support-to-Resistance polarity flip @ 5493.68; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

