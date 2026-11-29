# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every hour by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-29 10:05:23 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 8/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `8` trades (`0W / 8L`)
- **Rolling Win Rate**: **0.0%**
- **Profit Factor**: **0.00** (Target: $\ge 1.50$)
- **Max Drawdown**: **2.2%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$97.82**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`CRASH1000`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.22 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.47`** | **1.47%** of $100 equity |
| **Required Margin** | `$1.23` | Leverage 1:1000 |
| **Entry Zone** | **`5577.37 - 5579.87`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`5584.04`** | 6.67 points distance |
| **Take Profit 1 (TP1)** | **`5560.69`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`5550.69`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`5570.70 (+1.0R displacement)`** | Ratchet SL to Break-Even at $+1.0R$ |
| **Estimated Hold Time** | **1.0 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_IFVG [5570.87-5572.72] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [5627.82-5644.09] (CLEAR_DIRECT_POI)
- k-NN Analogs (k=20): 50.0% win rate, +0.75R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on 1HZ75V.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD75` | BEARISH | `LIMIT_PULLBACK` | 0.02 | $1.24 | 3877.55 - 3885.78 | 3918.72 | 3774.63 | 1:2.5 |


### Why Other Indices Were Disqualified on $100 Capital
- **1HZ25V**: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2807.76 pt SL risks $14.04 (14.0%), exceeding $2.00 hard cap.
- **1HZ75V**: DISQUALIFIED_ON_$100: Risk $1.88 exceeds live advisor $1.50 (1.5%) ceiling
- **1HZ100V**: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 26.87 pt SL risks $5.37 (5.4%), exceeding $2.00 hard cap.
- **R_100**: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 8.87 pt SL risks $4.44 (4.4%), exceeding $2.00 hard cap.

