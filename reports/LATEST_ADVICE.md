# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 17:18:16 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 30/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `76` W+L trades (`45W / 31L / 7BE`)
- **Rolling Win Rate**: **59.2%**
- **Profit Factor**: **0.60** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.73**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2837.60; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_FVG [2875.89-2987.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2900.82
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 26.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.51-27.01] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 26.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.66R <= +0.15R)
- 1HZ50V: MACRO_INVALIDATED: Liquidity: SSL swept at 247691.78 (4-candle hold); POI: M15 BULLISH_OB [245951.68-247107.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [247202.20-247554.75] reaches/falls below H4 invalidation 248118.32

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce strict M15 candle close confirmation and minimum sweep candle count before allowing any limit pullback execution on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2837.60; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_FVG [2875.89-2987.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2900.82
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 26.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.51-27.01] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 26.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.66R <= +0.15R)
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: SSL swept at 247691.78 (4-candle hold); POI: M15 BULLISH_OB [245951.68-247107.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [247202.20-247554.75] reaches/falls below H4 invalidation 248118.32
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 9927.18 (4-candle hold); POI: H4 BULLISH_FVG [9914.11-9918.29] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [9907.56-9939.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9914.11; Pure PA: Support-to-Resistance polarity flip @ 9931.75; MACRO_INVALIDATED: BEARISH entry zone [9922.29-9924.44] reaches/exceeds H4 invalidation 9888.07
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2934.88 (4-candle hold); POI: M15 BULLISH_IFVG [2970.98-2974.21] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2988.98-2997.44] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2967.86; Pure PA: Support-to-Resistance polarity flip @ 2997.44; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [2020.92-2071.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2038.43-2100.75] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2063.21; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: MACRO_INVALIDATED: Liquidity: SSL swept at 85255.81 (4-candle hold); POI: H1 BULLISH_BREAKER [85128.96-85331.61] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [85375.84-85614.95] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85329.49; Pure PA: Support-to-Resistance polarity flip @ 85375.84; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [85248.06-85290.13] reaches/falls below H4 invalidation 85634.45
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 123447.54 (4-candle hold); Liquidity: EQH swept at 123741.12 (3-candle hold); POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123603.84-124182.49] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123733.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56567.57; Pure PA: Support-to-Resistance polarity flip @ 56693.39; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [42787.04-43226.36] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 44150.3527 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 43846.33
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [396.24-396.73] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [402.06-408.49] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 403.04; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16364.15 (4-candle hold); POI: H4 BULLISH_BREAKER [16104.75-16181.64] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16245.73-16302.01] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16241.63; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.81 exceeds live advisor $1.50 (1.5%) ceiling

