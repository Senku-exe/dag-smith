import unittest
from dag_smith.core import plan_dag, to_mermaid

class TestDagSmith(unittest.TestCase):
    def test_critical_path_and_waves(self):
        tasks = [
            {"id": "A", "duration": 2, "deps": []},
            {"id": "B", "duration": 5, "deps": ["A"]},
            {"id": "C", "duration": 2, "deps": ["A"]},
            {"id": "D", "duration": 1, "deps": ["B", "C"]},
        ]
        p = plan_dag(tasks)
        self.assertEqual(p["makespan"], 8.0)
        self.assertEqual(p["critical_path"], ["A", "B", "D"])
        self.assertEqual(p["waves"], [["A"], ["B", "C"], ["D"]])
        self.assertIn("flowchart LR", to_mermaid(tasks, p))

    def test_cycle_rejected(self):
        with self.assertRaises(ValueError):
            plan_dag([{"id": "A", "deps": ["B"]}, {"id": "B", "deps": ["A"]}])
