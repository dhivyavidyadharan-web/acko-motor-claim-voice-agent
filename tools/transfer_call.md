# Transfer Call (Bolna built-in)

- **When:** injury, dispute or complaint, caller asks for a human, two failed checks, or the claim system fails and the caller wants help.
- **Destination:** not given in the case. A number controlled by the builder is used for testing and is kept in `.env` as `TRANSFER_PHONE_NUMBER`.
- **Before transferring:** the agent says in one sentence why, and what it has noted.
- **If it cannot connect:** the agent says a colleague will call back, and stops the claim.
- **Status:** configured. NOT tested on a live phone call. Web and chat tests cannot connect a transfer.

The JSON used at deploy time is in [transfer_call.json](transfer_call.json).
