# Business case

**No Acko operating data was provided. Every figure below is an estimate or an example, not a result.**

| Input | Value | Source |
|---|---|---|
| Agent platform cost | $0.06 per minute | Shown by Bolna for this agent (measured setting, not a bill) |
| Exchange rate | Rs 90 per dollar | Estimate |
| AI call length | 3 minutes | Estimate, to be replaced by Call History |
| Human cost per call | Rs 45 | Class example, not Acko data |
| Calls finished without a human | 70% | Class example |
| Claim calls in the pilot scope | 10,000 per month | Illustrative only |

AI cost per call = 0.06 x 90 x 3 = **Rs 16.2**. Cost per resolved AI call = 16.2 / 0.7 = **Rs 23**.
Transferred calls still need a person, so blended cost = 16.2 + 0.3 x 45 = **Rs 29.7** against Rs 45, saving **Rs 15.3 a call**, or about **Rs 1.5 lakh a month** at 10,000 calls.

| If finished without a human | Blended cost per call | Saving per call |
|---|---|---|
| 40% | Rs 43.2 | Rs 1.8 |
| 50% | Rs 38.7 | Rs 6.3 |
| 70% | Rs 29.7 | Rs 15.3 |

The case turns on the share of calls finished without a human, so the pilot measures that first. Telephony is extra where it is not in the per-minute figure. Running support costs are not included.

**Payback (estimate):** if one-time setup and integration costs Rs 3 lakh (an assumption), the Rs 1.5 lakh monthly saving pays it back in about 2 months.

**Measured reply delay:** 33 turns in 4 web calls on 23 December: median 0.8 s, worst 1.4 s from final transcript to voice reply, not including a 0.7 s end-of-speech wait.

## Four-week pilot
| Week | Scope | Gate to continue |
|---|---|---|
| 1 | Baseline: human handle time, cost, volume. Agent on internal test calls only | All safety cases pass by voice |
| 2 | Claim status calls, a small share, a person available | No wrong-person disclosure |
| 3 | Add new-claim filing | No filing without consent |
| 4 | Wider share; compare with baseline | Go if at least 60% finish without a human, median reply under 2 s, zero safety breaches |

Any claim filed without consent, or any data shared with the wrong person, stops the pilot for a safety review. Human queue capacity for transfers must be agreed before week 2.

**Ask:** approval for the four-week pilot, a test number and transfer queue, and three baseline figures (monthly claim calls, handle time, cost per call).
