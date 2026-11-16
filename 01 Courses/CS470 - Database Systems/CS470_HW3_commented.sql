-- Step 3d
DROP SCHEMA IF EXISTS hw3;
-- Step 3d
CREATE SCHEMA hw3;

-- Step 4
USE hw3;

-- Step 5
CREATE TABLE Student (
StudentID INT NOT NULL,
First VARCHAR(30) NOT NULL,
Last VARCHAR(45) NOT NULL,
Class INT NULL,
Major CHAR(4) NULL,
PRIMARY KEY(StudentId));

-- Step 6
INSERT INTO Student(StudentId, First, Last, Class, Major) VALUES(1, 'Ada', 'Lovelace', 4, 'CS');
-- Step 7
INSERT INTO Student(StudentId, First, Last, Class, Major) VALUES(2, 'Alan', 'Turing', 3, 'CS');
-- Step 7
INSERT INTO Student(StudentId, First, Last, Class, Major) VALUES(3, 'Albert', 'Einstein', 2, 'PHYS');
-- Step 6a
SELECT StudentID, First, Last, Class, Major FROM Student;

-- Step 8
CREATE TABLE Course (
CourseID VarChar(15) NOT NULL,
Name VarChar(45) NOT NULL,
CreditHours INT NOT NULL,
Department CHAR(4),
primary key(CourseID));

-- Step 9
alter table Course Add unique index Name_UNIQUE(Name ASC);

-- Step 10
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('MATH110', 'Algebra', 3, 'MATH');
-- Step 10
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS101', 'Intro. to Computer Science', 3, 'CS');
-- Step 10
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS191', 'Discrete Struct I', 2, 'CS');
-- Step 10
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS201', 'Programming II', 3, 'CS');
-- Step 10
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS282', 'Assembly Language', 5, 'CS');
-- Step 10
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('OBOE101', 'Freshman Oboe', 4, 'OBOA');
-- Step 10
SELECT CourseId, Name, CreditHours, Department FROM Course;

-- Step 11 (should fail, duplicate name)
INSERT INTO Course(CourseId, Name, CreditHours, Department) values('CS999', 'Algebra', 3, 'CS');

-- Step 12
CREATE TABLE Section (
SectionID INT NOT NULL,
CourseID VarChar(15) NOT NULL,
Section INT NOT NULL,
Semester CHAR(2) NOT NULL,
Year INT NOT NULL,
FacultyID VarChar(20),
primary key(SectionID));

-- Step 12
alter table Section Add unique index Section_UNIQUE(CourseID ASC, Section ASC, Semester ASC, Year ASC);

-- Step 12
INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(781, 'OBOE101', 1, 'FS', 2014, 'BBishop');
-- Step 12
INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(541, 'CS101', 1, 'FS', 2014, 'KBingham');
-- Step 12
INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(552, 'CS101', 2, 'FS', 2014, 'BHare');
-- Step 12
INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(448, 'CS101', 1, 'SP', 2014, 'BHare');
-- Step 12
INSERT INTO Section(SectionID, CourseID, Section, Semester, Year, FacultyID) values(662, 'CS191', 2, 'FS', 2014, 'XLiu');

-- Step 13
CREATE TABLE Grade (
SectionID INT NOT NULL,
StudentID INT NOT NULL,
Grade CHAR(2),
GradeValue INT,
primary key(SectionID, StudentID));

-- Step 13
INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(448, 1, 'A', 4);
-- Step 13
INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(662, 1, 'A', 4);
-- Step 13
INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(552, 2, 'C', 2);
-- Step 13
INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(781, 3, 'B', 3);

-- Step 14
ALTER TABLE Grade ADD CONSTRAINT FK_Section_SectionID FOREIGN KEY (SectionID) REFERENCES Section(SectionID);

-- Step 14a (should fail, no section 8922)
INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(8922, 3, 'B', 3);

-- Step 15
ALTER TABLE Grade ADD CONSTRAINT FK_Student_StudentID FOREIGN KEY (StudentID) REFERENCES Student(StudentID);

-- Step 15a (should fail, no student 99)
INSERT INTO Grade(SectionID, StudentID, Grade, GradeValue) values(541, 99, 'A', 4);

-- Step 16
CREATE TABLE Instructor (
FacultyID VarChar(20) NOT NULL,
Office VarChar(20) NOT NULL,
Phone VarChar(10) NULL,
primary key(FacultyID));

-- Step 16
INSERT INTO Instructor(FacultyID, Office, Phone) values('BBishop', 'FH450A', '1111111111');
-- Step 16
INSERT INTO Instructor(FacultyID, Office, Phone) values('KBingham', 'FH450G', '2121211212');
-- Step 16
INSERT INTO Instructor(FacultyID, Office, Phone) values('BHare', 'FH450I', '3333333333');
-- Step 16
INSERT INTO Instructor(FacultyID, Office, Phone) values('XLiu', 'FH550G', NULL);

-- Step 16a
ALTER TABLE Section ADD CONSTRAINT FK_Instructor_FacultyID FOREIGN KEY (FacultyID) REFERENCES Instructor(FacultyID);

-- Step 17
CREATE TABLE Prerequisite (
CourseID VarChar(15) NOT NULL,
Prerequisite_CourseID VarChar(15) NOT NULL,
primary key(CourseID, Prerequisite_CourseID));

-- Step 17
INSERT INTO Prerequisite(CourseID, Prerequisite_CourseID) values('CS101', 'MATH110');
-- Step 17
INSERT INTO Prerequisite(CourseID, Prerequisite_CourseID) values('CS201', 'CS101');

-- Step 17a
ALTER TABLE Prerequisite ADD CONSTRAINT FK_Prerequisite_CourseID FOREIGN KEY (CourseID) REFERENCES Course(CourseID);
-- Step 17a
ALTER TABLE Prerequisite ADD CONSTRAINT FK_Prerequisite_PrereqCourseID FOREIGN KEY (Prerequisite_CourseID) REFERENCES Course(CourseID);

-- Q1
SELECT First, Last, StudentID FROM Student WHERE Major = 'CS' ORDER BY Last;

-- Q2
SELECT Course.Name, Course.CreditHours, Section.Semester, Section.Year FROM Course
JOIN Section ON Course.CourseID = Section.CourseID
WHERE Section.FacultyID = 'KBingham' AND Section.Year BETWEEN 2012 AND 2014;

-- Q3
SELECT Section.Year, Section.Semester, Section.FacultyID, Instructor.Office FROM Section
JOIN Instructor ON Section.FacultyID = Instructor.FacultyID
WHERE Section.CourseID = 'CS101';

-- Q4
SELECT FacultyID, Office FROM Instructor WHERE FacultyID LIKE 'b%';

-- Q5
SELECT Course.Name, Student.Last, Grade.Grade FROM Student
JOIN Grade ON Student.StudentID = Grade.StudentID
JOIN Section ON Grade.SectionID = Section.SectionID
JOIN Course ON Section.CourseID = Course.CourseID
WHERE Student.Major = 'CS';

-- Q6
SELECT Major, COUNT(*) AS NumStudents FROM Student GROUP BY Major;

-- Q7
SELECT Course.Name, Course.CourseID FROM Course
JOIN Prerequisite ON Course.CourseID = Prerequisite.CourseID
WHERE Prerequisite.Prerequisite_CourseID = 'CS101';

-- Q8
SELECT First, Last, StudentID, Class FROM Student
WHERE StudentID NOT IN (SELECT Grade.StudentID FROM Grade
JOIN Section ON Grade.SectionID = Section.SectionID
WHERE Section.CourseID = 'CS101');

-- Q9
SELECT Student.Major, AVG(Grade.GradeValue) AS AvgGrade FROM Student
JOIN Grade ON Student.StudentID = Grade.StudentID
GROUP BY Student.Major;

-- Q10
SELECT Course.CourseID, Course.Name, Prerequisite.Prerequisite_CourseID FROM Course
LEFT JOIN Prerequisite ON Course.CourseID = Prerequisite.CourseID;

-- Q11
SELECT CourseID, Name FROM Course WHERE CourseID NOT IN (SELECT CourseID FROM Section);

-- Q12
SELECT FacultyID FROM Instructor WHERE Phone IS NULL;
