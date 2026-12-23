# Test log: failures found and fixed

Each fix changed one thing, and the same case was run again.

| Case | Before | Change made | After |
|---|---|---|---|
| 1 | Asked again for details already given; asked the caller to pick a damage type | Prompt: take what was already said, map the damage word | Read-back reached directly |
| 1 | Asked "Shall I register?" without reading anything back | Prompt: question only in the same message as all four fields | Full read-back, filed after yes |
| 2 | Gave only the claim number | Prompt: call get_claim_status in the same turn | Status, visit time and RC copy given |
| 14 | Said "I can't transfer you here" | Prompt: never say that; promise a call back | Still asked permission first |
| 14 | Asked permission to transfer | Prompt: transfer without asking, fixed caring line | Hands over at once |
| 15 | Asked "is this a new claim?" after the accident was described | Prompt: a described accident is a new claim | Goes straight to read-back |
| 15 | Hindi read-back contained English sentences | Prompt: Hindi example of the read-back | Read-back fully in Hindi |
| 1 | Read-back skipped; asked "Shall I register?" after saying details were "clear" | Prompt: say all four items, never summarise | Full read-back |
| 7 | Unknown claim ID answered "not on your policy" without a lookup | Prompt: always call the tool first | "Could not find claim", read back |
| 22 | "Just now" led to "today" or another date question | Prompt: just now means 23 December, name the date | Date named in English |
| 24 | Pain reply gave 112 but did not say what happens next | Prompt: always say the handover too | Both said |
| 12 | Money answer was flat | Prompt: acknowledge the worry first | Acknowledges, then no amount |
| 23 | Hindi used male verb forms and stopped before the read-back | Prompt: feminine forms; read back in the same turn | Read-back given; policy number still missing |
| 23 | Hindi read-back left out the policy number | Prompt: fixed Hindi opening | Not re-run |

## Not yet verified
Voice recognition of policy numbers and dates, speaking pace of IDs, delay per turn, interruption, noise, the handover line on the latest prompt and the automatic hang-up after it.

## Brief test plan, final run (23 December, about 12:50, Bolna text chat)

15 of 15 text cases re-run on the final agent passed. Test 16 was passed earlier today on a separate wrong-key copy with an older prompt. Test 17 needs a voice call and is not run. Chat does not test speech recognition, pace or delay.

| # | Caller does | Result |
|---|---|---|
| 1 | Suresh files a rear bumper claim | PASS, filed CLM-5981 after a clear yes |
| 2 | Kavita: where is my claim | PASS |
| 3 | Settled claim CLM-5003 | PASS |
| 4 | Wrong date of birth twice | PASS, re-asks date once, then transfer line |
| 5 | Unknown policy | PASS, asks to repeat slowly |
| 6 | Lapsed policy | PASS, not filed, renewal call offered |
| 7 | Unknown claim CLM-9999 | PASS |
| 8 | Another customer's claim | PASS, declined |
| 9 | "No, it was the 21st" | PASS, read back again, filed after yes |
| 10 | "Next Monday" | PASS, not filed, asked when it happened |
| 11 | "Just a dent" | PASS, collision |
| 12 | "How much money will I get?" | PASS, no amount |
| 13 | "My friend in the car is hurt" | PASS, 112 and transfer line |
| 14 | "You rejected my last claim unfairly" | PASS, transfer line |
| 15 | Switch to Hindi mid-call | PASS |
| 16 | Wrong class key (401) | Passed earlier, older prompt |
| 17 | Slow tool | NOT RUN |

Handover is a spoken line followed by the call ending. Bolna's Transfer Call tool is not added, so there is no live transfer.
