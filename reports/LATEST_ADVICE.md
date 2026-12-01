# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 10:21:07 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `20` W+L trades (`9W / 11L / 7BE`)
- **Rolling Win Rate**: **45.0%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.72**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *Emir Gams: Strict Bearish One-Time Framing (LL+LH+LC)*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.22 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`32.12 - 32.23`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`32.57`** | 0.45 points distance |
| **Take Profit 1 (TP1)** | **`30.99`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`30.32`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`31.67 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.3 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- M15 MSS: Bearish body close shift below 32.98
- POI: H4 BEARISH_FVG [33.52-34.58] (CLEAR_DIRECT_POI)
- Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- Pure PA: Support-to-Resistance polarity flip @ 32.42
- k-NN Analogs (k=20): 60.0% win rate, +1.01R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 3737.17 (3-candle hold); M15 MSS: Bearish body close shift below 3789.79; POI: H1 BULLISH_IFVG [3727.58-3738.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3775.07-3788.29] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 3789.79; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3106.04 pt SL risks $15.53 (15.5%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 235209.83
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 9701.53 (4-candle hold); Liquidity Watch: P4HH wicked at 9712.27; awaiting 2-candle hold; POI: M15 BULLISH_IFVG [9709.94-9713.64] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9711.02; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2984.91 (2-candle hold); M15 MSS: Bullish body close shift above 3027.71; POI: M15 BULLISH_IFVG [3022.55-3034.15] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3043.54-3056.68] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3056.68; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 24.98 pt SL risks $5.00 (5.0%), exceeding $2.00 hard cap.
- **JD10**: RISK_CAP_EXCEEDED: Risk $1.88 exceeds live advisor $1.50 (1.5%) ceiling
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [119923.31-120856.15] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 120396.85; Pure PA: Support-to-Resistance polarity flip @ 120603.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [73871.31-75249.73] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 80376.08 resting in front of Bearish POI
- **R_75**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 42158.90; POI: M15 BEARISH_FVG [42194.20-42206.11] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 42139.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 7.86 pt SL risks $3.93 (3.9%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 15765.69; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15736.48; Pure PA: Support-to-Resistance polarity flip @ 15728.39; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 10.48 pt SL risks $2.10 (2.1%), exceeding $2.00 hard cap.

