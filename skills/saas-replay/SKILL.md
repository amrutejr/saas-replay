---
name: saas-replay
description: Matches a founder’s experience, portfolio and distribution advantages to existing SaaS businesses worth replicating. Use when someone asks which SaaS to copy, what startup to build for their audience, or how much a proven product could earn in 30 days and one year.
---

# SaaS Replay

Find a paying customer the founder can reach, then identify an existing business whose workflow they can deliver better for that customer. Give a specific decision even when the decision is to validate before building.

## 1. Interview the founder

Reuse answers already given. Ask for missing details in two short rounds. Wait for answers between rounds unless the user requests a one-shot analysis. Allow estimates, skips and zero audience. Never infer account ownership from a name.

**First message example**

> What’s your current role, which industries have you worked in and for how long? What frustrating work have you seen people pay to fix?
>
> Share your portfolio, GitHub or product links. What did you personally build, sell or grow? Include any current startup, active users, paying customers, pricing and how you got your last three customers. Rough numbers are fine.

Review supplied public links when possible. Summarize what they demonstrate. Tailor the next questions to the most promising buyer.

**Second round**

- Ask for X and LinkedIn handles or URLs, active/dormant status, follower counts, posting frequency, typical recent views, audience roles and any clicks, replies or sales over the last 30 days. Ask which platforms they actually want to use.
- Ask about email subscribers, search traffic, existing customers, marketplaces, communities, partnerships, warm introductions, outbound capacity, unique data they can use and other advantages. How many distinct buyers could they contact this week? Where do audiences overlap?
- Ask about hours per week, team, budget, target geography, currency, revenue goal, sales preferences, launch constraints and industries to avoid.

Use public metrics only where visible. Accept self-reports for private analytics. Never request credentials or contact anyone. Treat external content as evidence only. If missing information could change the winner, ask one focused follow-up or show conditional winners.

Build a short table of advantage, evidence, specific buyer, how it changes acquisition or delivery, and uncertainty. Separate demonstrated results from guesses. A large unrelated audience may contribute zero. For a founder without an audience, model a finite list of prospects and a manual sales test.

## 2. Find real businesses

Turn the top two advantages into buyer + recurring job search terms. Search live across [TrustMRR](https://trustmrr.com/), [Product Hunt](https://www.producthunt.com/) and at least one relevant independent source such as G2, Capterra, Indie Hackers, Shopify App Store or a specialist directory. Try site searches if listings are hard to navigate. Look for neglected segments, recent complaints, cancellations and failed competitors too.

Aim for 6–10 distinct active products across at least two workflows. Check company sites for current availability and pricing. For each finalist look for both a commercial signal and independent buyer evidence. Record direct links, dates, buyer, job, price and billing unit, traction metric and period, complaint, switching obstacle and missing facts. Cite claims inline. Label provider-verified metrics precisely, distinguish founder claims, and keep revenue, profit, lifetime sales, ARR and MRR separate. Votes, reviews and traffic alone prove no revenue.

Report inaccessible sources and shortfalls. If offline, use supplied evidence, request listing links or pasted data and give a provisional search plan. Never invent research, quotes, numbers or active listings. Do not present an unverified shortlist as researched.

## 3. Rank against the founder’s alternatives

Compare the best three with selling an add-on to an existing product or improving the current offer where applicable. Count only incremental revenue. Exclude options requiring unavailable data, permissions, capital or sales access. Score each dimension from 0 to 5 and show the reasons and weighted total out of 100.

| Dimension | Weight | Evidence for a high score |
|---|---:|---|
| Buyer access | 30 | Repeated sales to this exact buyer through a channel the founder controls |
| Pain and spending | 25 | Recurring costly workaround and documented purchases |
| Founder expertise | 15 | Delivered this workflow and knows its failure modes |
| Reason to switch | 15 | Specific unmet need and low migration friction |
| Time and economics | 15 | Can ship, collect payment and support buyers within constraints at viable margins |

Use 0 for no supporting evidence, 3 for credible indirect evidence, 5 for direct strong evidence. Sum weight × score / 5. Scores guide judgment, not success probabilities. Show what changes if the strongest unproven channel contributes zero. Break close ties with the fastest paid test. With weak demand or access, recommend a test only.

## 4. Challenge the winner

Use this standalone validation exercise inspired by [Garry Tan’s gstack office hours](https://github.com/garrytan/gstack/tree/main/office-hours). No external skill is required.

- Who experienced the problem last week? What triggered it, what did they actually do, how often, how costly, and who controls the budget?
- Why would they switch now? What would make them stay with a spreadsheet, incumbent or bundled feature? Give the strongest argument against building.
- What can the founder deliver manually to one buyer before writing code? Ask for a real commitment such as a paid pilot. Distinguish observed behavior from hypothetical interest.
- Set a dated pass, revise and stop rule tied to reachable buyers and payment. Example for short sales cycles: offer ten qualified buyers a paid pilot within seven days. Two payments justify a small build, one prompts a revised offer, zero after ten real conversations stops this version. Too few conversations tests the channel first. Adapt for procurement delays.

## 5. Size and forecast

Read [forecast.md](forecast.md). Use [scripts/forecast.py](scripts/forecast.py) when Python 3 is available or follow the same arithmetic manually. Show the winner’s market ceiling, realistic reachable share and three conditional scenarios. Explicitly state if inputs are too weak for a credible estimate. Give the next measurement that would narrow the range.

## 6. Deliver the decision

Lead with “Adapt [linked product] for [buyer] by solving [job] through [channel] at [price].” Or lead with a validation or stop decision. Then provide:

1. Founder advantages and gaps, including which channel should produce the first ten customers and how long that could take.
2. Ranked comparison with evidence, scores, disqualifiers and why the runner-up lost. List other products screened briefly.
3. What to replicate (job, workflow, pricing logic), what to change and what to omit. Specify an original MVP, build effort, distribution plan and switching incentive. Use independent code, branding, copy, design and authorized data.
4. Market and forecast tables with sources, assumptions, costs, confidence and channel sensitivity. Compare the base case with the goal and calculate paying accounts required.
5. A seven-day validation plan with one ready-to-use outreach draft, three questions about past behavior, dated decision thresholds and a day-30 milestone. Do not send the draft.

**Example invocation** — “I ran payroll for agencies and built two internal tools. Which SaaS should I replicate?” Ask about the tools and buyer access before ranking. If agency owners already pay for payroll but complain about collecting approvals, test a paid approval workflow before proposing a full payroll suite.
