# Acko motor claim voice agent: one page

Student case study for Mesa School with mock data. Not affiliated with or endorsed by Acko.

**Buyer:** head of customer support. **Problem:** claim calls are long, stressful and error-prone.

**Does:** verifies the holder, files a new claim after a clear yes or reads the status of one, in English or Hindi, and tells injured or disputing callers it is transferring them to a human agent, then ends the call (no live transfer in this build).

**Will not:** promise money or approval, file without consent, or read out another person's claim.

**Evidence:** 15 of 15 text cases from the brief's test plan passed on the final agent; the wrong-key case passed on an earlier version; the slow-tool case needs a voice call. Total delay per turn: not measured.

**Cost (estimate):** about Rs 16 of agent time for a 3-minute call against Rs 45 for a human call (class example). Details and assumptions in [BUSINESS_CASE.md](BUSINESS_CASE.md).

**Pilot:** four weeks on a small share of claim calls; stop at once on any claim filed without consent or any data disclosed to the wrong person.

**Limits:** not yet voice-tested; the handover is spoken only, with no live transfer; consent and ownership rest on the prompt.
