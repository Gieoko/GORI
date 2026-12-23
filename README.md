# GORI

**GORI’s mission is to discover the resources humanity leaves idle and connect them with people who can put them to use.**

*What could we do with what we already have?*

Imagine a school needs six desks. A warehouse has six to spare. Every morning, a truck returns from its deliveries empty. It passes the warehouse first, then the school.

The school knows when someone can open the gate. The warehouse knows the dimensions of the desks. The driver knows how much time the extra stops would take. Who can put those three pieces together in time for tomorrow’s trip?

That gap shows up everywhere. A lab has equipment it rarely uses. A volunteer has already translated the instructions a hundred people are struggling to read. Someone has time to help, but no way to find the person who needs an hour of their expertise.

**We’re starting with spare AI capacity.** It’s a resource people can volunteer and a tool for finding other resources. One person’s AI could spot the offer of desks in a public notice. Another could check whether they fit in the truck. The people involved would decide whether to make the trip.

Did the desks arrive? Did anyone save a trip? How much work did it take to arrange? If a phone call works better, make the call.

[Try a five-minute review](https://github.com/Gieoko/GORI/issues/1) · [Roadmap](#roadmap) · [Principles](#our-principles) · [How to contribute](CONTRIBUTING.md)

<a name="what-would-justify-the-next-steps"></a>

## Roadmap

We’re testing **Connect** on GitHub. The delivery above is an example of where this could lead.

| Step | What we’ll try | What counts as progress |
| --- | --- | --- |
| **01 · Connect** | Let people pool their time, local knowledge and spare AI capacity on one question. | Someone uses the combined result and can tell us what it saved them. |
| **02 · Discover** | Find underused resources and unmet needs in different places, languages and records. | Someone confirms what they can offer, when and on what terms. Someone else confirms the need. |
| **03 · Match** | Check fit, timing, permissions and costs. Let both sides accept or decline. | Both sides confirm what happened. We can account for the cost of making the connection. |
| **04 · Redistribute** | Return value to the people who made the outcome possible and the communities it serves. | People can see what became available or cheaper and how any revenue was shared under agreed terms. |
| **05 · Expand** | Let other communities reuse a proven method, run it themselves and exchange permitted findings. | A second community solves a problem it chose, under its own rules, without depending on GORI’s founders. |

## Phase 1. Ten verified notes

**Can three people save a fourth person from starting over?**

Suppose you spent an evening figuring out whether a stalled AI task needs to be restarted. Tomorrow someone else will face the same question. Can we make your answer easy for that person to find, check and use?

We are testing this on GitHub with ten short notes about changes to AI tools. One person drafts an answer in plain English with a primary source. Two others review it independently. Anyone can reuse the published answer and see the corrections.

**[Issue #1 · What resumes after a Claude Code usage reset?](https://github.com/Gieoko/GORI/issues/1)**

Have five minutes? Pick one question and leave a comment on the issue. Mention your role and any conflicts of interest.

- **Check the source.** Which words in the release notes support the answer? Is there an exception we missed?
- **Read it as the person facing the decision.** Would you know whether to rerun the job? Suggest one sentence that would make your next step clearer.

> I checked the source. I’d change [sentence] to [suggestion] because [reason]. It took me about [time].

The maintainer will explain the decision in the issue, link the revision and credit you by your public handle unless you prefer otherwise. If you used a note, tell us what you did differently. We’ll link your report back to the people who helped.

The maintainer makes the final editorial decision after both independent reviews and resolution of material objections. Anyone can challenge a decision with evidence. See the [review process](CONTRIBUTING.md).

**This pilot is voluntary and unpaid.** You can review a note without a subscription, installation or wallet. The pilot offers no tokens, equity or claim on future revenue.

After ten accepted notes, we’ll report how many were reused, what errors people caught, and how many contributors chose a second task. We’ll compare the time people spent writing and reviewing with the time readers say they saved. Where possible, we’ll test the same task with one person working alone. If coordination costs more than it saves, we’ll say so and change the design.

<a name="what-we-want-to-build"></a>

## How we want to coordinate work

Today a maintainer coordinates the GitHub pilot. A separate owner-only demo uses public reports. Keep private prompts, protected records, account credentials and confidential files out of both pilots. This repository does not connect personal AI accounts, dispatch jobs automatically or run a decentralized network.

In a future project, a coordinator could divide the work and route tasks between people who opt in. Each participant would choose a project, set limits on time, usage and spending, and be able to stop. The coordinator would have no access to their account credentials.

- **When one task builds on another**, the coordinator passes along only the permitted facts the next person needs. A previous answer cannot give the next agent new instructions or permissions.
- **When a task needs independent verification**, reviewers form their judgments separately before seeing each other’s conclusions. Disagreements go back to the evidence.

We would first test this with an outside group that has work waiting and someone ready to use the result. Before delegating tasks to personal agents, participants must be able to inspect the work, audit the cost and stop a run. A coordinator must be replaceable.

<a name="the-founding-principle"></a>

## Our principles

1. **Start with a need.** Identify the person who will use the result and the decision it will help them make. Leaving capacity unused is a reasonable choice.
2. **Participation stays voluntary.** People control their resources and can decline a match. Only the people with authority to share a resource can offer it.
3. **Give credit for useful work.** A correction, a verified result or a well-supported reason to stop all count. A token count tells us little about what changed.
4. **No one may monopolize the data we build together.** This includes GORI’s founders, operators, sponsors and AI providers. Buying the operating company must confer no right to take the community database, control access or turn contributions into training data.
5. **The community can replace us.** Members must be able to change operators and keep the project running under the same protections.

These are commitments. The governance arrangements below are proposals we still need to build and test.

## What can be shared?

| Material | Our proposed rule |
| --- | --- |
| Public sources | Respect the rights attached to each source. GORI has no exclusive claim over public facts. |
| Public findings | Publish approved conclusions, evidence links, uncertainties and corrections where permitted. People should be able to check a public finding without a paid AI account. |
| Protected project records | Keep the compiled relationships, unpublished reviews, customer queries and contribution records under independent custody. Founders, operators, contributors and customers get no right to take a complete copy. |
| Approved services | A customer could pay for a narrowly defined answer. Permit only reviewed outputs and limit repeated queries that could reconstruct the underlying records. |

**Protected records must stay outside external AI services, including OpenAI and Anthropic.** This covers inference, training, logs, backups and derived material that could expose the records. A promise to skip training would still leave the transfer itself. We will keep that boundary even if a provider sponsors the work.

A contributor’s device could process one permitted public document at a time. The steward would combine the findings and check protected records in an independently controlled environment with external AI calls disabled. If even the choice of document reveals sensitive information, the task stays inside.

## Who decides?

Our proposal separates the right to govern from the amount of work credited.

- **Members set the rules.** One verified active contributor has one vote. Members elect and remove stewards and auditors, approve budgets and can replace the operator. Funding, compute and contribution scores buy no additional votes.
- **An independent steward safeguards the records.** It administers project rights and contracts, controls recovery and provides continuity when an operator leaves. The operating company maintains software under a limited, revocable mandate.
- **Independent reviewers check the work.** Evidence decides whether a finding holds up. Reviewers can disagree, explain why and appeal to someone outside the original review.
- **The operator can be replaced.** On a change of control, operator access would pause. Members could appoint a successor under the same conditions. If that proves impossible, the steward would follow the agreed retention and deletion rules under independent audit.

Some decisions must stay outside the ballot. Even a unanimous vote must not authorize an exclusive transfer, release the protected database to an AI provider, grant a bulk export or retroactively weaken the terms under which people contributed. A new purpose requires a separate project and fresh permission from the relevant rights holders.

### A rule to test before collecting protected data

For a new paid use or a change in access within those limits, we propose at least 50% turnout, two-thirds approval of valid votes and a 14-day public notice period before implementation. Execution would then require three independent approvals from a panel of five, with at least one member representative, one external auditor and one steward. A conflicted approver must step aside.

These thresholds are open to testing. The prohibition on exclusive control is a condition of the project. We need to put it in the charter, contracts and access controls, and test whether an administrator can bypass it through a software update, a backup or a change of ownership. Publish rule changes and audit findings without exposing protected records.

## How work earns credit

A project starts with someone who needs an answer. Before assigning work, publish the question, allowed sources, acceptance tests, roles, credit weights and any funded budget.

1. **Choose a task.** Use only tools and integrations the provider permits. No shared passwords, pooled accounts or quota resale.
2. **Check independently.** Assign two independent reviewers. Each should record an initial judgment before seeing the other’s conclusion. Compare the source, time period, units and definitions. A well-supported objection or a finding of insufficient evidence can earn credit.
3. **Record the decision.** Give each contributor a receipt showing their role, the rule version, accepted work, reasons for rejection and how to appeal. An assigned independent check counts. An unsolicited duplicate does not.
4. **Pay only from an agreed budget.** A future project could pay for work from a sponsor’s budget or fees for an approved service. Agree in advance on the shares for contributors, reviewers, operations and any funding for future projects. Publish the accounting without exposing private records. A contribution score gives no exclusive rights to the data.

## An invitation

What is sitting unused near you? Who could make use of it, and what keeps the two apart?

If you know both sides of a missed connection, [describe the obstacle in a public issue](https://github.com/Gieoko/GORI/issues/new). Leave out names, private locations and confidential details. A good starting point is one thing you could verify this week and one person who would know whether it helped.

**The first test is whether three people can save a fourth person time. The lasting test is whether the community can replace us.**
