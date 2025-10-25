-- SQL Server Schema for FacilitiesPro Application

-- Drop existing tables if they exist to ensure a clean slate
IF OBJECT_ID("dbo.ServiceSchedules", "U") IS NOT NULL DROP TABLE dbo.ServiceSchedules;
IF OBJECT_ID("dbo.ProviderActivities", "U") IS NOT NULL DROP TABLE dbo.ProviderActivities;
IF OBJECT_ID("dbo.ProviderMetrics", "U") IS NOT NULL DROP TABLE dbo.ProviderMetrics;
IF OBJECT_ID("dbo.ProviderServices", "U") IS NOT NULL DROP TABLE dbo.ProviderServices;
IF OBJECT_ID("dbo.ServiceProviders", "U") IS NOT NULL DROP TABLE dbo.ServiceProviders;
IF OBJECT_ID("dbo.Ticket", "U") IS NOT NULL DROP TABLE dbo.Ticket;
IF OBJECT_ID("dbo.Tool", "U") IS NOT NULL DROP TABLE dbo.Tool;
IF OBJECT_ID("dbo.Asset", "U") IS NOT NULL DROP TABLE dbo.Asset;
IF OBJECT_ID("dbo.Staff", "U") IS NOT NULL DROP TABLE dbo.Staff;
IF OBJECT_ID("dbo.User", "U") IS NOT NULL DROP TABLE dbo.User;
GO

-- Create User Table
CREATE TABLE dbo.[User] (
    UserID INT IDENTITY(1,1) PRIMARY KEY,
    Username NVARCHAR(80) NOT NULL UNIQUE,
    Email NVARCHAR(120) NOT NULL UNIQUE,
    PasswordHash NVARCHAR(255) NOT NULL,
    Role NVARCHAR(20) DEFAULT 'Staff' NOT NULL,
    FullName NVARCHAR(200),
    Department NVARCHAR(100),
    CreatedAt DATETIME DEFAULT GETDATE(),
    UpdatedAt DATETIME DEFAULT GETDATE()
);
GO

-- Create Staff Table
CREATE TABLE dbo.Staff (
    StaffID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID NVARCHAR(50) NOT NULL UNIQUE,
    FullName NVARCHAR(200) NOT NULL,
    Department NVARCHAR(100),
    Position NVARCHAR(100),
    Email NVARCHAR(120),
    Phone NVARCHAR(20),
    Status NVARCHAR(20) DEFAULT 'Active' NOT NULL,
    HireDate DATE,
    Notes NVARCHAR(MAX)
);
GO

-- Create Asset Table
CREATE TABLE dbo.Asset (
    AssetID INT IDENTITY(1,1) PRIMARY KEY,
    AssetType NVARCHAR(50),
    Description NVARCHAR(MAX),
    SerialBarcode NVARCHAR(100) UNIQUE,
    Building NVARCHAR(50),
    Floor NVARCHAR(20),
    RoomArea NVARCHAR(100),
    AssignedTo NVARCHAR(100), -- Department name or user name
    PurchaseDate DATE,
    Condition NVARCHAR(20) DEFAULT 'Good' NOT NULL,
    WarrantyExpiry DATE,
    InspectionDue DATE,
    AssetStatus NVARCHAR(20) DEFAULT 'Active' NOT NULL,
    Notes NVARCHAR(MAX)
);
GO

-- Create Tool Table
CREATE TABLE dbo.Tool (
    ToolID INT IDENTITY(1,1) PRIMARY KEY,
    ToolName NVARCHAR(200) NOT NULL,
    ToolCategory NVARCHAR(50),
    SerialNumber NVARCHAR(100) UNIQUE,
    Condition NVARCHAR(20) DEFAULT 'Good' NOT NULL,
    Status NVARCHAR(20) DEFAULT 'Available' NOT NULL,
    Location NVARCHAR(100),
    CheckedOutTo NVARCHAR(100), -- User name
    CheckedOutAt DATETIME,
    ExpectedReturnDate DATETIME,
    Notes NVARCHAR(MAX)
);
GO

-- Create Ticket Table
CREATE TABLE dbo.Ticket (
    TicketID INT IDENTITY(1,1) PRIMARY KEY,
    Title NVARCHAR(200) NOT NULL,
    Description NVARCHAR(MAX),
    Priority NVARCHAR(20) DEFAULT 'Medium' NOT NULL,
    Status NVARCHAR(20) DEFAULT 'Open' NOT NULL,
    Category NVARCHAR(50),
    AssignedTo NVARCHAR(100), -- User name
    CreatedBy NVARCHAR(100) NOT NULL, -- User name
    Location NVARCHAR(100),
    CreatedAt DATETIME DEFAULT GETDATE(),
    UpdatedAt DATETIME DEFAULT GETDATE(),
    ResolvedAt DATETIME,
    Notes NVARCHAR(MAX)
);
GO

-- Create ServiceProvider Table
CREATE TABLE dbo.ServiceProviders (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(100) NOT NULL,
    code NVARCHAR(20) NOT NULL UNIQUE,
    tagline NVARCHAR(200),
    description NVARCHAR(MAX),
    icon NVARCHAR(50),
    contact_phone NVARCHAR(20),
    contact_email NVARCHAR(100),
    operating_hours NVARCHAR(100),
    status NVARCHAR(20) DEFAULT 'active' NOT NULL,
    created_at DATETIME DEFAULT GETDATE(),
    updated_at DATETIME DEFAULT GETDATE()
);
GO

-- Create ProviderService Table
CREATE TABLE dbo.ProviderServices (
    id INT IDENTITY(1,1) PRIMARY KEY,
    provider_id INT NOT NULL,
    name NVARCHAR(100) NOT NULL,
    description NVARCHAR(MAX),
    is_active BIT DEFAULT 1,
    created_at DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (provider_id) REFERENCES dbo.ServiceProviders(id)
);
GO

-- Create ProviderMetric Table
CREATE TABLE dbo.ProviderMetrics (
    id INT IDENTITY(1,1) PRIMARY KEY,
    provider_id INT NOT NULL,
    metric_name NVARCHAR(100) NOT NULL,
    metric_value NVARCHAR(50) NOT NULL,
    metric_type NVARCHAR(20) DEFAULT 'text',
    display_order INT DEFAULT 0,
    updated_at DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (provider_id) REFERENCES dbo.ServiceProviders(id)
);
GO

-- Create ProviderActivity Table
CREATE TABLE dbo.ProviderActivities (
    id INT IDENTITY(1,1) PRIMARY KEY,
    provider_id INT NOT NULL,
    activity_type NVARCHAR(50) NOT NULL,
    description NVARCHAR(200) NOT NULL,
    activity_date DATETIME DEFAULT GETDATE(),
    created_at DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (provider_id) REFERENCES dbo.ServiceProviders(id)
);
GO

-- Create ServiceSchedule Table
CREATE TABLE dbo.ServiceSchedules (
    id INT IDENTITY(1,1) PRIMARY KEY,
    provider_id INT NOT NULL,
    service_id INT NOT NULL,
    scheduled_date DATE NOT NULL,
    scheduled_time TIME NOT NULL,
    special_requirements NVARCHAR(MAX),
    status NVARCHAR(20) DEFAULT 'scheduled' NOT NULL,
    requested_by INT, -- Simplified, no direct FK to User table for now
    created_at DATETIME DEFAULT GETDATE(),
    updated_at DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (provider_id) REFERENCES dbo.ServiceProviders(id),
    FOREIGN KEY (service_id) REFERENCES dbo.ProviderServices(id)
);
GO

