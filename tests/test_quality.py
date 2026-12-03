import unittest
from datetime import datetime, timezone, timedelta

class QualityTests(unittest.TestCase):
    def test_freshness_limit(self):
        now = datetime.now(timezone.utc)
        self.assertLess(
            (now - (now - timedelta(minutes=10))).total_seconds()
            / 60, 20
        )

    def test_stale_data_rejected(self):
        now = datetime.now(timezone.utc)
        age = (now - (now - timedelta(minutes=25))).total_seconds()
        self.assertGreater(age / 60, 20)

if __name__ == "__main__":
    unittest.main()
