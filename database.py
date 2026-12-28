import os
import sys
import sqlite3

DB_NAME = "vehicle_maintenance.db"
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(os.path.abspath(sys.argv[0]))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, DB_NAME)

def connect():
    conn = sqlite3.connect(DB_PATH, timeout=30)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

# ================= OWNER =================
def add_owner(owner_id, name, address):
    conn = connect()
    try:
        conn.execute("INSERT INTO Owner VALUES (?, ?, ?)", (owner_id, name, address))
        conn.commit()
    finally:
        conn.close()

def get_all_owners():
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM Owner").fetchall()
    finally:
        conn.close()
    return data

def update_owner(owner_id, name, address):
    conn = connect()
    try:
        conn.execute("UPDATE Owner SET Name=?, Address=? WHERE OwnerID=?",
                     (name, address, owner_id))
        conn.commit()
    finally:
        conn.close()

def delete_owner(owner_id):
    conn = connect()
    try:
        conn.execute("DELETE FROM Owner WHERE OwnerID=?", (owner_id,))
        conn.commit()
    finally:
        conn.close()

# ================= OWNER PHONE =================
def add_owner_phone(owner_id, phone_number):
    conn = connect()
    try:
        conn.execute("INSERT INTO OwnerPhone VALUES (?, ?)",
                     (owner_id, phone_number))
        conn.commit()
    finally:
        conn.close()

def get_owner_phones(owner_id):
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM OwnerPhone WHERE OwnerID=?",
                            (owner_id,)).fetchall()
    finally:
        conn.close()
    return data

def delete_owner_phone(owner_id, phone_number):
    conn = connect()
    try:
        conn.execute("DELETE FROM OwnerPhone WHERE OwnerID=? AND PhoneNumber=?",
                     (owner_id, phone_number))
        conn.commit()
    finally:
        conn.close()

# ================= VEHICLE =================
def add_vehicle(vin, make, model, year, color, owner_id):
    conn = connect()
    try:
        conn.execute("INSERT INTO Vehicle VALUES (?, ?, ?, ?, ?, ?)",
                     (vin, make, model, year, color, owner_id))
        conn.commit()
    finally:
        conn.close()

def get_all_vehicles():
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM Vehicle").fetchall()
    finally:
        conn.close()
    return data

def update_vehicle(vin, make, model, year, color, owner_id):
    conn = connect()
    try:
        conn.execute("""
            UPDATE Vehicle
            SET Make=?, Model=?, Year=?, Color=?, OwnerID=?
            WHERE VIN=?
        """, (make, model, year, color, owner_id, vin))
        conn.commit()
    finally:
        conn.close()

def delete_vehicle(vin):
    conn = connect()
    try:
        conn.execute("DELETE FROM Vehicle WHERE VIN=?", (vin,))
        conn.commit()
    finally:
        conn.close()

# ================= DRIVER =================
def add_driver(driver_id, name, license_number):
    conn = connect()
    try:
        conn.execute("INSERT INTO Driver VALUES (?, ?, ?)",
                     (driver_id, name, license_number))
        conn.commit()
    finally:
        conn.close()

def get_all_drivers():
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM Driver").fetchall()
    finally:
        conn.close()
    return data

def update_driver(driver_id, name, license_number):
    conn = connect()
    try:
        conn.execute("""
            UPDATE Driver SET Name=?, LicenseNumber=?
            WHERE DriverID=?
        """, (name, license_number, driver_id))
        conn.commit()
    finally:
        conn.close()

def delete_driver(driver_id):
    conn = connect()
    try:
        conn.execute("DELETE FROM Driver WHERE DriverID=?", (driver_id,))
        conn.commit()
    finally:
        conn.close()

# ================= DRIVER PHONE =================
def add_driver_phone(driver_id, phone_number):
    conn = connect()
    try:
        conn.execute("INSERT INTO DriverPhone VALUES (?, ?)",
                     (driver_id, phone_number))
        conn.commit()
    finally:
        conn.close()

def get_driver_phones(driver_id):
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM DriverPhone WHERE DriverID=?",
                            (driver_id,)).fetchall()
    finally:
        conn.close()
    return data

def delete_driver_phone(driver_id, phone_number):
    conn = connect()
    try:
        conn.execute("DELETE FROM DriverPhone WHERE DriverID=? AND PhoneNumber=?",
                     (driver_id, phone_number))
        conn.commit()
    finally:
        conn.close()

# ================= AUTHORIZATION =================
def authorize_driver(driver_id, vin):
    conn = connect()
    try:
        conn.execute("INSERT INTO AuthorizedToDrive VALUES (?, ?)",
                     (driver_id, vin))
        conn.commit()
    finally:
        conn.close()

def get_authorizations():
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM AuthorizedToDrive").fetchall()
    finally:
        conn.close()
    return data

# ================= SERVICE CENTER =================
def add_service_center(center_id, name, address, phone):
    conn = connect()
    try:
        conn.execute("INSERT INTO ServiceCenter VALUES (?, ?, ?, ?)",
                     (center_id, name, address, phone))
        conn.commit()
    finally:
        conn.close()

def get_all_service_centers():
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM ServiceCenter").fetchall()
    finally:
        conn.close()
    return data

def update_service_center(center_id, name, address, phone):
    conn = connect()
    try:
        conn.execute("""
            UPDATE ServiceCenter
            SET Name=?, Address=?, Phone=?
            WHERE ServiceCenterID=?
        """, (name, address, phone, center_id))
        conn.commit()
    finally:
        conn.close()

def delete_service_center(center_id):
    conn = connect()
    try:
        conn.execute("DELETE FROM ServiceCenter WHERE ServiceCenterID=?", (center_id,))
        conn.commit()
    finally:
        conn.close()

# ================= INSURANCE POLICY =================
def add_insurance(policy_number, provider, start_date, end_date, coverage_type, vin):
    conn = connect()
    try:
        conn.execute("INSERT INTO InsurancePolicy VALUES (?, ?, ?, ?, ?, ?)",
                     (policy_number, provider, start_date, end_date, coverage_type, vin))
        conn.commit()
    finally:
        conn.close()

def get_all_insurance():
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM InsurancePolicy").fetchall()
    finally:
        conn.close()
    return data

def update_insurance(policy_number, provider, start_date, end_date, coverage_type, vin):
    conn = connect()
    try:
        conn.execute("""
            UPDATE InsurancePolicy
            SET Provider=?, StartDate=?, EndDate=?, CoverageType=?, VIN=?
            WHERE PolicyNumber=?
        """, (provider, start_date, end_date, coverage_type, vin, policy_number))
        conn.commit()
    finally:
        conn.close()

def delete_insurance(policy_number):
    conn = connect()
    try:
        conn.execute("DELETE FROM InsurancePolicy WHERE PolicyNumber=?", (policy_number,))
        conn.commit()
    finally:
        conn.close()

# ================= MAINTENANCE =================
def add_maintenance(vin, record, date, service, cost, mileage, notes, center):
    conn = connect()
    try:
        conn.execute("INSERT INTO MaintenanceRecord VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                     (vin, record, date, service, cost, mileage, notes, center))
        conn.commit()
    finally:
        conn.close()

def get_maintenance(vin):
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM MaintenanceRecord WHERE VIN=?",
                            (vin,)).fetchall()
    finally:
        conn.close()
    return data

def get_all_maintenance():
    conn = connect()
    try:
        data = conn.execute("SELECT * FROM MaintenanceRecord").fetchall()
    finally:
        conn.close()
    return data

def update_maintenance(vin, record, date, service, cost, mileage, notes, center):
    conn = connect()
    try:
        conn.execute("""
            UPDATE MaintenanceRecord
            SET Date=?, ServiceType=?, Cost=?, Mileage=?, Notes=?, ServiceCenterID=?
            WHERE VIN=? AND RecordNumber=?
        """, (date, service, cost, mileage, notes, center, vin, record))
        conn.commit()
    finally:
        conn.close()

def delete_maintenance(vin, record):
    conn = connect()
    try:
        conn.execute("DELETE FROM MaintenanceRecord WHERE VIN=? AND RecordNumber=?",
                     (vin, record))
        conn.commit()
    finally:
        conn.close()

def total_cost(vin):
    conn = connect()
    try:
        val = conn.execute("SELECT SUM(Cost) FROM MaintenanceRecord WHERE VIN=?",
                           (vin,)).fetchone()[0]
    finally:
        conn.close()
    return val

def avg_cost(vin):
    conn = connect()
    try:
        val = conn.execute("SELECT AVG(Cost) FROM MaintenanceRecord WHERE VIN=?",
                           (vin,)).fetchone()[0]
    finally:
        conn.close()
    return val

# ================= SEARCH FUNCTIONS =================
def search_owners(search_term):
    conn = connect()
    try:
        query = """
            SELECT * FROM Owner 
            WHERE OwnerID LIKE ? OR Name LIKE ? OR Address LIKE ?
        """
        search_pattern = f"%{search_term}%"
        data = conn.execute(query, (search_pattern, search_pattern, search_pattern)).fetchall()
    finally:
        conn.close()
    return data

def search_vehicles(search_term):
    conn = connect()
    try:
        query = """
            SELECT * FROM Vehicle 
            WHERE VIN LIKE ? OR Make LIKE ? OR Model LIKE ? OR Color LIKE ?
        """
        search_pattern = f"%{search_term}%"
        data = conn.execute(query, (search_pattern, search_pattern, search_pattern, search_pattern)).fetchall()
    finally:
        conn.close()
    return data

def search_drivers(search_term):
    conn = connect()
    try:
        query = """
            SELECT * FROM Driver 
            WHERE DriverID LIKE ? OR Name LIKE ? OR LicenseNumber LIKE ?
        """
        search_pattern = f"%{search_term}%"
        data = conn.execute(query, (search_pattern, search_pattern, search_pattern)).fetchall()
    finally:
        conn.close()
    return data

def search_maintenance(search_term):
    conn = connect()
    try:
        query = """
            SELECT * FROM MaintenanceRecord 
            WHERE VIN LIKE ? OR ServiceType LIKE ? OR Notes LIKE ?
        """
        search_pattern = f"%{search_term}%"
        data = conn.execute(query, (search_pattern, search_pattern, search_pattern)).fetchall()
    finally:
        conn.close()
    return data

def search_service_centers(search_term):
    conn = connect()
    try:
        query = """
            SELECT * FROM ServiceCenter 
            WHERE ServiceCenterID LIKE ? OR Name LIKE ? OR Address LIKE ? OR Phone LIKE ?
        """
        search_pattern = f"%{search_term}%"
        data = conn.execute(query, (search_pattern, search_pattern, search_pattern, search_pattern)).fetchall()
    finally:
        conn.close()
    return data

def search_insurance(search_term):
    conn = connect()
    try:
        query = """
            SELECT * FROM InsurancePolicy 
            WHERE PolicyNumber LIKE ? OR Provider LIKE ? OR VIN LIKE ? OR CoverageType LIKE ?
        """
        search_pattern = f"%{search_term}%"
        data = conn.execute(query, (search_pattern, search_pattern, search_pattern, search_pattern)).fetchall()
    finally:
        conn.close()
    return data