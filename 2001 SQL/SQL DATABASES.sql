CREATE TABLE dbo.USERID (
    UserID int IDENTITY(1,1) PRIMARY KEY,
    UserName varchar(50) NOT NULL UNIQUE,
    Email varchar(100) NOT NULL,
    Forename varchar(50) NOT NULL,
    Surname varchar(50) NOT NULL,
    CreatedAt datetime2 NOT NULL DEFAULT SYSDATETIME()
);
GO

CREATE TABLE dbo.LOCATION (
    LocationID int IDENTITY(1,1) PRIMARY KEY,
    LocationName varchar(100) NOT NULL,
    Postcode varchar(10) NOT NULL UNIQUE
);
GO

CREATE TABLE dbo.ACTIVITY (
    ActivityID int PRIMARY KEY,
    ActivityName varchar(50) NOT NULL,
    PreferredActivities varchar(50) NOT NULL,
    LocationID int NOT NULL,
    FOREIGN KEY (LocationID) REFERENCES dbo.LOCATION(LocationID)
);
GO

CREATE TABLE dbo.USERID_ACTIVITY (
    UserID int NOT NULL,
    ActivityID int NOT NULL,
    AssignedDate datetime2 NOT NULL DEFAULT SYSDATETIME(),
    PRIMARY KEY (UserID, ActivityID),
    FOREIGN KEY (UserID) REFERENCES dbo.USERID(UserID),
    FOREIGN KEY (ActivityID) REFERENCES dbo.ACTIVITY(ActivityID)
);
GO

INSERT INTO dbo.USERID (UserName, Email, Forename, Surname) VALUES
('sred', 'sred@plymouth.ac.uk', 'Sam', 'Red'),
('aram', 'aram@plymouth.ac.uk', 'Adam', 'Ramdon'),
('lpat', 'lpat@plymouth.ac.uk', 'Louise', 'Pate');

INSERT INTO dbo.LOCATION (LocationName, Postcode) VALUES
('Plymouth', 'PL4 8AA'),
('Exeter', 'EX4 3SB'),
('London', 'SW1A 1AA');

INSERT INTO dbo.ACTIVITY (ActivityID, ActivityName, PreferredActivities, LocationID) VALUES
(1, 'Sports', 'Running', 1),
(2, 'Climbing', 'Mountain Climbing', 2),
(3, 'Swimming', 'Water Polo', 3);

INSERT INTO dbo.USERID_ACTIVITY (UserID, ActivityID) VALUES
(1, 1),
(2, 2),
(3, 3);
GO

SELECT * FROM dbo.USERID ORDER BY UserID;
SELECT * FROM dbo.LOCATION ORDER BY LocationID;
SELECT * FROM dbo.ACTIVITY ORDER BY ActivityID;
SELECT * FROM dbo.USERID_ACTIVITY ORDER BY UserID, ActivityID;
GO
