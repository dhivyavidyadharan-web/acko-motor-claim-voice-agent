# Handover to a human agent

- **What happens:** the agent says one caring sentence, the reason, then "I am transferring the call to a human agent", and ends the call.
- **No live transfer:** nothing is connected to a person. The builder chose this for the assessment.
- **When:** injury or pain, dispute or complaint, caller asks for a human, two failed checks, or the caller accepts help after the claim system fails.
- **Status:** prompt and hang-up rule deployed. The new line and the automatic hang-up are not yet tested on a voice call.

[transfer_call.json](../tools/transfer_call.json) is kept for a future live transfer. It is **not deployed**.
