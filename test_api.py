"""Offline regression tests; no provider credentials or network calls are used."""
import os
os.environ["DRONE_MODE"] = "demo"

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import agent
import database
import detector
from simulator import generate_frames


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db_patch = patch.object(database, "DATABASE_NAME", str(Path(self.tmp.name) / "mission.db"))
        self.db_patch.start()
        self.addCleanup(self.db_patch.stop)
        database.initialize_database()

    def run_mission(self):
        with patch("detector.get_gemini", side_effect=AssertionError("No API calls allowed")), patch(
            "agent.invoke_llm", side_effect=AssertionError("No API calls allowed")
        ):
            return list(agent.run_monitoring())

    def test_full_simulation_and_statistics(self):
        self.assertEqual(len(self.run_mission()), 34)
        self.assertEqual(agent.get_statistics(), dict(total_frames=34, successful_frames=34,
            failed_frames=0, object_observations=26, total_alerts=6, vehicle_entries=4, critical_alerts=1))
        self.assertTrue(all(f["analysis_source"] == "demo_fixture_v1" for f in database.get_all_frames()))

    def test_alerts_and_order(self):
        self.run_mission()
        alerts = database.get_all_alerts()
        self.assertEqual({a["alert_type"] for a in alerts}, {"NIGHT_ACTIVITY", "LOITERING",
            "RESTRICTED_AREA", "SMOKE_DETECTED", "FIRE_DETECTED", "LOW_BATTERY"})
        self.assertEqual(sum(a["alert_type"] == "SMOKE_DETECTED" for a in alerts), 1)

    def test_cache_and_repeat(self):
        self.run_mission()
        with patch("agent.analyse_frame", side_effect=AssertionError("Should reuse cached results")):
            self.assertEqual(len(list(agent.run_monitoring())), 34)
        self.assertEqual(agent.get_statistics()["vehicle_entries"], 4)
        self.assertEqual(agent.get_statistics()["total_alerts"], 6)

    def test_force_refresh(self):
        self.run_mission()
        with patch("agent.analyse_frame", wraps=detector.analyse_frame) as analyse:
            list(agent.run_monitoring(force_refresh=True))
            self.assertEqual(analyse.call_count, 34)

    def test_interrupted_run_preserves_mission(self):
        self.run_mission()
        run = agent.run_monitoring(force_refresh=True)
        next(run)
        run.close()
        self.assertEqual(len(database.get_all_frames()), 34)

    def test_transaction_rolls_back(self):
        self.run_mission()
        with self.assertRaises(KeyError):
            database.replace_mission([{"frame_id": 1}], [])
        self.assertEqual(len(database.get_all_frames()), 34)

    def test_searches(self):
        self.run_mission()
        self.assertTrue(database.search_by_object("Ford F150"))
        self.assertFalse(database.search_by_object("not_a_real_fixture"))
        self.assertEqual(len(database.search_by_time("2026-12-16T09:00:00",
            "2026-12-16T09:05:00")), 4)

    def test_database_answers_and_summary(self):
        self.run_mission()
        with patch("agent.invoke_llm", side_effect=AssertionError("No API calls allowed")):
            self.assertIn("2 entry events", agent.ask_agent("How many times did the blue truck enter?"))
            self.assertIn("10%", agent.ask_agent("What was the final battery reading?"))
            self.assertIn("Critical", agent.ask_agent("Were there critical alerts?"))
            self.assertIn("Offline demo report", agent.generate_summary())

    def test_unknown_description_not_fabricated(self):
        frame = generate_frames()[0]
        frame["description"] = "An unrelated scenario."
        result = detector.analyse_frame(frame)
        self.assertEqual(result["analysis_status"], "failed")
        self.assertEqual(result["objects"], [])

    def test_empty_database(self):
        self.assertEqual(agent.get_statistics()["total_frames"], 0)
        self.assertIn("simulation first", agent.ask_agent("What happened?"))
        self.assertIn("No monitoring data", agent.generate_summary())


if __name__ == "__main__":
    unittest.main(verbosity=2)
