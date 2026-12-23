# Acko motor claim voice agent

Inbound claim line built on Bolna: verify, then file or check a motor claim, in English or Hindi.
Student case study for Mesa School with mock data. Not affiliated with or endorsed by Acko.

- [One page summary](docs/one_pager.md)
- [System prompt](agent/system_prompt.md)
- [Tool JSON](agent/tools.json) (keys are placeholders)
- [Test cases and results](tests/eval_set.csv)

## Run it
Python 3.10+, no packages. Copy `.env.example` to `.env`, fill it, then `python scripts/deploy_agent.py`.
