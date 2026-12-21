# GORI

**No one may monopolize the data we build together. That includes us, the founders of GORI.**

GORI is an experiment in using spare computing capacity and human judgment to answer questions that are too large for any one person to keep checking. We want the people who do the work to decide how the resulting knowledge is used.

[Founding principle](#the-founding-principle) · [Governance proposal](#who-decides) · [Join the first experiment](#phase-1-ten-verified-notes) · [How to contribute](CONTRIBUTING.md)

## The founding principle

Imagine that ten years from now, thousands of people have built a record of which flood warnings reached which communities. Some contributed computing time. Others found missing reports, translated notices or challenged conclusions that looked convincing and were wrong.

Then someone offers to buy GORI.

**What would they get?** They might acquire a company that maintains the software. Buying that company must give them no right to take the community’s database, decide who can use it or turn yesterday’s contributions into training data.

The same limit applies to the people who wrote the first line of code. We must be replaceable. If members cannot dismiss us and keep the project running under the same protections, we have failed.

This is a founding commitment and a design requirement. Today’s pilot has a maintainer. The independent institutions and technical safeguards described below still need to be built and tested.

## What we want to build

A warning sent is easy to count. A warning received is harder to establish.

Suppose a district lists three villages in a flood bulletin. Two villages acknowledge receipt. The third has no entry. One contributor’s agent could locate the bulletin in a public archive. Another could match replies across languages. A reviewer could catch a village that changed its name. The useful result might be a single question for the local team to investigate.

An absent reply does not prove that a warning failed. A village’s reply cannot establish that every household heard it. A useful record preserves both limits, the sources behind them and a way to correct mistakes.

Now imagine repeating that work across regions and years, through revisions, changes of government and gaps in funding. Each person can choose a small part. Together they could maintain a record that outlasts any one operator.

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

1. **Choose a task.** Contributors control their own devices, time and spending. They can stop. No shared passwords, pooled accounts or quota resale. Use only tools and integrations the provider permits. A human reviewer can participate without an AI subscription.
2. **Check independently.** Assign a second reviewer before either sees the other’s conclusion. Compare the source, time period, units and definitions. A well-supported objection or a finding of insufficient evidence can earn credit.
3. **Record the decision.** Give each contributor a receipt showing their role, the rule version, accepted work, reasons for rejection and how to appeal. An assigned independent check counts. An unsolicited duplicate does not.
4. **Pay only from an agreed budget.** A future project could split a funded task between evidence collection and independent review. The pilot offers no money, tokens, equity or claim on future revenue. No contribution score gives its holder exclusive rights to the data.

A usage limit is a poor measure of value. One correction can make a thousand model calls unnecessary. If a smaller method produces an equally reliable answer, use it.

## Phase 1. Ten verified notes

**Today, GORI is a maintainer-led GitHub experiment.** People submit and review notes here. The repository does not connect to personal AI accounts, dispatch work automatically or operate a decentralized network.

A separate owner-only web demo uses public reports to illustrate review tasks. Its optional ChatGPT workflow is limited to that public material. Keep protected records, private prompts, account credentials and confidential documents out of both pilots.

Our first question is whether three people can produce an answer that saves a fourth person from starting over.

We'll start with changes to AI tools that affect people's time, costs or ability to finish a task. Each note should answer one real question in plain English, cite a primary source and make its limits clear.

**[Issue #1 · What resumes after a Claude Code usage reset?](https://github.com/Gieoko/GORI/issues/1)**

One person drafts. A second checks the evidence. A third asks whether someone can safely act on the answer. We keep the corrections.

For each note, we want to record the time spent drafting and reviewing, errors caught, and examples of someone using the result. Where possible, we'll compare that effort with one person answering the same question directly. Ten accepted notes are enough for a first retrospective, even if the conclusion is that coordinating the work cost more than it saved.

The maintainer makes the final editorial decision after two independent reviews. Anyone can challenge a decision in the issue or propose a rule change in a pull request.

## What would justify the next steps?

| Proposed phase | Experiment | Evidence we would need |
| --- | --- | --- |
| 2 · Community projects | Work with an outside maintainer on a backlog they choose. | The maintainer uses the results and can identify time saved or mistakes caught. |
| 3 · Personal agents | Let volunteers delegate a narrow task through supported tools with explicit limits. | Volunteers can stop runs, protect their own usage and audit the cost and output. |
| 4 · Independent networks | Let two communities exchange public tasks and permitted findings under separate governance. | Members can change operators without losing the project or disclosing its protected records. |

These are proposed experiments. If verification takes more effort than doing the work directly, we should publish that finding and change the design.

## An invitation

If you have five minutes, read the first issue and tell us where the explanation could be wrong.

If you maintain something people depend on, tell us about a small task that keeps slipping to the bottom of your list. Tell us who would benefit and how a stranger could check the result.

If you build AI tools, help us design a way for an agent to accept a small, verifiable task without giving anyone else control of its owner's account.

**The first test is whether three people can save a fourth person time. The lasting test is whether the community can replace us.**
