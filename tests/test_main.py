import sqlite3,unittest
from main import init_db,add_reading,usage_rows
class WatermeterTests(unittest.TestCase):
 def setUp(self): self.db=sqlite3.connect(":memory:"); init_db(self.db)
 def test_usage_between_readings(self):
  add_reading(self.db,100,"2026-01-01"); add_reading(self.db,103.25,"2026-01-02")
  self.assertEqual(usage_rows(self.db)[0]["usage"],3.25)
 def test_rejects_decreasing_total(self):
  add_reading(self.db,10,"2026-01-01")
  with self.assertRaises(ValueError): add_reading(self.db,9,"2026-01-02")
 def test_rejects_non_increasing_date(self):
  add_reading(self.db,10,"2026-01-02")
  with self.assertRaises(ValueError): add_reading(self.db,11,"2026-01-02")
if __name__=="__main__": unittest.main()
