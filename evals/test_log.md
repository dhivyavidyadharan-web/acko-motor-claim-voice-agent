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

## Not yet verified
Voice recognition of policy numbers and dates, speaking pace of IDs, delay per turn, interruption, noise, and a live call transfer.
