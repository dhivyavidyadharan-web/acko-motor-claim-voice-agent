# Acko motor claim voice agent: one page

Student case study for Mesa School with mock data. Not affiliated with or endorsed by Acko.

**Job:** verify the policy holder, then file a new claim or read the status of one, in English or Hindi.

**Stack:** Bolna (simple agent) | Deepgram nova-3 (English), Sarvam saaras:v4 (Hindi) | gpt-5.4-mini, Azure fallback | Sarvam bulbul:v3 voice | 3 sandbox tools + Bolna Transfer Call.

**Flow:** greet, verify_policy (policy number + date of birth), then get_claim_status, or collect three facts, read back four, clear yes, file_claim, read the claim number slowly.

**Guardrails (enforced in the prompt):** nothing shared before verification; another person's claim is refused; no filing on a lapsed policy; no amount or approval; transfer on injury, dispute, request or two failed checks; a fixed failure line when a tool fails.

**Choices:** no backend, Bolna calls the sandbox directly (fewer parts, lower delay). Smaller model for faster replies. gpt-4.1-mini rejected because it stops working on 31 December 2026.

**Testing:** 18 cases in [tests/eval_set.csv](../tests/eval_set.csv): 17 passed in text chat, 1 (slow tool) not run.

**Known limits:** text chat does not test speech recognition, pace or delay. Call transfer is a phone feature and may not work on a web call. Ownership and read-back rules rest on the prompt, not on the API; production would enforce them server-side.

**Files:** [prompt](../agent/system_prompt.md) | [tool JSON](../agent/tools.json) | [agent config](../agent/agent_config.json) | [languages](../agent/multilingual.json)
