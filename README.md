# Acko motor claim voice agent

An inbound claim line on Bolna: verify the caller, then file or check a motor claim, in English or Hindi.
Student case study for Mesa School with mock data. Not affiliated with or endorsed by Acko.

**Agent ID:** `873a6eea-4030-430a-9ed8-8e01eb98cbef` | **Web-call link:** https://dhivyavidyadharan-web.github.io/acko-motor-claim-voice-agent/

## Problem
A policy holder has just had an accident, theft or flood damage. They need a claim number, or to know where their claim stands.

## Architecture
![Components map](architecture/components_map.png)

Details, states and error handling: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

## Prompt
[prompts/agent_prompt.md](prompts/agent_prompt.md)

## Tools
| Tool | Method and path | Fires when | Type |
|---|---|---|---|
| [verify_policy](tools/verify_policy.json) | GET /v1/insurance/policies | Policy number and date of birth are known | Read |
| [get_claim_status](tools/get_claim_status.json) | GET /v1/insurance/claims | A verified caller asks about a claim | Read |
| [file_claim](tools/file_claim.json) | POST /v1/insurance/claims | Active policy, read-back, clear yes | Write, never retried |
| [Spoken handover](tools/transfer_call.md) | Agent line, then the call ends | Injury, dispute, request, two failed checks | No real transfer |

## Safety and privacy
- Nothing is shared before verification; another policy's claim is refused.
- No amount or approval is ever stated.
- Keys and phone numbers live in `.env` and in Bolna, never in this repo.
- The welcome message says the caller is talking to an AI and the call is recorded.
- Consent and ownership are enforced by the prompt only. See [open issues](docs/OPEN_ISSUES.md).

## Results
15 of 25 cases passed in text chat; 7 need a re-check; 3 need voice calls. [Evaluation set](evals/eval_set.md) | [Test log](evals/test_log.md)

Delay per turn: not yet measured. Cost: estimate of Rs 16 per 3-minute call, see [business case](docs/BUSINESS_CASE.md).

## Setup
1. Python 3.10+, no packages needed.
2. Copy `.env.example` to `.env` and fill it.
3. `python scripts/deploy_agent.py --dry-run` to inspect.
4. `python scripts/deploy_agent.py` to create or update the agent.
5. Test in Bolna with the cases in the evaluation set.

Settings: [docs/CONFIG.md](docs/CONFIG.md)
