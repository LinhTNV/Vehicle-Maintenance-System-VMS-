PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;


CREATE TABLE Owner (
    OwnerID INTEGER PRIMARY KEY,
    Name VARCHAR(50) NOT NULL,
    Address VARCHAR(100) NOT NULL
);

CREATE TABLE OwnerPhone (
    OwnerID INTEGER NOT NULL,
    PhoneNumber VARCHAR(15) NOT NULL,
    PRIMARY KEY (OwnerID, PhoneNumber),
    FOREIGN KEY (OwnerID) REFERENCES Owner(OwnerID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Driver (
    DriverID INTEGER PRIMARY KEY,
    Name VARCHAR(50) NOT NULL,
    LicenseNumber VARCHAR(30) NOT NULL UNIQUE
);

CREATE TABLE DriverPhone (
    DriverID INTEGER NOT NULL,
    PhoneNumber VARCHAR(15) NOT NULL,
    PRIMARY KEY (DriverID, PhoneNumber),
    FOREIGN KEY (DriverID) REFERENCES Driver(DriverID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Vehicle (
    VIN CHAR(17) PRIMARY KEY,
    Make VARCHAR(30) NOT NULL,
    Model VARCHAR(30) NOT NULL,
    Year INTEGER CHECK (Year >= 1886),
    Color VARCHAR(20),
    OwnerID INTEGER NOT NULL,
    FOREIGN KEY (OwnerID) REFERENCES Owner(OwnerID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE AuthorizedToDrive (
    DriverID INTEGER NOT NULL,
    VIN CHAR(17) NOT NULL,
    PRIMARY KEY (DriverID, VIN),
    FOREIGN KEY (DriverID) REFERENCES Driver(DriverID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (VIN) REFERENCES Vehicle(VIN)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE ServiceCenter (
    ServiceCenterID INTEGER PRIMARY KEY,
    Name VARCHAR(50) NOT NULL,
    Address VARCHAR(100) NOT NULL,
    Phone VARCHAR(15)
);

CREATE TABLE InsurancePolicy (
    PolicyNumber VARCHAR(30) PRIMARY KEY,
    Provider VARCHAR(50) NOT NULL,
    StartDate DATE NOT NULL,
    EndDate DATE NOT NULL,
    CoverageType VARCHAR(30) NOT NULL,
    VIN CHAR(17) NOT NULL,
    FOREIGN KEY (VIN) REFERENCES Vehicle(VIN)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE MaintenanceRecord (
    VIN CHAR(17) NOT NULL,
    RecordNumber INTEGER NOT NULL,
    Date DATE NOT NULL,
    ServiceType VARCHAR(40) NOT NULL,
    Cost DECIMAL(10,2) CHECK (Cost >= 0),
    Mileage INTEGER CHECK (Mileage >= 0),
    Notes VARCHAR(255),
    ServiceCenterID INTEGER NOT NULL,
    PRIMARY KEY (VIN, RecordNumber),
    FOREIGN KEY (VIN) REFERENCES Vehicle(VIN)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (ServiceCenterID) REFERENCES ServiceCenter(ServiceCenterID)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);

-- Fictional demonstration data
INSERT INTO Owner (OwnerID, Name, Address) VALUES
(1, 'Demo Owner 1', 'Demo Address 1'),
(2, 'Demo Owner 2', 'Demo Address 2'),
(3, 'Demo Owner 3', 'Demo Address 3');

INSERT INTO OwnerPhone (OwnerID, PhoneNumber) VALUES
(1, '202-555-0101'),
(2, '202-555-0102'),
(3, '202-555-0103');

INSERT INTO Driver (DriverID, Name, LicenseNumber) VALUES
(1, 'Demo Driver 1', 'DEMO-LIC-001'),
(2, 'Demo Driver 2', 'DEMO-LIC-002'),
(3, 'Demo Driver 3', 'DEMO-LIC-003');

INSERT INTO DriverPhone (DriverID, PhoneNumber) VALUES
(1, '202-555-0104'),
(2, '202-555-0105'),
(3, '202-555-0106');

INSERT INTO Vehicle (VIN, Make, Model, Year, Color, OwnerID) VALUES
('DEMO0000000000001', 'Honda', 'Civic', 2018, 'Blue', 1),
('DEMO0000000000002', 'Toyota', 'Corolla', 2020, 'White', 2),
('DEMO0000000000003', 'Ford', 'Focus', 2019, 'Black', 3);

INSERT INTO AuthorizedToDrive (DriverID, VIN) VALUES
(1, 'DEMO0000000000001'),
(2, 'DEMO0000000000002'),
(3, 'DEMO0000000000003');

INSERT INTO ServiceCenter (ServiceCenterID, Name, Address, Phone) VALUES
(1, 'Demo Service Center 1', 'Demo Center Address 1', '202-555-0107'),
(2, 'Demo Service Center 2', 'Demo Center Address 2', '202-555-0108'),
(3, 'Demo Service Center 3', 'Demo Center Address 3', '202-555-0109');

INSERT INTO InsurancePolicy (PolicyNumber, Provider, StartDate, EndDate, CoverageType, VIN) VALUES
('DEMO-POL-001', 'Demo Insurance', '2026-01-01', '2026-12-31', 'Full', 'DEMO0000000000001'),
('DEMO-POL-002', 'Demo Insurance', '2026-01-01', '2026-12-31', 'Basic', 'DEMO0000000000002'),
('DEMO-POL-003', 'Demo Insurance', '2026-01-01', '2026-12-31', 'Full', 'DEMO0000000000003');

INSERT INTO MaintenanceRecord
(VIN, RecordNumber, Date, ServiceType, Cost, Mileage, Notes, ServiceCenterID) VALUES
('DEMO0000000000001', 1, '2026-05-01', 'Oil Change', 49.99, 65000, 'Demo record', 1),
('DEMO0000000000002', 1, '2026-05-02', 'Tire Rotation', 29.99, 42000, 'Demo record', 2),
('DEMO0000000000003', 1, '2026-05-03', 'Brake Inspection', 89.50, 58000, 'Demo record', 3);

COMMIT;
