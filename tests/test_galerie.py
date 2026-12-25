import json
import sys
import tempfile
import unittest
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / "werkzeuge"))

import galerie  # noqa: E402


class GalerieTest(unittest.TestCase):
    def test_jeder_stil_hat_eine_karte(self):
        seite = galerie.bauen(WURZEL)
        ordner = [p for p in (WURZEL / "stile").iterdir() if (p / "meta.json").is_file()]
        self.assertEqual(seite.count('<article class="karte"'), len(ordner))
        for stil in ordner:
            self.assertIn(f'src="stile/{stil.name}/beispiel.html"', seite)

    def test_meta_werte_werden_maskiert(self):
        with tempfile.TemporaryDirectory() as tmp:
            wurzel = Path(tmp)
            ordner = wurzel / "stile" / "boese"
            ordner.mkdir(parents=True)
            (wurzel / "kategorien.json").write_text('{"kategorien": ["Modern"]}', encoding="utf-8")
            meta = {
                "name": '"><script>alert(1)</script>',
                "beschreibung": "<img src=x onerror=alert(1)> __KARTEN__",
                "schlagworte": ["a", "b"],
                "kategorien": ["Modern"],
            }
            (ordner / "meta.json").write_text(json.dumps(meta), encoding="utf-8")
            seite = galerie.bauen(wurzel)
        self.assertNotIn("<script>alert", seite)
        self.assertNotIn("<img", seite)
        self.assertEqual(seite.count('<article class="karte"'), 1)


if __name__ == "__main__":
    unittest.main()
