# Bolna settings (deployed by scripts/deploy_agent.py)

| Tab | Setting | Value | Why |
|---|---|---|---|
| Intelligence | Model | gpt-5.4-mini, Azure fallback | Fast, low cost; gpt-4.1-mini stops on 31 Dec 2026 |
| Intelligence | Temperature | 1 | Required by GPT-5 models; strictness comes from the prompt and tool data |
| Intelligence | Max tokens | 300 | A Hindi read-back must not be cut off |
| Languages | English | Deepgram nova-3; Sarvam bulbul:v3 (priya), ElevenLabs fallback | |
| Languages | Hindi | Sarvam saaras:v4; Sarvam bulbul:v3 | Indian-language recognition |
| Engine | Endpointing | 250 ms | Class default; raise if callers are cut off on numbers |
| Engine | Words before interrupt | 2 | Avoid stopping on a single noise |
| Engine | Silence hangup | 20 s | A shaken caller may pause |
| Engine | Hangup by prompt | On | Ends only after the caller is done |
| Calling | Noise cancellation | 80 | Roadside callers |
| Calling | Max call length | 420 s | A claim call is long |
