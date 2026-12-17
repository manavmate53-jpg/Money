# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-17 13:22:54 UTC***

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
- JD75: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2862.50-2890.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2862.50; Pure PA: Support-to-Resistance polarity flip @ 2889.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 24.39; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [24.05-24.52] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [25.02-25.18] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 24.84; Pure PA: Support-to-Resistance polarity flip @ 25.15; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: SSL swept at 1016950.49 (2-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1020119.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 251609.52 (2-candle hold); POI: H1 BULLISH_IFVG [253483.89-254297.01] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [257777.62-263272.57] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256847.32; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Mandate a verified sweep of internal inducement lows and a minimum of 3 confirmation candles closing in the direction of the HTF bias before triggering entries on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2862.50-2890.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2862.50; Pure PA: Support-to-Resistance polarity flip @ 2889.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 24.39; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [24.05-24.52] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [25.02-25.18] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 24.84; Pure PA: Support-to-Resistance polarity flip @ 25.15; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 1016950.49 (2-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1020119.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 251609.52 (2-candle hold); POI: H1 BULLISH_IFVG [253483.89-254297.01] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [257777.62-263272.57] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256847.32; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9881.81 (4-candle hold); POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9869.84-9882.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9865.58; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2963.71; awaiting 3-candle hold; Inducement Warning: Unswept IDM at 2533.87 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [2976.03-2976.93] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2968.97; Pure PA: Support-to-Resistance polarity flip @ 2962.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2315.33-2369.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2464.90-2600.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2397.88; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 86446.68 (5-candle hold); POI: H1 BULLISH_IFVG [86182.29-86229.46] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 86276.84; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [87204.93-87242.88] reaches/exceeds H4 invalidation 87219.85
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 121966.28 (4-candle hold); POI: H4 BULLISH_IFVG [120513.62-121101.81] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [121885.02-122086.67] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 59964.03 (2-candle hold); POI: M15 BULLISH_IFVG [59907.54-60045.24] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [60938.47-61566.60] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 43641.70 (4-candle hold); POI: H4 BULLISH_FVG [43048.93-43216.43] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [43989.67-44422.07] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42903.10; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 431.60 (3-candle hold); M15 MSS: Bearish body close shift below 432.32; POI: H4 BULLISH_FVG [426.92-431.67] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [438.27-444.43] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 430.27; Pure PA: Support-to-Resistance polarity flip @ 432.68; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=-0.17R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [16178.95-16224.88] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16178.95; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [5612.78-5635.60] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=2.37, H4 conf=0.72); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)

