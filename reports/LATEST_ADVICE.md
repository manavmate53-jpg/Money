# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 00:22:44 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `17` W+L trades (`7W / 10L / 7BE`)
- **Rolling Win Rate**: **41.2%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **6.5%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.47**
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
| **Dollar Risk ($)** | **`$1.30`** | **1.3%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`3130.64 - 3136.72`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3156.68`** | 26.04 points distance |
| **Take Profit 1 (TP1)** | **`3065.54`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3026.48`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3104.60 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_IFVG [3116.48-3124.23] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_FVG [3132.77-3136.43] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3136.43
- k-NN Analogs (k=20): 55.0% win rate, +0.93R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD10.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD100` | BEARISH | `LIMIT_PULLBACK` | 1.92 | $1.50 | 33.23 - 33.36 | 33.75 | 31.93 | 1:2.5 |


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3775.07-3802.25] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [3802.25-3883.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 945991.25; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 949502.64; Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; POI: H1 BEARISH_OB [950210.95-953658.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 945964.61; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1143.29 pt SL risks $5.72 (5.7%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9737.07 (2-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9722.62; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 35.62 pt SL risks $7.12 (7.1%), exceeding $2.00 hard cap.
- **JD10**: RISK_CAP_EXCEEDED: Risk $1.88 exceeds live advisor $1.50 (1.5%) ceiling
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 119643.95 (2-candle hold); POI: H4 BEARISH_FVG [119760.26-119923.31] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 119923.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [78798.85-79453.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 79996.38
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 42179.75 (2-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [42470.28-42491.62] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42517.65; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 347.69; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [347.44-349.59] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [352.04-352.31] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 351.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; Pure PA: Support-to-Resistance polarity flip @ 15812.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5627.82-5644.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [5669.34-5688.19] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5667.62

