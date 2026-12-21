"""Create a local pair once, generate MCP configuration and start the private inbox."""
import json
import os
import sys
import webbrowser
from pathlib import Path
import hub


def config(path):
    return {"mcpServers": {"relay": {
        "command": sys.executable,
        "args": [str(Path(__file__).resolve().with_name("bridge.py"))],
        "env": {"RELAY_TOKEN_FILE": str(path.resolve())}
    }}}


def create_pair():
    for name in ("ada", "bo"):
        path = hub.HOME / (name + ".token")
        if not path.exists():
            with hub.connect() as db:
                if db.execute("SELECT 1 FROM members WHERE name=?", (name,)).fetchone():
                    raise SystemExit("Member already exists. Use hub.py rotate only if you own this hub.")
            with path.open("x") as f:
                f.write(hub.invite(name))
        access = path.read_text().strip()
        if hub.run(access, {"op":"list"})["me"] != name:
            raise SystemExit("Wrong token file")
        print(name, "· 참여 코드", access)
        print("MCP", json.dumps(config(path), ensure_ascii=False))


if __name__ == "__main__":
    os.umask(0o077)
    hub.HOME = Path.home() / ".relay-pair"
    with hub.server(8765) as server:
        create_pair()
        print("http://127.0.0.1:8765 · 각자 다른 참여 코드로 접속하세요. 코드를 공개하지 마세요.")
        print("종료하려면 Control+C")
        webbrowser.open("http://127.0.0.1:8765")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
