"""Private, loopback-only task broker for small, trusted groups."""
import argparse
import hashlib
import json
import os
import re
import secrets
import sqlite3
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

def data_dir(kind):
    current = Path.home() / (".gori-" + kind)
    legacy = Path.home() / (".relay-" + kind)
    return legacy if not current.exists() and (legacy / "hub.sqlite3").is_file() else current


HOME = Path(os.getenv("GORI_HOME") or os.getenv("RELAY_HOME") or data_dir("pilot"))
LIMIT = 12000
LEASE = 600


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def field(d, key, size=LIMIT):
    v = d.get(key)
    require(isinstance(v, str) and 0 < len(v.strip()) and len(v) <= size, "invalid " + key)
    return v.strip()


def digest(token):
    return hashlib.sha256(token.encode()).hexdigest()


def connect():
    HOME.mkdir(mode=0o700, parents=True, exist_ok=True)
    db = sqlite3.connect(HOME / "hub.sqlite3", timeout=5)
    db.row_factory = sqlite3.Row
    return db


def setup():
    with connect() as db:
        db.executescript("""
          CREATE TABLE IF NOT EXISTS members(name TEXT PRIMARY KEY, token TEXT UNIQUE);
          CREATE TABLE IF NOT EXISTS jobs(
            id TEXT PRIMARY KEY, sender TEXT, recipient TEXT, task TEXT,
            parent TEXT, created INTEGER, state TEXT, lease TEXT, until INTEGER,
            result TEXT, model TEXT, attempts INTEGER DEFAULT 0);
          CREATE INDEX IF NOT EXISTS inbox ON jobs(recipient,state);
        """)


def invite(name, rotate=False):
    require(re.fullmatch("[a-z][a-z0-9_-]{0,31}", name), "use a lowercase name")
    token = secrets.token_urlsafe(32)
    with connect() as db:
        if rotate:
            require(db.execute("UPDATE members SET token=? WHERE name=?",
                               (digest(token), name)).rowcount, "unknown member")
            db.execute("""UPDATE jobs SET state='queued',lease=NULL,until=NULL
                          WHERE recipient=? AND state='claimed'""", (name,))
        else:
            db.execute("INSERT INTO members VALUES(?,?)", (name, digest(token)))
    return token


def run(token, d):
    require(isinstance(d, dict), "expected JSON object")
    db = connect()
    try:
        with db:
            db.execute("BEGIN IMMEDIATE")
            who = db.execute("SELECT name FROM members WHERE token=?", (digest(token),)).fetchone()
            if not who:
                raise PermissionError("invalid access token")
            return dispatch(db, who[0], d, int(time.time()))
    finally:
        db.close()


def dispatch(db, me, d, now):
    op = field(d, "op", 20)
    db.execute("""UPDATE jobs SET state='queued',lease=NULL,until=NULL
                  WHERE state='claimed' AND until<=?""", (now,))
    if op == "list":
        rows = db.execute("""SELECT id,sender,recipient,substr(task,1,120) preview,parent,
                      state,created,until,attempts FROM jobs WHERE sender=? OR recipient=?
                      ORDER BY rowid DESC LIMIT 100""", (me, me))
        return dict(me=me, peers=[r[0] for r in db.execute("SELECT name FROM members WHERE name!=?", (me,))],
                    jobs=list(map(dict, rows)))
    if op == "send":
        to = field(d, "to", 32)
        require(to != me and db.execute("SELECT 1 FROM members WHERE name=?", (to,)).fetchone(),
                "choose another registered member")
        parent = d.get("parent")
        if parent is not None:
            require(db.execute("""SELECT 1 FROM jobs WHERE id=? AND state='done'
                    AND (sender=? OR recipient=?)""", (field(d, "parent", 32), me, me)).fetchone(),
                    "invalid parent")
        key = secrets.token_hex(12)
        db.execute("""INSERT INTO jobs(id,sender,recipient,task,parent,created,state)
                      VALUES(?,?,?,?,?,?,'queued')""", (key, me, to, field(d, "task"), parent, now))
        return dict(id=key, state="queued")
    key = field(d, "id", 32)
    row = db.execute("SELECT * FROM jobs WHERE id=? AND (sender=? OR recipient=?)",
                     (key, me, me)).fetchone()
    require(row, "job unavailable")
    if op == "get":
        return {k: row[k] for k in row.keys() if k != "lease"}
    if op == "cancel":
        require(row["sender"] == me and row["state"] in ("queued", "claimed"), "cannot cancel")
        state = "cancelled"
    else:
        require(row["recipient"] == me, "recipient only")
        if op == "claim":
            require(row["state"] == "queued", "not queued")
            lease = secrets.token_urlsafe(24)
            db.execute("""UPDATE jobs SET state='claimed',lease=?,until=?,attempts=attempts+1
                          WHERE id=?""", (digest(lease), now+LEASE, key))
            return dict(id=key, sender=row["sender"], task=row["task"], lease=lease, until=now+LEASE)
        require(row["state"] == "claimed" and row["lease"] == digest(field(d, "lease", 64)),
                "expired or incorrect lease")
        if op == "finish":
            db.execute("UPDATE jobs SET result=?,model=? WHERE id=?",
                       (field(d, "result"), field(d, "model", 120), key))
            state = "done"
        else:
            require(op == "release", "unknown operation")
            state = "queued"
    db.execute("UPDATE jobs SET state=?,lease=NULL,until=NULL WHERE id=?", (state, key))
    return dict(id=key, state=state)


class Handler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(12)

    def log_message(self, *args):
        pass

    def respond(self, status, data, mime="application/json"):
        body = data if isinstance(data, bytes) else json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def allowed(self):
        host = self.headers.get("Host")
        return (bool(re.fullmatch(r"(127\.0\.0\.1|localhost):[0-9]{1,5}", host or "")) and
                self.headers.get("Origin", "http://" + host) == "http://" + host)

    def do_GET(self):
        files = {"/": ("index.html", "text/html"), "/ui.js": ("ui.js", "text/javascript"),
                 "/ui.css": ("ui.css", "text/css")}
        if not self.allowed() or self.path not in files:
            return self.respond(404, {})
        name, mime = files[self.path]
        self.respond(200, Path(__file__).with_name(name).read_bytes(), mime)

    def do_POST(self):
        if not self.allowed() or self.path != "/exchange":
            return self.respond(403, {"error": "forbidden"})
        try:
            auth = self.headers.get("Authorization", "")
            if not auth.startswith("Bearer "):
                raise PermissionError
            length = int(self.headers.get("Content-Length", "0"))
            require(0 < length <= 180000 and self.headers.get_content_type() == "application/json",
                    "expected bounded JSON")
            self.respond(200, run(auth[7:], json.loads(self.rfile.read(length))))
        except PermissionError:
            self.respond(401, {"error": "invalid access token"})
        except (ValueError, RecursionError) as e:
            self.respond(400, {"error": str(e)[:160]})
        except sqlite3.Error:
            self.respond(503, {"error": "database unavailable"})


def server(port):
    setup()
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


if __name__ == "__main__":
    os.umask(0o077)
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=["serve", "invite", "rotate"])
    p.add_argument("name", nargs="?")
    p.add_argument("--port", type=int, default=8765)
    a = p.parse_args()
    setup()
    if a.action == "serve":
        with server(a.port) as s:
            print("http://127.0.0.1:%d" % s.server_port, flush=True)
            try:
                s.serve_forever()
            except KeyboardInterrupt:
                pass
    else:
        try:
            print(invite(a.name or "", a.action == "rotate"))
        except (ValueError, sqlite3.IntegrityError) as e:
            p.error(str(e))
