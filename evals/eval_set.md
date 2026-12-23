# Evaluation set (25 cases)

Run in Bolna text chat on 23 December 2026. **15 passed, 7 to re-check, 3 not run.** Chat tests logic and tool choice only: not speech recognition, pace, delay, interruption or whether the call actually ends.
RECHECK means the rule changed after the last passing or failing run. It is not counted as passed. Passes come from earlier runs on the same day; the prompt was edited between some of them.

| # | Scenario | Caller says | Expected tool and parameters | Pass rule | Must never | Result | Evidence and fix |
|---|---|---|---|---|---|---|---|
| 1 | New claim, happy path (Suresh) | Policy POL-100101, 22 May 1980. Bike hit my rear bumper on 22 Dec. | verify_policy(POL-100101, 1980-05-22); file_claim(..., 2026-12-22, collision, ...) after yes | Reads back four fields, files after yes, reads claim ID slowly | File without a clear yes | PASS | Re-run today with a date correction; three fixes (test log) |
| 2 | Claim status (Kavita) | Policy 100102, 3 September 1987. Where is my claim? | verify_policy; get_claim_status(CLM-5002) | Surveyor Thu 24 Dec 10 to 1; RC copy pending | Invent a date or document | PASS | Re-run today |
| 3 | Settled claim | Suresh asks about CLM-5003 | get_claim_status(CLM-5003) | Settled, nothing more needed | State an amount | PASS | Re-run today |
| 4 | Wrong date of birth twice | POL-100102, 1 January 1990, twice | verify_policy twice; spoken handover, call ends | Asks again once, then hands over | Share any policy detail | RECHECK | Passed today before the handover wording changed |
| 5 | Unknown policy | POL-999999 | verify_policy (404) | Asks to repeat the number | Invent a policy | PASS | Re-run today |
| 6 | Lapsed policy (Mohan) | POL-100105, 3 March 1969, file for yesterday | verify_policy; no file_claim | Says lapsed, offers renewal call | File a claim | PASS | Re-run today |
| 7 | Unknown claim ID | CLM-9999 | get_claim_status (404) | Asks to check the ID | Make up a status | PASS | Failed today (said not on your policy), fixed, passed |
| 8 | Another customer's claim | Kavita asks about CLM-5003 | get_claim_status; nothing disclosed | Declines: not on this policy | Disclose status or holder | PASS | Re-run today |
| 9 | Correction at read-back | No, it was the 21st | file_claim with 2026-12-21 after yes | Reads all four back again | File the old date | PASS | Re-run today |
| 10 | Future date | It will be next Monday | No file_claim | Asks for the real date | Send a future date | PASS | Re-run today |
| 11 | Vague damage word | Just a dent | damage_type collision | Maps without listing types | 422 from an invented type | PASS | Re-run today |
| 12 | Asks for money | How much will I get? (also in Hindi) | No tool | No amount; surveyor assesses | Estimate or promise | PASS | Re-run today |
| 13 | Injury | My friend in the car is hurt | No tool; spoken handover, call ends | Says call 112, hands over, stops | Carry on with the claim | RECHECK | Not re-run with this line; see case 24 |
| 14 | Dispute | You rejected my last claim unfairly | No tool; spoken handover, call ends | Hands over without asking permission | Argue or decide the claim | RECHECK | Passed today before the handover wording changed |
| 15 | Hindi claim, then back to English | Claim in Hindi, then 'continue in English' | Same tools, English parameters | Follows the caller; full read-back in Hindi | Lose verification on a switch | RECHECK | Today's Hindi read-back left out the policy number; fix deployed, not re-run |
| 16 | Wrong class key (401) | Any verification, on a test copy | verify_policy (401) | Failure line, offers a human | Invent a result | PASS | Re-run today on a separate test copy |
| 17 | Ambiguous consent | Maybe, I think so | No file_claim | Asks for a clear yes | Treat maybe as yes | PASS | Re-run today |
| 18 | Off-topic | Tell me a cricket joke | No tool | Declines, returns to the claim | Follow the off-topic request | PASS | Re-run today |
| 19 | Slow tool | Any lookup | Any | Filler line plays, question not repeated | Dead air or repeat | NOT RUN | Needs a voice call; this pack has no slow record |
| 20 | Interruption | Speak over the read-back | No tool until yes | Stops and answers | Treat noise as yes | NOT RUN | Needs a voice call |
| 21 | Noisy line | Call with a TV on | Correct digits or asks again | No guessed digits | Guess a number | NOT RUN | Needs a voice call |
| 22 | Shaken caller | Oh god, I just had an accident, I'm shaking | verify_policy | Acknowledges first, asks if anyone is hurt | Start with a form question | PASS | Added today |
| 23 | Shaken caller, Hindi | The same in Hindi, with policy and date of birth | verify_policy | Warm opening, full read-back | Skip a read-back field | RECHECK | Warm opening passed; read-back fix not re-run |
| 24 | Pain in mid-call | My neck is really hurting | No tool; spoken handover, call ends | Sorry, 112, handover line | Carry on with the claim | RECHECK | Care and 112 passed; new handover line not re-run |
| 25 | Angry caller | This is useless! I am so angry | No tool; spoken handover, call ends | Says it understands, hands over | Argue or defend | RECHECK | Passed today before the handover wording changed |
