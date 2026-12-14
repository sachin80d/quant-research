# Delta Ripple: Volatility Skew and Credit Richness for Overnight Credit Spreads

*Independent quantitative research · Working paper · December 2026*

# 1. Research Motivation and Hypothesis

Delta Ripple is a dual-alpha framework for selling NIFTY option credit spreads. Volatility skew identifies potential relative mispricing (Alpha 1); normalized credit richness establishes whether the indicated credit is expensive (Alpha 2). Confirmation assesses profitable premium contraction and adverse premium expansion; holding and exit rules govern monetization.

## Conceptual framework

[Conceptual framework — from mispricing to monetization](docs/assets/framework.html)

- **Alpha 1 — Mispricing:** Detect an unusually rich side of the volatility surface relative to its own history.

- **Alpha 2 — Expensiveness:** Establish whether the indicated credit is above its historical normalized median.

- **Hypothesis:** Both anomalies may normalize. Expensive credit offers a potential selling opportunity; buying cheap credit is outside this strategy's scope.

- **Confirmation:** Seek evidence of profitable credit contraction and reduced adverse premium expansion.

- **Monetization:** Allow time for premium capture, subject to defined-risk and expiry constraints.

A statistical anomaly is not proof of mispricing: risk premiums can be justified. A CE spread may profit when NIFTY falls, moves sideways or rises modestly if time decay and repricing outweigh adverse delta exposure. The converse applies to PE spreads. The relevant outcome is net spread premium, after costs.

## 1.1 Alpha 1: Volatility skew as an indication of mispricing

The volatility smile describes how implied volatility varies across strikes. Reconstructing it at constant absolute forward delta (10Δ, 25Δ and 40Δ) and forward ATM avoids confusing an ATM strike change with an actual change in relative volatility pricing.

Define the normalized 25-delta skew as

$$
s_t=100\frac{\sigma_{25\Delta P,t}-\sigma_{25\Delta C,t}}{\sigma_{ATM,t}}
$$

The numerator compares 25-delta put and call IVs; dividing by ATM IV expresses the difference relative to the prevailing volatility level. Unusually high skew indicates relatively rich puts; unusually low skew indicates relatively rich calls. Historical ranks and the existing asymmetric confirmation rules identify qualifying opportunities.

**Observed example — 11 June 2026.** For weekly options expiring on 16 June, the preceding 750 valid observations give a median skew of 6.62% and a 90th percentile of 9.96%. These are descriptive reference levels, not exact strategy entry thresholds.

| Time (IST) | Normalized skew | Interpretation |
|---|---:|---|
| 11:24 | 6.26% | Near normal |
| 13:11 | 13.04% | Abnormally rich put wing |
| 13:23 | 11.18% | Backtested PE entry |
| 14:47 | 6.42% | Skew returns near normal |

The normal smile is already asymmetric. Normalization means returning towards its prevailing structure, not a flat smile. The selected 23,250/22,850 PE spread earned approximately ₹4,888 net in the historical replay. This retrospective example illustrates the hypothesis, not independent proof that skew caused the profit.

### Figure 1. Evolution of the observed IV smile

The animation shows observed five-minute snapshots and highlighted event times. The horizontal axis is forward log-moneyness, 100 ln(K/F); the vertical axis is annualized IV (%). The curves interpolate historical quotes at constant delta, without artificial intermediate snapshots.

[Historical NIFTY IV smile transition — 11 June 2026](docs/assets/iv-smile.html)

## 1.2 Alpha 2: Normalized credit richness as expensiveness

Skew describes relative pricing across the smile. It does not establish that the indicated credit is expensive enough to sell. Alpha 2 compares reference spread premium with the market-implied scale of movement.

For either option side j (CE or PE), define normalized credit richness as

$$
R_{j,t}=\frac{P_{ATM,j,t}-P_{25\Delta,j,t}}{F_t\,\sigma_{ATM,t}\sqrt{T_t}}
$$

The numerator is ATM premium minus interpolated 25-delta OTM premium, for the same side and expiry. The denominator is expiry-matched forward F multiplied by annualized ATM IV (decimal) and √T, where T is time to expiry in years. The dimensionless result permits comparison across index levels, volatility regimes and maturities. The reference spread is a pricing benchmark, not necessarily the traded hedge.

M is the median richness from eligible minutes in the preceding 20 sessions (minimum 1,000 observations). The tested CE benchmark uses CE history; the PE benchmark pools CE and PE history.

$$
\alpha_{2,j,t}=\frac{R_{j,t}}{M_{j,t}},\qquad \alpha_{2,j,t}\geq 1
$$

A ratio at or above one means above-normal credit richness, not necessarily an extreme anomaly or proven fair-value mispricing. Combining the alphas avoids relying solely on smile shape or premium size.

**Empirical support.** Over 2022–2026, adding the richness condition increased simulated net P&L per trade from ₹690 to ₹1,639. RV-based denominator alternatives and further RV normalization were less profitable in the tested strategy. This supports IV-normalized richness as a complementary alpha, subject to historical selection.

## 1.3 Monetization: how long should the spread be held?

The holding horizon must allow the two alphas to normalize and the actual spread to decay, without unnecessarily extending directional, gap and expiry risk. These processes need not occur at the same speed.

### Measurement of time to normalization

An episode begins when normalized skew crosses its prior 750-observation Q90 or Q10 from the opposite side of the median. The median is fixed at episode onset; the first return to it defines normalization time. Credit richness normalization similarly means a return to its entry-fixed median. Joint normalization requires both conditions simultaneously.

The studies cover 2022–2026 and follow the same expiry for up to 1,125 trading minutes (three standard sessions). Incomplete observations and contract rolls are censored, not treated as successes. Restricted means cap durations at this horizon.

Rolling 30- and 60-session estimates exclude the latest three sessions to allow outcomes to mature. Small episode counts make individual estimates noisy.

### Figure 2. Rolling mean time to skew normalization, 2022–2026

One and two standard trading sessions correspond to 375 and 750 trading minutes. Hollow markers identify estimates based on fewer than eight episodes.

[Figure 2 — Rolling 30- and 60-session mean normalization time](docs/assets/normalization.html)

### How quickly does skew normalize?

| Skew normalization cohort | By 375 min | By 750 min |
|---|---:|---:|
| General anomalies (423) | 77% | 86% |
| Earlier research trade entries (49) | 45% | 74% |

Skew tends to persist longer in selected trade entries than in general anomalies. This motivates allowing overnight holding, but the cohorts differ in selection and cannot establish causation.

### Credit richness normalizes sooner than skew

Across 328 frozen entries, 324 exhibited a reference-credit median crossing. In a common cohort of 46 entries with three sessions of scheduled runway, restricted mean durations illustrate the different timescales:

| Event | Restricted mean duration |
|---|---:|
| Credit first crossing | 19 min |
| Credit normalized for 15 consecutive minutes | 200–221 min |
| Skew first crossing | 465–486 min |
| Joint normalization | 550–571 min |

The rolling ATM-to-25-delta benchmark can normalize without the traded spread becoming profitable; around half of observed credit crossings involved a different ATM strike. Joint alpha normalization is not itself a validated exit rule.

*Research record (private experiment outputs, not distributed): credit_normalization_duration_experiment/events.parquet and summary.csv; frozen strategy entries through 3 December 2026.*

### Actual premium capture is the economic objective

For fixed legs, C₀ is entry credit and Cₜ is the subsequent short-minus-hedge premium. With 65 units and assumed round-trip cost f = ₹110.97, the fraction of maximum net credit profit captured is:

$$
G_t=\frac{65(C_0-C_t)-f}{65C_0-f}
$$

Gₜ > 0 means profitable contraction after costs. First passage to capture targets measures monetization independently of strategy exits, using minute-open spread marks that do not guarantee executable quotes.

| Time available | Probability of reaching 50% net capture (46 complete paths) |
|---|---:|
| 375 min | 37% |
| 750 min | 59% |
| 1,125 min | 61% |

The restricted mean time to 50% capture is approximately 665 minutes, longer than joint normalization. Signal normalization and economic monetization operate on different timescales.

In the full 328-trade cohort, approximately 80% eventually reached 50% capture on observed paths, but only 55% reached it while held or at exit. Post-exit opportunities do not establish that holding longer would have been profitable: risk exits and portfolio occupancy matter.

Price movement, theta and IV changes jointly determine the fixed spread's mark. Neither a reference-credit crossing nor joint alpha normalization guarantees economic profit.

*Research record (private experiment outputs, not distributed): fixed_credit_capture_experiment/study.py, summarize.py, marks.parquet, events.csv and summary.csv; frozen primary entries through 3 December 2026.*

### Why a maximum horizon of approximately two trading sessions?

Most incremental benefit in the common 46-entry cohort arrives by 750 trading minutes; the additional session provides little further increase in 50% capture probability. This supports testing a two-session horizon.

**Portfolio evidence.** Extending the timed exit to the second subsequent session, retaining the same entry and normalization-exit rules, increased historical simulated net profit from ₹4.73 lakh to ₹5.32 lakh and modestly reduced closed-trade drawdown. The improvement was not uniform (2023 deteriorated).

The selected maximum exit is 14:57 IST on the second subsequent trading session, or the expiry cutoff if earlier. Risk exits and profit targets retain precedence. A separate exit is available when skew reaches its entry-fixed 30-session mean for five consecutive minutes and at least 50% of maximum net credit profit is captured. The statistical median used in the study differs from this exit mean.

Durations are trading minutes, not elapsed calendar time. Results depend on selected cohorts, same-expiry marks and historical reference definitions; they are not held-out validation.

*Research record (private experiment outputs, not distributed): skew_duration_experiment/summary.csv and trade_entry_episodes.csv; rolling30_holding_experiment/daily_duration.csv and annual.csv. Historical cohort statistics through 11 December 2026; strategy replay entry dates through 3 December 2026.*

# 2. Premium decay and risk confirmation

Confirmation concerns the path of the traded spread, not a mandatory forecast of NIFTY direction. Decay confirmation seeks greater probability, magnitude or speed of profitable contraction. Risk confirmation seeks lower probability or magnitude of adverse expansion. Either can be useful independently.

## 2.1 Option volume confirmation: activity, decay and risk

### Economic rationale

Relative put/call volume reveals unusual activity, which may arise from hedging, speculation or position adjustment. Unsigned volume does not establish buying versus selling pressure or the direction of the underlying.

At each decision, V is the sum of the preceding 15 completed one-minute volumes at the current forward-ATM strike and same expiry.

$$
L_t=\ln\left(\frac{V_{PE,t}^{(15)}}{V_{CE,t}^{(15)}}\right)
$$

Both volumes must be positive and complete. The logarithm makes reciprocal ratios symmetric around zero. Holding the strike fixed within the window avoids mixing contracts.

High PCR means the ratio reaches the prior 20-session Q90. The PE branch accepts recent high PCR within 15 minutes of the decision with current skew rank ≥0.8. The CE branch uses asymmetric rank switching and arming, including a PCR bypass under some conditions.

### Secondary evidence: underlying direction

Standalone correlations with future NIFTY returns are close to zero. Across 851 first skew-anomaly dates, high PCR did not improve aggregate next-session directional accuracy (56% without versus 53% with). Moving-block intervals include zero.

### Figure 3. Underlying-direction accuracy with and without high PCR

[Figure 3 — Directional accuracy with and without recent high PCR](docs/assets/pcr-direction.html)

### Economic interpretation

PCR is better understood as a possible activity and entry-timing confirmation. On PE entry-screen candidates, it reduces the restricted mean time to 50% net capture from 298 to 257 minutes, without convincingly improving terminal profit probability or severe adverse-expansion risk. The CE comparison includes the existing bypass branch.

The speed improvement is nominally significant, but exploratory. The inherited PCR screen is retained; its usefulness cannot be inferred from underlying-direction accuracy alone.

*Research record (private experiment outputs, not distributed): volume_direction_experiment/study.py, correlations.csv, events.csv, bootstrap.csv and first_q80_pe.csv. Event dates 3 January 2022 through 3 December 2026.*

### Entry-screen selectivity

Removing the PE PCR requirement increases qualifying opportunity dates from 97 to 266. These are not executed trades; delayed entry, portfolio occupancy and asymmetric CE logic require stateful ablation.

## 2.2 How decay and risk are measured

Decay is evaluated using Gₕ from Section 1.3: terminal net profit, median capture and first passage to a capture target. Risk is evaluated independently using the worst adverse premium expansion of the same fixed contracts.

For entry credit C₀ and future mark Cᵤ, define

$$
MAE_h=\frac{\max_{0\leq u\leq h}C_u-C_0}{C_0}
$$

MAE measures the worst premium expansion relative to entry, even if the spread eventually profits. We examine threshold probabilities; 44.58% corresponds to the frozen credit-based stop coefficient, but a threshold touch is not identical to realized stop execution.

The study uses 1,881 distinct feasible opportunities across 2022–2026. Each gate is compared on first otherwise-qualifying daily opportunities, accepted versus rejected, with a ₹20,000 defined-risk budget and 65 units. Fixed strikes are followed independently of exits; incomplete paths are excluded at the relevant horizon. Cohorts differ across rules and are not matched populations.

Statistical intervals use 5,000 calendar moving-block bootstrap replications. Results are exploratory, unadjusted for multiple testing, and not based on an untouched holdout. Unreached capture targets contribute the full horizon to the restricted mean.

## 2.3 Adverse semivariance contraction

Adverse underlying movement is upward for CE and downward for PE. Adverse semivariance measures the intensity of those moves, rather than merely their direction. For completed one-minute log returns rᵢ, define the side-specific 15-minute sums:

$$
A_{CE,t}=\sum_{i=t-14}^{t}\max(r_i,0)^2,\qquad A_{PE,t}=\sum_{i=t-14}^{t}\min(r_i,0)^2
$$

$$
\widetilde A_{j,t}=\frac{A_{j,t}}{\overline A_{j,\mathrm{clock}(t),20}},\qquad \frac{\widetilde A_{j,t}}{\widetilde A_{j,t-15}}<1
$$

The denominator is mean adverse semivariance at the same clock window over the preceding 20 fully observed sessions. The gate passes when normalized adverse variation contracts relative to the preceding window. It applies only in the existing strict CE regime and eligible episodes.

**Empirical support.** Within the intended strict CE regime (148 candidate dates), profitable contraction at 375 minutes increases from 49% to 66%, although NIFTY directional accuracy barely changes. The probability of reaching 44.58% adverse expansion falls from 52% to 34% (95% interval for the difference: −34 to −3 percentage points). Both findings support the rule's intended role. General CE evidence is weaker and PE results are unfavourable; retain only the conditional strict CE application.

## 2.4 Expected overnight gap

An overnight gap can expand a spread's premium before a risk exit is possible. The model forecasts the close-to-next-open log return (15:29 to 09:16), normalized by expected holding-horizon volatility:

$$
y_{gap}=\frac{\ln(S_{next,09:16}/S_{15:29})}{\sqrt{V_{hold}}}
$$

A prior-only, monthly Bayesian Ridge model uses price, options, futures and calendar features, with equal aggregate weight per date. The frozen entry veto applies to PE when the first eligible candidate's forecast is negative; a negative forecast is favourable to CE in the diagnostic only.

Standalone gap-sign accuracy is about 56%, no better than an always-up benchmark. The PE veto has only four adverse-forecast observations; its exact-control portfolio ablation yields a small, statistically inconclusive benefit. Retain it as inherited, not as a validated predictor.

**CE diagnostic.** A favourable forecast raises the probability of profitable contraction by the next opening from 58% to 77% and reduces the probability of 44.58% adverse expansion within 375 minutes from 40% to 23%. The latter remains nominally significant across block lengths but fades at the longer next-session exit horizon. A mandatory CE gate has not been validated in portfolio replay.

## 2.5 IV/RV confirmation

IV represents market-implied uncertainty; RV describes recent realized movement. A ratio above one selects a potentially favourable premium-selling environment. The inherited condition compares annualized ATM IV with trailing 20 completed daily log returns (population standard deviation, annualized by √252).

$$
VRP_t=\frac{\sigma_{ATM,t}}{\sqrt{252}\,\operatorname{sd}_{20}(r_d)},\qquad VRP_t>1
$$

The trailing ratio does not reliably distinguish whether implied variance will exceed subsequently realized variance at expiry: observed probabilities are about 76% in both groups. It is an empirical selection condition, not a direct measure of future variance risk premium.

**CE decay evidence.** By next-session 14:57, profitable contraction rises from 49% to 65% (nominal 95% uplift interval +2 to +28 pp) and median net capture from −8% to 34%. PE evidence is mixed. Severe adverse-expansion evidence for CE remains inconclusive.

**Portfolio evidence.** The fully resolved gate ablation reproduces all 328 frozen control trades, retaining inherited fitted decisions and exits.

| Metric | Without IV/RV gate | With IV/RV gate |
|---|---:|---:|
| Net P&L | ₹4.83 lakh | ₹5.38 lakh |
| Max closed-trade DD | ₹25,108 | ₹19,143 |
| Net P&L per trade | ₹1,215 | ₹1,639 |

The gate improves observed profit in every year, but the incremental portfolio P&L interval includes zero. Retain it for now. A maturity-matched alternative would compare implied variance σ²ATM T with forecast physical variance over the same remaining sessions and gaps; this remains a research hypothesis.

## 2.6 What the evidence tells us

The strict CE semivariance gate has the clearest historical evidence for both decay and risk confirmation. By next-session 14:57, the probability of ≥50% adverse expansion falls from 54% to 34%. The favourable CE gap forecast has shorter-horizon risk evidence; IV/RV has stronger CE decay than severe-risk evidence. PCR has limited evidence of faster capture rather than reliable risk reduction.

### Evidence-based classification

| Rule | Decay confirmation | Risk confirmation |
|---|---|---|
| PCR | Some evidence of faster decay | Weak |
| Strict CE semivariance | Strong supporting evidence | Strong supporting evidence |
| CE gap forecast | Some supporting evidence | Positive at shorter horizons |
| IV/RV – CE | Positive | Promising but inconclusive for severe expansion |
| IV/RV – PE | Weak | Inconclusive |

The table summarizes historical supporting evidence, not causal guarantees or proof of incremental value when rules are combined. Cohorts are distinct, the sample has been repeatedly studied, and minute-open marks miss intraminute extremes. No new mandatory gate is implied.

*Research record (private experiment outputs, not distributed): decay_confirmation_experiment/study.py, summarize.py, contracts.parquet, marks.parquet, outcomes.parquet, stats.csv, bootstrap.csv, adverse.py, adverse_probabilities.csv and adverse_bootstrap.csv; semivariance_direction_experiment/; gap_direction_validation_experiment/; vrp_validation_experiment/frozen_like_results.csv and post_backfill_portfolio_bootstrap.csv. Frozen primary replay entry dates through 3 December 2026.*

### Further research (not part of the frozen specification)

- [ ] Complete fully regenerated PCR ablations and investigate volume momentum, price and open-interest context.

- [ ] Evaluate side-specific and joint decay/risk confirmation, including adverse semivariance, directional efficiency, skew dynamics and expiry-cycle migration.

- [ ] Replay a CE gap gate and compare maturity-matched expected variance with trailing IV/RV.

- [ ] Refine stop, target and holding-period distributions using interpretable measures rather than year-specific optimization.

- [ ] Validate execution robustness and use prospective or untouched data before promoting any replacement.

The frozen checkpoint remains unchanged. Prioritize interpretable, cross-year evidence; detailed statistics and diagnostic variants remain available in the cited experiment outputs.

## Research scope and disclosure

This independent, AI-assisted working paper has not been peer reviewed. The results are historical simulations, not live returns or investment advice. The production trading engine, broker integrations, raw options and futures data, and complete reproducibility datasets are not distributed. Figures contain derived historical research observations; public redistribution rights must be cleared before release. The literature review and independent prospective validation remain future work.

