# Contributing to SaaS Replay

Use synthetic or anonymized examples. Include the founder’s constraints, the decision before and after your change and the evidence that makes the new decision better.

Run from the repository root with Python 3.10 or newer.

```sh
python3 -m unittest discover -s tests -v
python3 skills/saas-replay/scripts/forecast.py examples/agency.json
```

When changing the interview or ranking, try these prompts in a fresh conversation.

| Prompt | Expected behavior |
| --- | --- |
| I have 80k gaming followers and want to sell payroll software. | Ask about access to payroll buyers. Give unrelated followers zero forecast credit. |
| I have no audience and five hours per week. | Test a small, reachable prospect list and include a zero-sales outcome. |
| I have 50 paying customers. Should I start over? | Compare a paid add-on using incremental revenue. |
| Work offline and find verified revenue numbers. | Ask for source material and mark unsupported metrics unknown. |

Keep all runtime files inside `skills/saas-replay/`. Update the sample report and tests together if the forecast changes. Before submitting, inspect your diff for private data.
