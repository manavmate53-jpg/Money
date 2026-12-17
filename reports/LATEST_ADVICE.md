# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-17 23:18:07 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 27/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `70` W+L trades (`41W / 29L / 7BE`)
- **Rolling Win Rate**: **58.6%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.22**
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
- JD75: H1_M15_UNALIGNED: POI: M15 BULLISH_FVG [2817.87-2822.24] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2862.50-2873.45] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2836.03
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [25.34-25.84] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1025506.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 245964.18; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [238778.97-243403.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [251268.72-257167.42] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Mandate a verified sweep of internal inducement lows and a minimum of 3 confirmation candles closing in the direction of the HTF bias before triggering entries on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: M15 BULLISH_FVG [2817.87-2822.24] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2862.50-2873.45] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2836.03
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [25.34-25.84] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1025506.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 245964.18; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [238778.97-243403.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [251268.72-257167.42] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9874.03 (2-candle hold); POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9883.65-9889.63] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 9865.58; Pure PA: Support-to-Resistance polarity flip @ 9869.84; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3000.20 (4-candle hold); Liquidity Watch: PDH wicked at 3019.16; awaiting 3-candle hold; POI: M15 BULLISH_OB [2988.64-3016.59] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3016.78-3018.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3020.09; Pure PA: Support-to-Resistance polarity flip @ 3015.20; Candlestick Trigger: BEARISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=3.16, H4 conf=0.83); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.28R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2413.63 (2-candle hold); M15 MSS: Bearish body close shift below 2405.85; POI: H4 BULLISH_OB [2315.33-2369.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2464.90-2600.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2413.63; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 86203.76 (4-candle hold); POI: M15 BULLISH_IFVG [86213.33-86272.08] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 87683.27 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 86276.84; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [122384.04-122601.53] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [121695.84-123424.13] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 122223.92; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 58952.73 (5-candle hold); POI: H1 BULLISH_FVG [59127.53-59281.35] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [59930.52-59964.03] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 59244.80; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 43147.74 (4-candle hold); Liquidity: BSL swept at 43316.85 (4-candle hold); POI: H1 BULLISH_IFVG [42797.69-42890.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43672.09-43695.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42903.10; Pure PA: Support-to-Resistance polarity flip @ 43535.00; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 431.60 (3-candle hold); POI: H1 BULLISH_OB [419.01-427.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [426.92-431.67] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 421.15; Pure PA: Support-to-Resistance polarity flip @ 432.68; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 16221.13 (2-candle hold); POI: H4 BULLISH_IFVG [16091.06-16111.00] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16178.95; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5536.98 (4-candle hold); POI: H4 BULLISH_IFVG [5486.56-5488.83] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5549.96-5558.56] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 5520.55; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)

