CREATE SCHEMA hw3;
USE hw3;
CREATE TABLE Student (
StudentID INT NOT NULL,
First VARCHAR(30) NOT NULL,
Last VARCHAR(45) NOT NULL,
Class INT NULL,
Major CHAR(4) NULL,
PRIMARY KEY(StudentId));

INSERT INTO Student(StudentId, First, Last, Class, Major) VALUES(1, 'Ada', 'Lovelace', 4, 'CS');
INSERT INTO Student(StudentId, First, Last, Class, Major) VALUES(2, 'Alan', 'Turing', 3, 'CS');
INSERT INTO Student(StudentId, First, Last, Class, Major) VALUES(3, 'Albert', 'Einstein', 2, 'PHYS');
SELECT StudentID, First, Last, Class, Major FROM Student;

CREATE TABLE Course (
CourseID VarChar(15) NOT NULL,
Name VarChar(45) NOT NULL,
CreditHours INT NOT NULL,
Department CHAR(4),
primary key(CourseID));

alter table Course Add unique index Name_UNIQUE(Name ASC);

INSERT INTO Course(CourseId, Name, CreditHours, Department) values('MATH110', 'Algebra', 3, 'MATH');
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS101', 'Intro. to Computer Science', 3, 'CS');
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS191', 'Discrete Struct I', 2, 'CS');
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS201', 'Programming II', 3, 'CS');
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS282', 'Assembly Language', 5, 'CS');
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('OBOE101', 'Freshman Oboe', 4, 'OBOA');
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS999', 'Algebra', 3, 'CS');

CREATE TABLE Section (
SectionID INT NOT NULL,
CourseID VarChar(15) NOT NULL,
Section INT NOT NULL,
Semester CHAR(2) NOT NULL,
Year INT NOT NULL,
FacultyID VarChar(20),
primary key(SectionID));

alter table Section Add unique index Section_UNIQUE(CourseID ASC, Section ASC, Semester ASC, Year ASC);

INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(781, 'OBOE101', 1, 'FS', 2014, 'BBishop');
INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(541, 'CS101', 1, 'FS', 2014, 'KBingham');
INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(552, 'CS101', 2, 'FS', 2014, 'BHare');
INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(448, 'CS101', 1, 'SP', 2014, 'BHare');
INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(662, 'CS191', 2, 'FS', 2014, 'XLiu');

CREATE TABLE Grade (
SectionID INT NOT NULL,
StudentID INT NOT NULL,
Grade CHAR(2),
GradeValue INT,
primary key(SectionID, StudentID));

INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(448, 1, 'A', 4);
INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(662, 1, 'A', 4);
INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(552, 2, 'C', 2);
INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(781, 3, 'B', 3);

ALTER TABLE Grade ADD CONSTRAINT FK_Section_SectionID FOREIGN KEY (SectionID) REFERENCES Section(SectionID);

INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(8922, 3, 'B', 3);

ALTER TABLE Grade ADD CONSTRAINT FK_Student_StudentID FOREIGN KEY (StudentID) REFERENCES Student(StudentID);

INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(541, 99, 'A', 4);

CREATE TABLE Instructor (
FacultyID VarChar(20) NOT NULL,
Office VarChar(20) NOT NULL,
Phone VarChar(10) NULL,
primary key(FacultyID));

INSERT INTO Instructor(FacultyID, Office, Phone) values('BBishop', 'FH450A', '1111111111');
INSERT INTO Instructor(FacultyID, Office, Phone) values('KBingham', 'FH450G', '2121211212');
INSERT INTO Instructor(FacultyID, Office, Phone) values('BHare', 'FH450I', '3333333333');
INSERT INTO Instructor(FacultyID, Office, Phone) values('XLiu', 'FH550G', NULL);

ALTER TABLE Section ADD CONSTRAINT FK_Instructor_FacultyID FOREIGN KEY (FacultyID) REFERENCES Instructor(FacultyID);

CREATE TABLE Prerequisite (
CourseID VarChar(15) NOT NULL,
Prerequisite_CourseID VarChar(15) NOT NULL,
primary key(CourseID, Prerequisite_CourseID));

INSERT INTO Prerequisite(CourseID, Prerequisite_CourseID) values('CS101', 'MATH110');
INSERT INTO Prerequisite(CourseID, Prerequisite_CourseID) values('CS201', 'CS101');

ALTER TABLE Prerequisite ADD CONSTRAINT FK_Prerequisite_CourseID FOREIGN KEY (CourseID) REFERENCES Course(CourseID);
ALTER TABLE Prerequisite ADD CONSTRAINT FK_Prerequisite_PrereqCourseID FOREIGN KEY (Prerequisite_CourseID) REFERENCES Course(CourseID);

SELECT First, Last, StudentID FROM Student WHERE Major = 'CS' ORDER BY Last;

SELECT Course.Name, Course.CreditHours, Section.Semester, Section.Year FROM Course
JOIN Section ON Course.CourseID = Section.CourseID
WHERE Section.FacultyID = 'KBingham' AND Section.Year BETWEEN 2012 AND 2014;

SELECT Section.Year, Section.Semester, Section.FacultyID, Instructor.Office FROM Section
JOIN Instructor ON Section.FacultyID = Instructor.FacultyID
WHERE Section.CourseID = 'CS101';

SELECT FacultyID, Office FROM Instructor WHERE FacultyID LIKE 'b%';

SELECT Course.Name, Student.Last, Grade.Grade FROM Student
JOIN Grade ON Student.StudentID = Grade.StudentID
JOIN Section ON Grade.SectionID = Section.SectionID
JOIN Course ON Section.CourseID = Course.CourseID
WHERE Student.Major = 'CS';

SELECT Major, COUNT(*) AS NumStudents FROM Student GROUP BY Major;

SELECT Course.Name, Course.CourseID FROM Course
JOIN Prerequisite ON Course.CourseID = Prerequisite.CourseID
WHERE Prerequisite.Prerequisite_CourseID = 'CS101';

SELECT First, Last, StudentID, Class FROM Student
WHERE StudentID NOT IN (SELECT Grade.StudentID FROM Grade
JOIN Section ON Grade.SectionID = Section.SectionID
WHERE Section.CourseID = 'CS101');

SELECT Student.Major, AVG(Grade.GradeValue) AS AvgGrade FROM Student
JOIN Grade ON Student.StudentID = Grade.StudentID
GROUP BY Student.Major;

SELECT Course.CourseID, Course.Name, Prerequisite.Prerequisite_CourseID FROM Course
LEFT JOIN Prerequisite ON Course.CourseID = Prerequisite.CourseID;

SELECT CourseID, Name FROM Course WHERE CourseID NOT IN (SELECT CourseID FROM Section);

SELECT FacultyID FROM Instructor WHERE Phone IS NULL;