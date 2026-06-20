# Student Grade Tracker

A Java program to input and manage student grades with features to calculate average, highest, and lowest scores.

## Features

- **Add Students**: Add students and their grades
- **Calculate Statistics**: 
  - Average score
  - Highest score
  - Lowest score
- **Display Report**: View a summary report of all students
- **User-Friendly Interface**: Console-based interactive menu

## Project Structure

```
src/
  ├── Student.java           # Student class to store student data
  ├── GradeTracker.java      # Main class with core functionality
  ├── StudentGradeTracker.java # Main entry point with menu interface
  └── GradeTrackerGUI.java    # Optional GUI version
```

## How to Run

### Console Version
```bash
javac src/*.java
java -cp src StudentGradeTracker
```

### GUI Version
```bash
javac src/*.java
java -cp src GradeTrackerGUI
```

## Usage

The program provides an interactive menu with the following options:
1. Add a new student
2. Display all students
3. Add grade to student
4. Calculate average grade
5. Find highest grade
6. Find lowest grade
7. Display summary report
8. Exit
