# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-09 16:18:11 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 18/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `53` W+L trades (`31W / 22L / 7BE`)
- **Rolling Win Rate**: **58.5%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.57**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3185.06; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3138.17-3156.98] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3219.10-3253.71] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3239.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.31; Pure PA: Support-to-Resistance polarity flip @ 24.83; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1001312.48 (2-candle hold); M15 MSS: Bearish body close shift below 1001862.69; POI: M15 BEARISH_IFVG [1002883.62-1003528.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Pure PA: Support-to-Resistance polarity flip @ 1001242.73; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQH swept at 242764.48 (4-candle hold); Inducement Warning: Unswept IDM at 234958.5 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [241810.13-241983.42] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 242438.15; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict pre-inducement validation by mandating a minimum of 3 confirmation candles and a structural sweep confirmation before allowing limit entries on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3185.06; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3138.17-3156.98] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3219.10-3253.71] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3239.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.31; Pure PA: Support-to-Resistance polarity flip @ 24.83; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1001312.48 (2-candle hold); M15 MSS: Bearish body close shift below 1001862.69; POI: M15 BEARISH_IFVG [1002883.62-1003528.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Pure PA: Support-to-Resistance polarity flip @ 1001242.73; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 242764.48 (4-candle hold); Inducement Warning: Unswept IDM at 234958.5 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [241810.13-241983.42] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 242438.15; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9717.29-9751.23] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9799.48-9804.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9780.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2776.67-2779.92] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2785.36-2801.03] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2787.33; Pure PA: Support-to-Resistance polarity flip @ 2801.03; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2328.00 (2-candle hold); Liquidity: BSL swept at 2372.11 (4-candle hold); POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2340.89-2354.26] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2340.89; Pure PA: Support-to-Resistance polarity flip @ 2327.98; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 88547.14; awaiting 3-candle hold; POI: H4 BULLISH_FVG [88411.10-88477.46] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [88584.27-88675.16] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 88411.10; Pure PA: Support-to-Resistance polarity flip @ 88697.27; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [121695.84-123424.13] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [123425.90-124257.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 122826.73; Pure PA: Support-to-Resistance polarity flip @ 123425.90; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 67280.41; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [66621.98-67380.12] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 67280.41
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [42180.36-42196.19] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [42459.83-42813.70] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42193.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [502.18-514.55] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [513.59-513.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 511.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 16195.27; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16197.15-16204.55] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16217.84; Pure PA: Support-to-Resistance polarity flip @ 16252.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 5549.30 (3-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5581.73-5615.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5544.98; Pure PA: Support-to-Resistance polarity flip @ 5555.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

