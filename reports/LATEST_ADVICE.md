# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 22:33:00 UTC***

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
- JD75: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [2746.65-2788.02] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2950.34-2958.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2837.60; MACRO_INVALIDATED: BULLISH entry zone [2777.29-2788.72] reaches/falls below H4 invalidation 3017.57
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 26.77; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.51-27.01] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.77; Pure PA: Support-to-Resistance polarity flip @ 26.75
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3016.04 pt SL risks $15.08 (15.1%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: BSL swept at 248118.32 (2-candle hold); POI: M15 BULLISH_OB [245951.68-247107.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; Pure PA: Support-to-Resistance polarity flip @ 247691.78; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce strict M15 candle close confirmation and minimum sweep candle count before allowing any limit pullback execution on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [2746.65-2788.02] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2950.34-2958.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2837.60; MACRO_INVALIDATED: BULLISH entry zone [2777.29-2788.72] reaches/falls below H4 invalidation 3017.57
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 26.77; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.51-27.01] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.77; Pure PA: Support-to-Resistance polarity flip @ 26.75
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3016.04 pt SL risks $15.08 (15.1%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 248118.32 (2-candle hold); POI: M15 BULLISH_OB [245951.68-247107.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; Pure PA: Support-to-Resistance polarity flip @ 247691.78; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [9898.38-9927.18] (NO_IDM_NEEDED)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2930.79
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2104.93 (3-candle hold); POI: H1 BULLISH_IFVG [2104.92-2106.01] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2167.50-2213.14] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2107.74; Pure PA: Support-to-Resistance polarity flip @ 2112.93; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 85562.87; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [85331.61-85375.84] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85402.90
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQH swept at 124479.26 (2-candle hold); POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123740.75; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56902.58; Pure PA: Support-to-Resistance polarity flip @ 56891.57
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 42735.41 (2-candle hold); POI: H4 BULLISH_IFVG [42488.98-42616.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [43095.98-43400.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42850.16; Pure PA: Support-to-Resistance polarity flip @ 43046.61; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 388.29 (2-candle hold); POI: M15 BULLISH_OB [386.49-388.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [402.06-408.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 390.06; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16298.18 (4-candle hold); M15 MSS: Bearish body close shift below 16271.23; POI: H1 BULLISH_OB [16201.21-16236.90] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16312.98-16331.62] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16241.63; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5706.21 (2-candle hold); POI: H4 BULLISH_FVG [5677.56-5686.31] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [5708.36-5712.64] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5706.21; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

