import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import server  # noqa: E402


class FindAnswerTest(unittest.TestCase):
    def setUp(self):
        self.registry = {"00:00:5e:00:53:01": "answers/node-01.toml"}

    def test_known_mac(self):
        payload = {"network_interfaces": [{"mac": "00:00:5E:00:53:01"}]}
        self.assertEqual(
            server.find_answer(self.registry, payload), "answers/node-01.toml"
        )

    def test_unknown_mac(self):
        payload = {"network_interfaces": [{"mac": "00:00:5e:00:53:99"}]}
        self.assertIsNone(server.find_answer(self.registry, payload))

    def test_empty_payload(self):
        self.assertIsNone(server.find_answer(self.registry, {}))


class HttpTest(unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.dirname(os.path.abspath(__file__))
        self.answer_path = os.path.join(self.tmp, "node-01.toml")
        with open(self.answer_path, "w", encoding="utf-8") as fh:
            fh.write("[global]\n")
        registry = {"00:00:5e:00:53:01": "node-01.toml"}
        self.httpd = HTTPServer(("127.0.0.1", 0), server.make_handler(registry, self.tmp))
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.httpd.server_address[1]}/answer"

    def tearDown(self):
        self.httpd.shutdown()
        os.unlink(self.answer_path)

    def post(self, payload):
        req = urllib.request.Request(
            self.url,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        return urllib.request.urlopen(req, timeout=5)

    def test_known_machine_gets_answer(self):
        with self.post({"network_interfaces": [{"mac": "00:00:5e:00:53:01"}]}) as resp:
            self.assertEqual(resp.status, 200)
            self.assertIn(b"[global]", resp.read())

    def test_unknown_machine_gets_404(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.post({"network_interfaces": [{"mac": "00:00:5e:00:53:99"}]})
        self.assertEqual(ctx.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
