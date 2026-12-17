# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-17 11:33:06 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 26/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: PDL swept at 2890.27 (3-candle hold); M15 MSS: Bearish body close shift below 2927.26; POI: H4 BULLISH_IFVG [2862.50-2890.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2899.56; Pure PA: Support-to-Resistance polarity flip @ 2889.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 25.27; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.97-25.40] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [25.92-26.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.27; Pure PA: Support-to-Resistance polarity flip @ 25.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 5127.22 pt SL risks $25.64 (25.6%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [247644.35-250038.21] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [253128.08-256711.60] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Mandate a verified sweep of internal inducement lows and a minimum of 3 confirmation candles closing in the direction of the HTF bias before triggering entries on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2890.27 (3-candle hold); M15 MSS: Bearish body close shift below 2927.26; POI: H4 BULLISH_IFVG [2862.50-2890.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2899.56; Pure PA: Support-to-Resistance polarity flip @ 2889.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 25.27; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.97-25.40] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [25.92-26.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.27; Pure PA: Support-to-Resistance polarity flip @ 25.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 5127.22 pt SL risks $25.64 (25.6%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [247644.35-250038.21] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [253128.08-256711.60] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9873.13 (3-candle hold); M15 MSS: Bearish body close shift below 9870.33; POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9870.82-9871.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9865.58; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 2982.37 (3-candle hold); Inducement Warning: Unswept IDM at 2533.87 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [2980.28-2989.07] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2968.97; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2513.10 (5-candle hold); POI: H4 BULLISH_OB [2315.33-2369.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2464.90-2600.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2397.88; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 86276.84; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [86182.29-86229.46] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [86515.95-86835.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 86276.84; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 121272.19 (2-candle hold); POI: H4 BULLISH_IFVG [120513.62-121101.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [121695.84-123424.13] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 59774.78 (5-candle hold); POI: H4 BEARISH_FVG [60938.47-61566.60] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [43048.93-43216.43] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [43989.67-44422.07] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43316.85; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [431.31-435.60] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [448.15-448.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 430.27; Pure PA: Support-to-Resistance polarity flip @ 435.60
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 16220.83 (2-candle hold); POI: H4 BULLISH_IFVG [16091.06-16111.00] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [16223.38-16230.57] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16177.32; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5635.19 (3-candle hold); POI: H4 BULLISH_IFVG [5581.01-5612.78] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [5629.57-5634.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5613.91; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

