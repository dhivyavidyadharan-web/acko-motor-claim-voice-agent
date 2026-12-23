# Acko motor claim voice agent: one page

Student case study for Mesa School with mock data. Not affiliated with or endorsed by Acko.

**Buyer:** head of customer support. **Problem:** claim calls are long, stressful and error-prone.

**Does:** verifies the holder, files a new claim after a clear yes or reads the status of one, in English or Hindi, and tells injured or disputing callers it is transferring them to a human agent, then ends the call (no live transfer in this build).

**Will not:** promise money or approval, file without consent, or read out another person's claim.

**Evidence:** 15 of 25 cases passed in text chat; 7 need a re-check; 3 need voice calls. Delay per turn: not yet measured.

**Cost (estimate):** about Rs 16 of agent time for a 3-minute call against Rs 45 for a human call (class example). Details and assumptions in [BUSINESS_CASE.md](../docs/BUSINESS_CASE.md).

**Pilot:** four weeks on a small share of claim calls; stop at once on any claim filed without consent or any data disclosed to the wrong person.

**Limits:** not yet voice-tested; the handover is spoken only, with no live transfer; consent and ownership rest on the prompt.

## In this folder
- [Prompt](agent_prompt.md)
- Tool JSON: [verify_policy](tools/verify_policy.json), [get_claim_status](tools/get_claim_status.json), [file_claim](tools/file_claim.json); [handover](tools/handover.md)
- [Test log](test_log.md) and [evaluation set](eval_set.md)
