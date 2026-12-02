import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "lease-renewal-reply" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "lease-renewal-reply" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_lease_renewal_reply", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'records': 'Current rent 1800. Offered rent 1890. Reply by 2026-03-15.',
 'anchor': 'offered rent',
 'fact': 'reply by 2026-03-15',
 'draft': 'The offered rent is 2000. I can reply by 2026-03-15.'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("number" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
