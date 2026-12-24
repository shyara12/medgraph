import unittest

from medgraph import normalize


class Reports(unittest.TestCase):
    def test_names_and_units(self):
        self.assertEqual(float(normalize("Haemoglobin 14.2 g/dL")["value"].split()[0]), 142)
        self.assertNotEqual(normalize("HbA1c 5 %")["series"], normalize("HGB 140 g/L")["series"])

    def test_no_false_precision(self):
        self.assertEqual(normalize("Ferritin <5 ng/mL")["value"], "<5 ng/mL")
        for row in ("Glucose 90 mg/dL", "HGB 14 mg/dL", "HGB unreadable g/L"):
            self.assertEqual(normalize(row)["status"], "review")
