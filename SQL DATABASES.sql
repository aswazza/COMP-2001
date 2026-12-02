CREATE TABLE USERID(
    UserID int PRIMARY KEY,
    UserName varchar(50) NOT NULL UNIQUE,
    Email varchar(50) NOT NULL,
    Forename varchar(50) NOT NULL,
    Surname varchar(50) NOT NULL,
    CreatedAt DATETIME DEFAULT GETDATE()
) 
CREATE TABLE LOCATION(
    LocationID int PRIMARY KEY,
    Postcode varchar(50) NOT NULL,
)
CREATE TABLE ACTIVITY(
    ActivityID int PRIMARY KEY,
    ActivityName varchar(50),
    PreferredActivities varchar(50)
)

CREATE TABLE USERID_ACTIVITY (
    USERID INT,
    ACTIVITY INT,
    AssignedDate DATETIME DEFAULT GETDATE(),
    PRIMARY KEY (USERID, ACTIVITY),
    FOREIGN KEY (USERID) REFERENCES USERID(UserID),
    FOREIGN KEY (ACTIVITY) REFERENCES ACTIVITY(ActivityID)
);

INSERT INTO USERID (Username, Email, Forename, Surname) VALUES
('sred', 'sred@plymouth.ac.uk', 'Sam', 'Red'),
('aram', 'aram@plymouth.ac.uk', 'Adam', 'Ramdon'),
('lpat', 'lpat@plymouth.ac.uk', 'Louise', 'Pate');

INSERT INTO ACTIVITY (ActivityID, ActivityName, PreferredActivities) VALUES
(1, 'Sports', 'Running'),
(2, 'Climbing', 'Mountain Climbing'),
(3, 'Swimming', 'Water Polo');

INSERT INTO USERID_ACTIVITY (USERID, ACTIVITY) VALUES
(1, 1),
(2, 2),
(3, 3);

SELECT * FROM USERID
SELECT * FROM ACTIVITY
SELECT * FROM USERID_ACTIVITY
GO


