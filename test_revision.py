import json
import subprocess
import sys
import unittest
from pathlib import Path
from revision import planifier

ROOT = Path(__file__).resolve().parent


class RevisionTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'semaine.json').read_text(encoding='utf-8'))

    def test_demo_complete(self):
        run = subprocess.run([sys.executable, ROOT / 'revision.py', ROOT / 'semaine.json'],
                             capture_output=True, text=True, check=True)
        self.assertEqual(run.stdout.splitlines(), [
            '2026-11-26 | Java | 50 min', '2026-11-27 | Java | 25 min',
            '2026-11-28 | Linux | 50 min', 'Non planifié | Linux | 25 min'])

    def test_creneau_supplementaire(self):
        self.data['jours']['2026-11-27'] += 1
        lignes, manque = planifier(self.data)
        self.assertFalse(manque)
        self.assertIn(('2026-11-27', 'Linux', 1), lignes)

    def test_jour_du_controle(self):
        self.data['jours'] = {'2026-11-28': 10}
        self.assertEqual(planifier(self.data)[1], {'Java': 3})

    def test_valeur_negative(self):
        self.data['jours']['2026-11-26'] = -1
        with self.assertRaises(ValueError):
            planifier(self.data)
