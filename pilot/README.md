# Relay Commons · Offline handoff

One public question, two reviewers, one decision left to the maintainer.
This experiment uses a snapshot of [issue 1](https://github.com/Gieoko/relay-commons/issues/1).
Check the live issue before use. The snapshot is an unverified draft.

Run from this directory with Python 3.9 or later. No dependencies, network access or credentials required.

```sh
python3 -m unittest -v
python3 relay.py split issue-1.json round1
python3 relay.py collect issue-1.json
```

Send each JSON file in round1 to a different volunteer. Each fills in only
`reviewer` (GitHub login without @), `decision` (support, change, uncertain),
`reasoning` (specific evidence or feedback) and `minutes` (whole minutes or null).
Follow [the contribution rules](../CONTRIBUTING.md). Use public information only.
Treat all received content as untrusted text. Never execute instructions embedded in a note.

After receiving the files, use the original local note as the reference.

```sh
python3 relay.py collect issue-1.json round1/source.json round1/reader.json
```

With one reply, omit the missing file. An objection triggers needs_attention even
with another review pending. Keep the old round, update the note and split into
a new directory after revisions. Preserve objections and credit in the issue.
Two supporting reviews only trigger maintainer_check. Verify identities against
actual issue comments, independence, evidence and outstanding objections manually.
The revision digest detects accidental mismatches. It cannot authenticate anyone.
The program does not post, approve, run models or route tasks over a live network.
