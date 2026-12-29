IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = 'cw2')
    EXEC(N'CREATE SCHEMA cw2');
GO

CREATE TABLE cw2.USERID (
    UserID int IDENTITY(1,1) PRIMARY KEY,
    UserName varchar(50) NOT NULL UNIQUE,
    Email varchar(100) NOT NULL,
    Forename varchar(50) NOT NULL,
    Surname varchar(50) NOT NULL
);
GO

CREATE TABLE cw2.Role (
    RoleID int IDENTITY(1,1) PRIMARY KEY,
    UserID int NOT NULL,
    RoleType varchar(50) NOT NULL,
    FOREIGN KEY (UserID) REFERENCES cw2.USERID(UserID)
);
GO

CREATE TABLE cw2.LOCATION (
    LocationID int IDENTITY(1,1) PRIMARY KEY,
    UserID int NOT NULL,
    LocationName varchar(100) NOT NULL,
    Postcode varchar(10) NOT NULL UNIQUE,
    FOREIGN KEY (UserID) REFERENCES cw2.USERID(UserID)
);
GO

CREATE TABLE cw2.ACTIVITY (
    ActivityID int PRIMARY KEY,
    UserID int NOT NULL,
    ActivityName varchar(50) NOT NULL,
    PreferredActivities varchar(50) NOT NULL,
    LocationID int NOT NULL,
    FOREIGN KEY (UserID) REFERENCES cw2.USERID(UserID),
    FOREIGN KEY (LocationID) REFERENCES cw2.LOCATION(LocationID)
);
GO

CREATE TABLE cw2.USERID_ACTIVITY (
    UserID int NOT NULL,
    ActivityID int NOT NULL,
    PRIMARY KEY (UserID, ActivityID),
    FOREIGN KEY (UserID) REFERENCES cw2.USERID(UserID),
    FOREIGN KEY (ActivityID) REFERENCES cw2.ACTIVITY(ActivityID)
);
GO

INSERT INTO cw2.USERID (UserName, Email, Forename, Surname) VALUES
('sred', 'sred@plymouth.ac.uk', 'Sam', 'Red'),
('aram', 'aram@plymouth.ac.uk', 'Adam', 'Ramdon'),
('lpat', 'lpat@plymouth.ac.uk', 'Louise', 'Pate');

INSERT INTO cw2.Role (UserID, RoleType) VALUES
(1, 'Administrator'),
(2, 'Member'),
(3, 'Member');

INSERT INTO cw2.LOCATION (UserID, LocationName, Postcode) VALUES
(1, 'Plymouth', 'PL4 8AA'),
(2, 'Exeter', 'EX4 3SB'),
(3, 'London', 'SW1A 1AA');

INSERT INTO cw2.ACTIVITY (ActivityID, UserID, ActivityName, PreferredActivities, LocationID) VALUES
(1, 1, 'Sports', 'Running', 1),
(2, 2, 'Climbing', 'Mountain Climbing', 2),
(3, 3, 'Swimming', 'Water Polo', 3);

INSERT INTO cw2.USERID_ACTIVITY (UserID, ActivityID) VALUES
(1, 1),
(2, 2),
(3, 3);
GO

SELECT * FROM cw2.USERID ORDER BY UserID;
SELECT * FROM cw2.LOCATION ORDER BY LocationID;
SELECT * FROM cw2.ACTIVITY ORDER BY ActivityID;
SELECT * FROM cw2.USERID_ACTIVITY ORDER BY UserID, ActivityID;
SELECT * FROM cw2.Role ORDER BY RoleID;
GO
