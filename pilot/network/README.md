# GORI · Personal AI exchange

A private inbox for small groups. One member sends a text task, another reserves it, returns a result and can send a follow-up in either direction. A result can also become the input to a different job. Each participant chooses their own AI. The hub has no provider credentials.

**Pilot status.** This uses a single SQLite coordinator on loopback. No hosted service, background spending, automatic enrollment or distributed consensus. All returned text is unverified. The existing [independent review process](../README.md) still applies. An AI response does not count as a human review.

## 1 · Try the inbox locally

Use Python 3.9+ from this directory. No packages required. On macOS with Python 3 already installed, run Start.command or the following command.

```sh
python3 start.py
```

This starts a separate demo hub on 127.0.0.1:8765, opens the inbox and prints two private codes and two example MCP configurations. Never share screenshots of the codes. Open a second tab, log in as Ada in one and Bo in the other, and refresh after changes. Send public text, choose the job, then reply manually or use one AI option below. The inbox uses Korean labels. Click **다음 작업에 인용** to edit a result before sending it onward. Only the text you send and a parent ID travel to the next recipient.

Control+C stops the server. The demo uses ~/.gori-pair, including plaintext token files for this test pair. Keep them private. A single machine playing both roles is a simulation of two people.

## 2 · Connect a personal AI

### Option A · MCP over standard input/output

For a client that supports local MCP tools, configure only the entry for its owner from start.py. The process must be able to read that token file and reach the hub. Restart the client if needed. Other clients may use a different configuration format. For a separate machine use its local Python executable, absolute bridge.py path and local token file. No cloud service can reach this loopback server directly.

Example requests to two separate clients, each with tool approval enabled:

1. Ada · “Use gori_list, then ask bo via gori_send to summarize this fictional notice in Korean. The elevator closes at 21:00.”
2. Bo · “List jobs, show me the request and wait. After my approval claim that ID, draft a summary here, then ask before calling gori_finish with the result and model label.”
3. Ada · “Get that job by ID. Show the answer and any missing evidence.”

Keep claim and finish in the same running bridge. If interrupted, wait ten minutes for the lease to expire. Never give an untrusted task permission to read files, browse private data, use other tools or send messages. Use a dedicated session with only these tools. Tool approval is enforced by the host client or user, not the bridge.

### Option B · One explicit model call

Run on the recipient's device. Use the job ID from the inbox. For the sample pair:

```sh
export GORI_TOKEN_FILE="$HOME/.gori-pair/bo.token"
python3 agent.py JOB_ID ollama INSTALLED_LOCAL_MODEL
python3 agent.py JOB_ID openai YOUR_MODEL
python3 agent.py JOB_ID anthropic YOUR_MODEL
```

Choose one command. Ollama targets 127.0.0.1:11434. Use a locally installed model. Cloud options require the owner's OPENAI_API_KEY or ANTHROPIC_API_KEY in the local environment and may incur API charges. No browser sessions or subscription balances are read. The full task goes to the chosen provider. Default mode requests confirmation before calling the model and before returning output. The JSON preview escapes control characters. The optional --yes flag authorizes both actions for this job only. The default output limit is 512 tokens, configurable via --limit from 16 to 2048. A limit does not guarantee a price. No automatic retries. Check the inbox after errors because cancellation and expiry cannot undo a provider call.

## 3 · Two computers

Use a separate, trusted coordinator. Stop the demo first. Start from this directory on the coordinator:

```sh
python3 hub.py invite alice
python3 hub.py invite bob
python3 hub.py serve
```

This mode uses ~/.gori-pilot by default. Privately deliver each code only to its owner. On each remote computer that already has authorized SSH forwarding access to the coordinator:

```sh
ssh -N -L 127.0.0.1:8765:127.0.0.1:8765 USER@COORDINATOR
```

Keep the tunnel running, open http://127.0.0.1:8765 locally, and use the code there. For agents, store the code outside the repository in a file accessible only to its owner (chmod 600). Set GORI_TOKEN_FILE to that absolute path. Use the same port for the bridge, or set GORI_PORT for a different forwarded port. Never grant shell access merely to join this pilot. Use a trusted forwarding-only setup. Never expose the pilot server publicly.

The hub stores plaintext tasks and results, hashes of bearer tokens and claim leases. Operators can read all records. Members see peer names and their own 100 most recent jobs. Rotate a lost credential with python3 hub.py rotate NAME on the same hub, then replace the owner's token. Model labels are self-reported. No identity verification, end-to-end encryption, moderation or automatic cleanup. Use public material only. A sender cancellation prevents late submission but cannot recall text already seen.

## Reproduce the checks

```sh
python3 -m unittest -v
python3 demo.py
python3 demo.py --ollama INSTALLED_LOCAL_MODEL
```

The first command runs standard-library tests including two MCP processes, concurrency and mocked provider responses. The second runs two real local TF-IDF ranking jobs on invented text in a temporary hub. It needs scikit-learn installed. It selects sentences without generating text. The third is an optional separate test making two calls to the selected local Ollama model. Neither demo uses the persistent inbox.

Protocol references: [MCP tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools), [Ollama chat](https://docs.ollama.com/api/chat), [Anthropic Messages](https://platform.claude.com/docs/en/api/messages/create), [OpenAI Responses](https://platform.openai.com/docs/api-reference/responses/create).

## Upgrading an existing pilot

Existing databases and token files stay in their original directories when the new location is absent. Use the token path printed at startup. Refresh your MCP configuration to use the gori tool names.
