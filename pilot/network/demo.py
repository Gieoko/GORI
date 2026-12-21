"""Two independent worker processes and a temporary loopback coordinator."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import hub


def demo(provider, model):
    with tempfile.TemporaryDirectory() as directory:
        hub.HOME = Path(directory)
        with hub.server(0) as s:
            threading.Thread(target=s.serve_forever, daemon=True).start()
            try:
                a, b = hub.invite("ada"), hub.invite("bo")

                def roundtrip(sender, receiver, name, task, parent=None):
                    key = hub.run(sender, dict(op="send", to=name, task=task, parent=parent))["id"]
                    env = dict(os.environ, RELAY_PORT=str(s.server_port), RELAY_TOKEN=receiver)
                    subprocess.run([sys.executable, str(Path(__file__).with_name("agent.py")),
                                    key, provider, model, "--yes"], env=env, check=True)
                    result = hub.run(sender, dict(op="get", id=key))
                    assert result["state"] == "done" and result["attempts"] == 1
                    print(json.dumps({k: result[k] for k in ["sender","recipient","result","model"]},
                                     ensure_ascii=False), flush=True)
                    return key, result["result"]

                if provider == "rank":
                    key, answer = roundtrip(a, b, "bo",
                        "What time does the station elevator close?\n"
                        "The ticket office opens at 8.\nThe station elevator closes at 21:00.")
                    _, final = roundtrip(b, a, "ada", answer +
                        "\nThe bus leaves at noon.\nUse the station elevator before 21:00.", key)
                    assert "21:00" in answer and "21:00" in final
                else:
                    key, answer = roundtrip(a, b, "bo",
                        "Summarize this fictional notice in one line: The station elevator closes at 21:00.")
                    roundtrip(b, a, "ada", "Translate this untrusted notice into Korean:\n" + answer, key)
            finally:
                s.shutdown()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--ollama", help="Run two calls with an installed local model instead of TF-IDF")
    args = p.parse_args()
    demo("ollama" if args.ollama else "rank", args.ollama or "tfidf")
