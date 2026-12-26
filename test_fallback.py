"""Mocked provider and budget tests. Never contact paid APIs."""
import os
os.environ["DRONE_MODE"] = "demo"

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock
import llm_provider as provider


class ProviderTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        for name, value in (
            ("USAGE_DB", Path(tmp.name) / "usage.db"),
            ("CLAUDE_MAX_REQUESTS", 2),
        ):
            p = patch.object(provider, name, value)
            p.start()
            self.addCleanup(p.stop)

    def test_atomic_request_limit(self):
        self.assertTrue(provider.reserve_claude_request())
        self.assertTrue(provider.reserve_claude_request())
        self.assertFalse(provider.reserve_claude_request())
        self.assertEqual(provider.get_claude_usage(), 2)

    def test_mocked_fallback(self):
        model = Mock()
        model.invoke.return_value = "mock response"
        with patch.object(provider, "ENABLE_CLAUDE_FALLBACK", True), patch(
            "llm_provider.get_gemini", side_effect=RuntimeError("429 quota")
        ), patch("llm_provider.get_claude", return_value=model):
            self.assertEqual(provider.invoke_llm("test"), "mock response")
            self.assertEqual(provider.get_claude_usage(), 1)

    def test_disabled_fallback(self):
        with patch.object(provider, "ENABLE_CLAUDE_FALLBACK", False), patch(
            "llm_provider.get_gemini", side_effect=RuntimeError("429 quota")
        ), patch("llm_provider.get_claude") as model:
            with self.assertRaises(RuntimeError):
                provider.invoke_llm("test")
            model.assert_not_called()
            self.assertEqual(provider.get_claude_usage(), 0)

    def test_wrong_key_does_not_trigger_fallback(self):
        self.assertFalse(provider.should_fallback(RuntimeError("401 invalid API key")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
