import unittest
from src.ai_tavan_radar.engines import (
    tavan_adaylari, tavan_devam
)

class RadarTests(unittest.TestCase):
    def test_ana_yedek_limiti(self):
        stocks = [
            {
                "symbol": f"TEST{i}",
                "change_pct": 5 + i / 10,
                "volume_ratio": 3,
                "close_position": .95
            }
            for i in range(8)
        ]
        result = tavan_adaylari(stocks)
        self.assertLessEqual(len(result["ana"]), 3)
        self.assertLessEqual(len(result["yedek"]), 2)

    def test_devam_modu(self):
        stocks = [{
            "symbol": "TEST",
            "change_pct": 9.5,
            "volume_ratio": 3,
            "close_position": .95,
            "pullback_from_high_pct": .3
        }]
        self.assertEqual(len(tavan_devam(stocks)), 1)

    def test_eksik_veride_aday_yok(self):
        self.assertEqual(
            tavan_adaylari([{"symbol": "TEST"}])["ana"], []
        )

if __name__ == "__main__":
    unittest.main()
