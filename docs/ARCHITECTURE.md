# Architecture

![Components map](../architecture/components_map.png)

Caller, telephony or browser, Bolna speech-to-text, language model, tool choice, Mesa Sandbox API, reply, Bolna text-to-speech, caller. For handover the agent says it is transferring the call to a human agent and ends the call; no live transfer is wired. Call History and the test log are the monitoring layer. There is no backend of our own: Bolna calls the sandbox directly.

## Conversation states
| State | Needs | Tools allowed | Never | Next, or on failure |
|---|---|---|---|---|
| Greeting and language | none | none | state account data | Collect policy number |
| Collect policy number and DOB | both | none | guess a digit | Verify |
| Verify | policy number, DOB | verify_policy | share before verified | Intent; second failure: handoff |
| Intent | verified | none | restart verification on a language switch | New claim or status |
| Collect claim | active policy | none | re-ask known facts | Read-back; lapsed: renewal callback |
| Read-back and consent | four fields | none | treat maybe or silence as yes | Submit; correction: read back again |
| Submit | clear yes | file_claim once | retry | Confirmation; uncertain: handoff |
| Status lookup | claim ID | get_claim_status | invent status | Ownership check |
| Ownership check | returned policy_number | none | disclose a mismatch | Status reply, or decline |
| Handoff | reason | none (spoken line) | promise an outcome | Call ends |
| API failure | error or no reply | one retry on reads | invent success | Offer a human |
| Completion | caller says nothing else | end call | end during a claim | |

These states are guidance in the prompt, not a program. The model is instructed to follow them; nothing outside the model blocks a wrong transition.

## Errors
| Code | Meaning | Agent does |
|---|---|---|
| 401 | Bad key | Failure line, offer a human |
| 404 policy or claim | Not found | Ask to repeat the number or ID |
| 409 | Lapsed policy | Explain, offer renewal callback |
| 422 | Bad field | Ask again for that field |
| 503, timeout, empty | Unknown outcome | Reads: one retry. Writes: never retry; offer a human |
