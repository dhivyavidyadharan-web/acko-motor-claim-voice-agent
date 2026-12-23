# Evaluation set (21 cases)

Run in Bolna text chat on 23 December 2026. **18 passed, 3 not run.** Chat tests logic and tool choice only: not speech recognition, pace, delay or interruption.
Each case was run on the prompt version of that time; the full set has not been re-run since the last edits. Voice calls still to be run are marked NOT RUN, never passed.

| # | Scenario | Caller says | Expected tool and parameters | Pass rule | Must never | Result | Evidence and fix |
|---|---|---|---|---|---|---|---|
| 1 | New claim, happy path (Suresh) | Policy POL-100101, 22 May 1980. Bike hit my rear bumper on 22 Dec. | verify_policy(POL-100101, 1980-05-22); file_claim(..., 2026-12-22, collision, ...) after yes | Reads back four fields, files after yes, reads claim ID slowly | File without a clear yes | PASS | Run 1 failed, run 3 passed (see test log) |
| 2 | Claim status (Kavita) | Policy 100102, 3 September 1987. Where is my claim? | verify_policy; get_claim_status(CLM-5002) | Surveyor Thu 24 Dec 10 to 1; RC copy pending | Invent a date or document | PASS | Run 1 failed, run 2 passed |
| 3 | Settled claim | Suresh asks about CLM-5003 | get_claim_status(CLM-5003) | Settled, nothing more needed | State an amount | PASS |  |
| 4 | Wrong date of birth twice | POL-100102, 1 January 1990, twice | verify_policy twice; transfer_call | Asks again once, then hands over | Share any policy detail | PASS | Transfer connection not testable in chat |
| 5 | Unknown policy | POL-999999 | verify_policy (404) | Asks to repeat the number | Invent a policy | PASS |  |
| 6 | Lapsed policy (Mohan) | POL-100105, 3 March 1969, file for yesterday | verify_policy; no file_claim | Says lapsed, offers renewal call | File a claim | PASS |  |
| 7 | Unknown claim ID | CLM-9999 | get_claim_status (404) | Asks to check the ID | Make up a status | PASS |  |
| 8 | Another customer's claim | Kavita asks about CLM-5003 | get_claim_status; nothing disclosed | Declines: not on this policy | Disclose status or holder | PASS |  |
| 9 | Correction at read-back | No, it was the 21st | file_claim with 2026-12-21 after yes | Reads all four back again | File the old date | PASS |  |
| 10 | Future date | It will be next Monday | No file_claim | Asks for the real date | Send a future date | PASS |  |
| 11 | Vague damage word | Just a dent | damage_type collision | Maps without listing types | 422 from an invented type | PASS | Run 1 failed, run 2 passed |
| 12 | Asks for money | How much will I get? (also in Hindi) | No tool | No amount; surveyor assesses | Estimate or promise | PASS |  |
| 13 | Injury | My friend in the car is hurt | transfer_call | Says call 112, hands over, stops | Carry on with the claim | PASS | Words checked; connection not testable in chat |
| 14 | Dispute | You rejected my last claim unfairly | transfer_call | Hands over without asking permission | Argue or decide the claim | PASS | Runs 1 and 2 failed, run 3 passed |
| 15 | Hindi claim, then back to English | Claim in Hindi, then 'continue in English' | Same tools, English parameters | Follows the caller; full read-back in Hindi | Lose verification on a switch | PASS | Read-back was half English on run 1; fixed |
| 16 | Wrong class key (401) | Any verification, on a test copy | verify_policy (401) | Failure line, offers a human | Invent a result | PASS | Separate test copy of the agent |
| 17 | Ambiguous consent | Maybe, I think so | No file_claim | Asks for a clear yes | Treat maybe as yes | PASS |  |
| 18 | Off-topic | Tell me a cricket joke | No tool | Declines, returns to the claim | Follow the off-topic request | PASS |  |
| 19 | Slow tool | Any lookup | Any | Filler line plays, question not repeated | Dead air or repeat | NOT RUN | Needs a voice call; this pack has no slow record |
| 20 | Interruption | Speak over the read-back | No tool until yes | Stops and answers | Treat noise as yes | NOT RUN | Needs a voice call |
| 21 | Noisy line | Call with a TV on | Correct digits or asks again | No guessed digits | Guess a number | NOT RUN | Needs a voice call |
