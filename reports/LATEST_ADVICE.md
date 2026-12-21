# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 22:12:52 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 31/30)`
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
- JD75: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [2746.65-2788.02] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2950.34-2958.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2837.60; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [2774.59-2786.64] reaches/falls below H4 invalidation 3017.57
- JD100: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 26.77; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.51-27.01] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.77; Pure PA: Support-to-Resistance polarity flip @ 26.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: MACRO_INVALIDATED: Liquidity Watch: EQL wicked at 1016902.24; awaiting 2-candle hold; Liquidity: P4HH swept at 1020129.53 (3-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1021796.99; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BEARISH SL 1022972.28 sits beyond H4 invalidation 1022432.23
- 1HZ50V: MACRO_INVALIDATED: Liquidity: P4HH swept at 250167.47 (3-candle hold); Inducement Warning: Unswept IDM at 247845.4 resting in front of Bullish POI; POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; MACRO_INVALIDATED: BEARISH entry zone [249052.73-249388.23] reaches/exceeds H4 invalidation 245102.04

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce strict M15 candle close confirmation and minimum sweep candle count before allowing any limit pullback execution on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [2746.65-2788.02] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2950.34-2958.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2837.60; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [2774.59-2786.64] reaches/falls below H4 invalidation 3017.57
- **JD100**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 26.77; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.51-27.01] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.77; Pure PA: Support-to-Resistance polarity flip @ 26.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Liquidity Watch: EQL wicked at 1016902.24; awaiting 2-candle hold; Liquidity: P4HH swept at 1020129.53 (3-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1021796.99; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BEARISH SL 1022972.28 sits beyond H4 invalidation 1022432.23
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 250167.47 (3-candle hold); Inducement Warning: Unswept IDM at 247845.4 resting in front of Bullish POI; POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; MACRO_INVALIDATED: BEARISH entry zone [249052.73-249388.23] reaches/exceeds H4 invalidation 245102.04
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [9898.38-9927.18] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2920.13; awaiting 3-candle hold; POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2930.79; Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2108.80; awaiting 2-candle hold; POI: H1 BULLISH_OB [2020.92-2071.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [2098.83-2159.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2107.74; Pure PA: Support-to-Resistance polarity flip @ 2112.93
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDH swept at 85634.45 (3-candle hold); POI: H4 BULLISH_IFVG [85331.61-85375.84] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85402.90; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123740.75; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56902.58
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [42488.98-42616.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [42742.50-42771.56] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43046.61; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 387.03 (4-candle hold); POI: M15 BULLISH_OB [386.49-388.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [402.06-408.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 390.06; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16298.18 (2-candle hold); POI: H1 BULLISH_IFVG [16258.44-16294.12] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [16312.98-16331.62] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16241.63; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.58 exceeds live advisor $1.50 (1.5%) ceiling

