import sqlite3
import tempfile
import unittest
from pathlib import Path
import database as db
import setup_db


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old_db_path = db.DB_PATH
        self.old_setup_path = setup_db.DB_PATH
        db.DB_PATH = str(Path(self.tmp.name) / "test.db")
        setup_db.DB_PATH = db.DB_PATH
        self.assertTrue(setup_db.setup_database())

    def tearDown(self):
        db.DB_PATH = self.old_db_path
        setup_db.DB_PATH = self.old_setup_path

    def test_schema_and_demo_records(self):
        with db.connect() as conn:
            tables = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
            self.assertEqual(len(tables), 9)
            self.assertEqual(conn.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            self.assertEqual(conn.execute("PRAGMA foreign_key_check").fetchall(), [])
        self.assertEqual(len(db.get_all_vehicles()), 3)
        self.assertEqual(len(db.get_all_maintenance()), 3)

    def test_setup_preserves_existing_records(self):
        db.add_owner(99, "Test Owner", "Test Address")
        self.assertFalse(setup_db.setup_database())
        self.assertTrue(any(row[0] == 99 for row in db.get_all_owners()))
        self.assertEqual(len(db.get_all_owners()), 4)

    def test_owner_and_vehicle_crud(self):
        vin = "TEST0000000000001"
        db.add_owner(99, "Test Owner", "Test Address")
        db.add_owner_phone(99, "202-555-0110")
        db.add_vehicle(vin, "Test", "Model", 2020, "Blue", 99)
        db.update_owner(99, "Updated Owner", "Test Address")
        db.update_vehicle(vin, "Test", "Updated Model", 2021, "Red", 99)
        self.assertEqual(db.search_owners("Updated Owner")[0][0], 99)
        self.assertEqual(db.search_vehicles(vin)[0][2], "Updated Model")
        db.delete_owner(99)
        self.assertEqual(db.search_vehicles(vin), [])
        self.assertEqual(db.get_owner_phones(99), [])

    def test_driver_and_insurance(self):
        vin = "DEMO0000000000001"
        db.add_driver(99, "Test Driver", "TEST-LIC-99")
        db.add_driver_phone(99, "202-555-0111")
        db.authorize_driver(99, vin)
        self.assertIn((99, vin), db.get_authorizations())
        db.add_insurance("TEST-POL-99", "Test Provider", "2026-01-01",
                         "2026-12-31", "Basic", vin)
        self.assertEqual(len(db.search_insurance("TEST-POL-99")), 1)
        db.delete_insurance("TEST-POL-99")
        db.delete_driver(99)
        self.assertNotIn((99, vin), db.get_authorizations())

    def test_maintenance_reports(self):
        vin = "DEMO0000000000001"
        db.add_service_center(99, "Test Center", "Test Address", "202-555-0112")
        db.add_maintenance(vin, 2, "2026-05-10", "Test Service", 50, 66000,
                           "Test note", 99)
        self.assertAlmostEqual(db.total_cost(vin), 99.99)
        self.assertAlmostEqual(db.avg_cost(vin), 49.995)
        self.assertEqual(len(db.get_all_maintenance()), 4)
        db.update_maintenance(vin, 2, "2026-05-10", "Test Service", 70,
                              66000, "Updated note", 99)
        self.assertAlmostEqual(db.total_cost(vin), 119.99)
        self.assertEqual(len(db.search_maintenance("Updated note")), 1)
        db.delete_maintenance(vin, 2)
        self.assertEqual(len(db.get_maintenance(vin)), 1)

    def test_invalid_owner_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            db.add_vehicle("TEST0000000000001", "Test", "Model", 2020, "Blue", 999)


if __name__ == "__main__":
    unittest.main()
