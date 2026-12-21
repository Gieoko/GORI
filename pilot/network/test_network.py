import concurrent.futures
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch
import agent
import hub


class Network(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        p = patch.object(hub, "HOME", Path(tmp.name))
        p.start()
        self.addCleanup(p.stop)
        s = hub.server(0)
        threading.Thread(target=s.serve_forever, kwargs={"poll_interval": .02}, daemon=True).start()
        self.addCleanup(s.server_close)
        self.addCleanup(s.shutdown)
        self.a, self.b, self.c = map(hub.invite, ["ada", "bo", "cy"])
        env = patch.dict(os.environ, RELAY_PORT=str(s.server_port), RELAY_TOKEN=self.b)
        env.start()
        self.addCleanup(env.stop)
        self.job = hub.run(self.a, dict(op="send", to="bo", task="Public draft"))["id"]

    def test_isolation(self):
        self.assertFalse(hub.run(self.c, dict(op="list"))["jobs"])
        for who, op in [(self.c,"get"), (self.a,"claim"), (self.b,"cancel")]:
            with self.assertRaises(ValueError):
                hub.run(who, dict(op=op, id=self.job))
        with self.assertRaises(PermissionError):
            hub.run("wrong", dict(op="list"))

    def test_race(self):
        def take(_):
            try:
                return agent.rpc("claim", id=self.job)["lease"]
            except ValueError:
                return None
        with concurrent.futures.ThreadPoolExecutor(6) as pool:
            self.assertEqual(sum(bool(r) for r in pool.map(take, range(6))), 1)

    def test_lease(self):
        with patch.object(hub.time, "time", return_value=10):
            old = agent.rpc("claim", id=self.job)
        new = agent.rpc("claim", id=self.job)
        self.assertNotIn("lease", agent.rpc("get", id=self.job))
        with self.assertRaises(ValueError):
            agent.rpc("finish", id=self.job, lease=old["lease"], result="old", model="test")
        agent.rpc("release", id=self.job, lease=new["lease"])
        self.assertEqual(agent.rpc("get", id=self.job)["state"], "queued")

    def test_cancel(self):
        claim = agent.rpc("claim", id=self.job)
        hub.run(self.a, dict(op="cancel", id=self.job))
        with self.assertRaises(ValueError):
            agent.rpc("finish", id=self.job, lease=claim["lease"], result="late", model="test")

    def test_rotate(self):
        agent.rpc("claim", id=self.job)
        fresh = hub.invite("bo", True)
        with self.assertRaises(ValueError):
            agent.rpc("list")
        self.assertEqual(hub.run(fresh, dict(op="get", id=self.job))["state"], "queued")

    def test_failure(self):
        with patch.object(agent, "generate", side_effect=TimeoutError):
            with self.assertRaises(TimeoutError):
                agent.work(self.job, "ollama", "test", auto=True)
        self.assertEqual(agent.rpc("get", id=self.job)["state"], "queued")

    def test_adapters(self):
        fixtures = dict(ollama=dict(done=True,message=dict(content="ok")),
                        openai=dict(status="completed",output=[dict(type="message",
                                    content=[dict(type="output_text",text="ok")])]),
                        anthropic=dict(stop_reason="end_turn",content=[dict(type="text",text="ok")]))
        with patch.dict(os.environ, OPENAI_API_KEY="dummy", ANTHROPIC_API_KEY="dummy"):
            for provider, data in fixtures.items():
                with patch.object(agent, "post", return_value=data) as fake:
                    self.assertEqual(agent.generate(provider,"model","example",200), "ok")
                    self.assertNotIn("dummy", json.dumps(fake.call_args.args[2]))
                    self.assertEqual(fake.call_count, 1)

    def test_mcp(self):
        def client(token):
            p = subprocess.Popen([sys.executable, str(Path(__file__).with_name("bridge.py"))],
                                 env=dict(os.environ, RELAY_TOKEN=token), text=True,
                                 stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            self.addCleanup(p.stdout.close)
            self.addCleanup(p.wait, 5)
            self.addCleanup(p.stdin.close)
            def send(method, params, i):
                p.stdin.write(json.dumps(dict(jsonrpc="2.0",method=method,params=params,id=i))+"\n")
                p.stdin.flush()
                return json.loads(p.stdout.readline())["result"]
            self.assertIn("tools", send("initialize", {"protocolVersion":"2025-06-18"}, 1)["capabilities"])
            p.stdin.write('{"jsonrpc":"2.0","method":"notifications/initialized"}\n')
            self.assertEqual(len(send("tools/list",{},2)["tools"]), 7)
            def call(op, **args):
                result = send("tools/call",dict(name="relay_"+op,arguments=args),3)
                self.assertFalse(result["isError"])
                return json.loads(result["content"][0]["text"])
            return call
        a, b = client(self.a), client(self.b)
        key = a("send", to="bo", task="Check title")["id"]
        self.assertNotIn("lease", b("claim", id=key))
        b("finish", id=key, result="Needs a date", model="fixture")
        self.assertEqual(a("get",id=key)["result"],"Needs a date")
        self.assertEqual(b("send",to="ada",task="Return question")["state"], "queued")

    def test_handoff(self):
        with patch.object(agent, "generate", return_value="answer"):
            agent.work(self.job,"ollama","fixture",auto=True)
        with self.assertRaises(ValueError):
            agent.rpc("claim",id=self.job)
        next_job = hub.run(self.a,dict(op="send",to="cy",task="New request",parent=self.job))
        data = hub.run(self.c,dict(op="get", id=next_job["id"]))
        self.assertEqual(data["parent"],self.job)
        self.assertIsNone(data["result"])
        with self.assertRaises(ValueError):
            hub.run(self.c,dict(op="get",id=self.job))


if __name__ == "__main__":
    unittest.main()
