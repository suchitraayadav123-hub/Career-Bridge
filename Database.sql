CREATE DATABASE IF NOT EXISTS career_bridge;
USE career_bridge;

CREATE TABLE IF NOT EXISTS students (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100), email VARCHAR(100),
  password VARCHAR(100), skill VARCHAR(100)
);
CREATE TABLE IF NOT EXISTS recruiters (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100), company VARCHAR(100),
  email VARCHAR(100), password VARCHAR(100)
);
CREATE TABLE IF NOT EXISTS posts (
  id INT AUTO_INCREMENT PRIMARY KEY,
  student_name VARCHAR(100), title VARCHAR(200),
  description TEXT, skill VARCHAR(100)
);
CREATE TABLE IF NOT EXISTS jobs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  company VARCHAR(100), title VARCHAR(200),
  description TEXT, salary VARCHAR(50)
);
INSERT INTO posts (student_name, title, description, skill) VALUES
('Suchitra', 'Looking for Internship', 'I know Python and HTML', 'Python');
INSERT INTO jobs (company, title, description, salary) VALUES
('Infosys', 'Python Intern', 'Learn Python with team', '15000');
