# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 01:37:29 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `19` W+L trades (`8W / 11L / 7BE`)
- **Rolling Win Rate**: **42.1%**
- **Profit Factor**: **0.30** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.59**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.40`** | **1.4%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`3130.41 - 3136.95`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3158.43`** | 28.02 points distance |
| **Take Profit 1 (TP1)** | **`3060.36`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3018.33`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3102.39 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3132.77-3136.43] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 45.0% win rate, +0.56R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on 1HZ75V.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD75` | BEARISH | `LIMIT_PULLBACK` | 0.02 | $1.26 | 3847.28 - 3857.10 | 3889.36 | 3742.08 | 1:2.5 |


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 948809.54 (4-candle hold); Pure PA: Resistance-to-Support polarity flip @ 951914.49; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1152.09 pt SL risks $5.76 (5.8%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9737.07 (4-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 9722.62; Pure PA: Support-to-Resistance polarity flip @ 9723.71; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2032.29; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1997.82
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [88925.55-89229.62] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88925.55; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 120506.28 (4-candle hold); M15 MSS: Bullish body close shift above 120396.85; POI: H1 BULLISH_OB [119643.95-120024.48] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [120634.19-120782.73] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 120603.62; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 76615.78 resting in front of Bullish POI; POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 79430.94
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 42517.65 (4-candle hold); M15 MSS: Bullish body close shift above 42711.73; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42690.30; Pure PA: Support-to-Resistance polarity flip @ 43001.11; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 351.97 (4-candle hold); POI: M15 BULLISH_IFVG [351.83-352.97] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [359.43-365.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 353.87; Pure PA: Support-to-Resistance polarity flip @ 356.86; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 32.16 pt SL risks $6.43 (6.4%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5627.82-5644.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5644.88-5653.78] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 5632.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

