from io import StringIO
from unittest import TestCase

from reconcile import changes, snapshot, FIELDS


def make(*rows):
    return snapshot(StringIO(",".join(FIELDS) + "\n" + "\n".join(rows)))


class Reconciliation(TestCase):
    row = "trial-a,alpha,outcome,day-8,2,17,table-a"
    other = "trial-b,alpha,outcome,day-8,0,22,table-b"

    def test_order(self):
        self.assertFalse(list(changes(make(self.row, self.other), make(self.other, self.row))))

    def test_events(self):
        after = self.row.replace(",2,", ",3,")
        self.assertEqual(list(changes(make(self.row), make(after))), [("events", 2, 2)])

    def test_multiple(self):
        after = self.row.replace("17,table-a", "18,table-c")
        self.assertEqual([x[0] for x in changes(make(self.row), make(after))],
                         ["total", "source_locator"])

    def test_added_and_removed(self):
        self.assertEqual(list(changes(make(self.row), make(self.other))),
                         [("removed", 2, None), ("added", None, 2)])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            make(self.row, self.row.upper())

    def test_invalid_counts(self):
        for value in ["3,0", "9,1", "2.2,17", "-1,4", "NaN,14"]:
            with self.assertRaises(ValueError):
                make(self.row.replace("2,17", value))

    def test_blank_source(self):
        with self.assertRaises(ValueError):
            make(self.row.replace("table-a", ""))

    def test_empty(self):
        with self.assertRaises(ValueError):
            make()
