![SaaS Replay — Find the SaaS your buyers already need.](assets/banner.svg)

# SaaS Replay

**Which proven SaaS could you sell to people you can already reach?** Give your AI agent your portfolio, industry experience and distribution channels. It researches existing products, ranks three opportunities and designs a paid test for the strongest one.

Works as a Markdown skill for **Claude Code, Codex and Cursor**. Live research needs web access. The optional revenue calculator uses only Python’s standard library.

[See a sample report](examples/agency.md) · [Read the skill](skills/saas-replay/SKILL.md) · [Inspect the math](skills/saas-replay/forecast.md)

## Try it

With the Skills CLI installed or available through npm, run this from your project.

```sh
npx skills add amrutejr/saas-replay --skill saas-replay
```

Start a fresh chat and paste this prompt.

> Use saas-replay. Interview me about what I’ve built and who I can reach. Find three existing SaaS businesses I could adapt, challenge the winner and estimate what I could earn in 30 days and a year.

<details>
<summary>Manual installation and other assistants</summary>

Download or clone this repository. Copy the entire <code>skills/saas-replay</code> directory to the appropriate location.

| Agent | Personal installation |
| --- | --- |
| Claude Code | <code>~/.claude/skills/saas-replay/</code> |
| Codex | <code>~/.agents/skills/saas-replay/</code> |
| Cursor | <code>~/.cursor/skills/saas-replay/</code> |

For a chat assistant with file uploads, attach [SKILL.md](skills/saas-replay/SKILL.md) and [forecast.md](skills/saas-replay/forecast.md). Ask it to follow both files and use the prompt above. Without Python it can work through the formulas manually. Without browsing, provide product links with pasted pricing and evidence.
</details>

## What a decision looks like

> **Test client approvals for small design agencies.** You know 20 agency owners. Offer to collect sign-off on one live project for $49. Build the approval page only if two owners pay.

In this fictional example, the founder has 12,000 followers but no evidence they buy agency software. The forecast counts **zero sales from followers**.

| Scenario | First 30 days | Month 12 MRR | Year 1 sales |
| --- | ---: | ---: | ---: |
| Downside | $0 | $0 | $0 |
| Base | $98 | $393.80 | $3,101.74 |
| Upside | $196 | $884.21 | $6,690.50 |

These are conditional gross sales projections. [Change the example inputs](examples/agency.json) and run the calculator locally.

```sh
python3 skills/saas-replay/scripts/forecast.py examples/agency.json
```

## How it chooses

1. **Map your advantages.** The interview covers your role, previous launches, existing business, portfolio, X and LinkedIn activity, customer relationships, communities and time budget. Estimates and skipped questions are fine.
2. **Look for buyers who already spend.** The agent checks TrustMRR, Product Hunt, specialist directories, pricing pages and buyer complaints. It flags inaccessible sources and distinguishes verified metrics from founder claims.
3. **Rank the options.** Buyer access carries 30 points, evidence of spending 25, expertise 15, switching incentive 15 and feasibility 15. An add-on to your current product can win.
4. **Stress-test the recommendation.** Remove the weakest channel, account for churn and sales delays, then compare achievable revenue with the market ceiling.
5. **Try to get paid.** Get a seven-day experiment, an outreach draft and criteria for building, revising or walking away.

Adapt a proven workflow with original design, code and branding. The validation questions draw inspiration from [Garry Tan’s gstack office hours](https://github.com/garrytan/gstack/tree/main/office-hours). No gstack installation is required.

## Privacy and contributions

The calculator reads a local JSON file and makes no network requests. Your AI host handles prompts and web searches. Share aggregated metrics and keep personal reports in the ignored `private/` directory. Never commit customer lists or credentials.

Found a case where the skill picked the wrong product? Open an issue with an anonymized founder profile, the recommendation and the evidence that would change it. See [contributing](CONTRIBUTING.md) for tests and review criteria.

[MIT license](LICENSE)
