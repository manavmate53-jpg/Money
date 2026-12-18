# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-18 07:59:31 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 27/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `72` W+L trades (`42W / 30L / 7BE`)
- **Rolling Win Rate**: **58.3%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.23**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.28`** | **1.28%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`3076.33 - 3083.17`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3054.09`** | 25.66 points distance |
| **Take Profit 1 (TP1)** | **`3156.73`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`3195.22`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3112.25 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: P4HH wicked at 3086.85; awaiting 3-candle hold
- Structure: Bullish HH/HL structure progression
- POI: H1 BULLISH_OB [2994.89-3026.70] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 3061.22
- Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=2.12, H4 conf=0.77)
- k-NN Analogs (k=20): 55.0% win rate, +0.34R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2860.26; POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2815.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 25.77 (4-candle hold); Liquidity Watch: PDH wicked at 25.83; awaiting 3-candle hold; POI: H1 BULLISH_BREAKER [25.34-25.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.83; Pure PA: Support-to-Resistance polarity flip @ 25.92; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.19R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 1016902.24 (4-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1016854.00; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [247585.74-247918.82] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 250588.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9858.17 (4-candle hold); Liquidity Watch: PDH wicked at 9874.03; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9883.65-9889.63] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9865.58; Pure PA: Support-to-Resistance polarity flip @ 9889.63; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2321.16 (4-candle hold); POI: H4 BULLISH_BREAKER [2261.89-2350.90] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (NO_IDM_NEEDED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [86097.93-86413.25] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [123689.27-123907.82] (NO_IDM_NEEDED)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 63259.71 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 58603.73; Candlestick Trigger: BEARISH_ENGULFING
- **R_75**: MACRO_INVALIDATED: Liquidity: PDL swept at 42047.33 (3-candle hold); POI: M15 BULLISH_IFVG [42036.88-42164.70] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43048.93-43216.43] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42087.39; MACRO_INVALIDATED: BULLISH entry zone [42001.50-42077.58] reaches/falls below H4 invalidation 43147.74
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 410.47; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [407.80-411.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [426.92-431.67] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 420.85; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 16221.13 (2-candle hold); POI: M15 BULLISH_OB [16183.37-16198.03] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [16205.01-16261.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16178.95; Pure PA: Support-to-Resistance polarity flip @ 16198.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5520.45 (3-candle hold); POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5549.96-5558.56] (NO_IDM_NEEDED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

