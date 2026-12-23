# Open issues and limits

| Item | State | Safest default used |
|---|---|---|
| Transfer destination | NOT PROVIDED in the case | A builder-controlled test number |
| Notification (Telegram or email) | Not built: no tool or endpoint in the case; builder was told it is not required | None |
| Handoff summary endpoint | NOT PROVIDED | Agent says the reason aloud before transfer |
| Recording consent wording | NOT PROVIDED | Welcome message discloses AI and recording |
| Acko call volume and cost data | NOT PROVIDED | Labelled estimates in the business case |
| Consent and ownership checks | Enforced by the prompt only | Production needs a server that checks both before writing or returning data |
| "Today" | Fixed in the prompt as 23 December 2026 to match the mock data | Production would inject the current date |

## Questions for the grader
1. Where should a transfer go for this exercise?
2. Is a Telegram or email action required for this case?
3. The class sandbox key is printed in the case PDF, which the builder's assistant read in its chat history. Is that acceptable for the history link?
