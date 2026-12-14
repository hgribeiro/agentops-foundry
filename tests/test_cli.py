import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import yaml


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "agents" / "squad-tech-lead" / "agent.yaml"


class ProviderHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers["Content-Length"])
        self.server.calls.append(
            {
                "path": self.path,
                "authorization": self.headers.get("Authorization"),
                "body": json.loads(self.rfile.read(length)),
            }
        )
        encoded = json.dumps(self.server.response).encode("utf-8")
        self.send_response(self.server.status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def log_message(self, format, *args):
        pass


class CliIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), ProviderHandler)
        self.server.calls = []
        self.server.status = 200
        self.server.response = {"choices": [{"message": {"content": "Resposta do provedor"}}]}
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.addCleanup(self.stop_server)

        self.definition = yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))
        self.definition["model"]["base_url"] = f"http://127.0.0.1:{self.server.server_port}/v1"
        self.definition["model"]["api_key_env"] = "FOUNDRY_TEST_KEY"
        self.definition["model"]["name"] = "test-model"
        self.agent_path = Path(self.temp.name) / "agent.yaml"

    def stop_server(self):
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()

    def write_agent(self):
        self.agent_path.write_text(
            yaml.safe_dump(self.definition, allow_unicode=True, sort_keys=False), encoding="utf-8"
        )

    def invoke(self, *args, key="test-secret", stdin=None):
        env = os.environ.copy()
        env.pop("FOUNDRY_TEST_KEY", None)
        if key is not None:
            env["FOUNDRY_TEST_KEY"] = key
        return subprocess.run(
            [sys.executable, "-m", "agent_foundry", "run", str(self.agent_path), *args],
            cwd=ROOT,
            env=env,
            input=stdin,
            capture_output=True,
            text=True,
            timeout=10,
        )

    def test_example_yaml_reaches_provider_and_prints_its_response(self):
        self.write_agent()
        result = self.invoke("--input", "Quero cancelar um pedido.")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "Resposta do provedor")
        self.assertEqual(result.stderr, "")
        self.assertEqual(len(self.server.calls), 1)
        call = self.server.calls[0]
        self.assertEqual(call["path"], "/v1/chat/completions")
        self.assertEqual(call["authorization"], "Bearer test-secret")
        self.assertEqual(call["body"]["model"], "test-model")
        self.assertEqual(call["body"]["temperature"], 0.2)
        self.assertEqual(call["body"]["messages"][0], {
            "role": "system", "content": self.definition["instructions"].strip()
        })
        self.assertEqual(call["body"]["messages"][1], {
            "role": "user", "content": "Quero cancelar um pedido."
        })

    def test_keyless_provider_can_receive_a_task_from_stdin(self):
        self.definition["model"]["api_key_env"] = None
        self.write_agent()
        result = self.invoke("--input-file", "-", key=None, stdin="História recebida por stdin")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIsNone(self.server.calls[0]["authorization"])
        self.assertEqual(self.server.calls[0]["body"]["messages"][1]["content"], "História recebida por stdin")

    def test_task_can_be_read_from_a_utf8_file(self):
        self.write_agent()
        task_path = Path(self.temp.name) / "historia.txt"
        task_path.write_text("História com acentuação", encoding="utf-8")
        result = self.invoke("--input-file", str(task_path))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.server.calls[0]["body"]["messages"][1]["content"], "História com acentuação")

    def test_missing_key_fails_without_contacting_provider(self):
        self.write_agent()
        result = self.invoke("--input", "Uma história", key=None)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("FOUNDRY_TEST_KEY", result.stderr)
        self.assertEqual(self.server.calls, [])

    def test_unknown_field_is_rejected_instead_of_ignored(self):
        self.definition["model"]["tools"] = ["write_file"]
        self.write_agent()
        result = self.invoke("--input", "Uma história")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("tools", result.stderr)
        self.assertEqual(self.server.calls, [])

    def test_invalid_url_is_reported_without_traceback(self):
        self.definition["model"]["base_url"] = "http://[bad-ipv6"
        self.write_agent()
        result = self.invoke("--input", "Uma história")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("model.base_url", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(self.server.calls, [])

    def test_empty_task_fails_without_contacting_provider(self):
        self.write_agent()
        result = self.invoke("--input", "   ")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("não pode estar vazia", result.stderr)
        self.assertEqual(self.server.calls, [])

    def test_provider_error_is_reported_without_exposing_response_or_key(self):
        self.server.status = 429
        self.server.response = {"error": "test-secret and sensitive input"}
        self.write_agent()
        result = self.invoke("--input", "Uma história")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("HTTP 429", result.stderr)
        self.assertNotIn("test-secret", result.stderr)
        self.assertNotIn("sensitive input", result.stderr)

    def test_invalid_provider_response_is_an_error(self):
        self.server.response = {"choices": []}
        self.write_agent()
        result = self.invoke("--input", "Uma história")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("formato esperado", result.stderr)


if __name__ == "__main__":
    unittest.main()
