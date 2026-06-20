import java.util.ArrayList;

/**
 * GradeTracker class to manage multiple students and their grades
 */
public class GradeTracker {
    private ArrayList<Student> students;
    private static final int MAX_GRADES_PER_STUDENT = 10;

    /**
     * Constructor to initialize the GradeTracker
     */
    public GradeTracker() {
        this.students = new ArrayList<>();
    }

    /**
     * Add a new student
     * @param name the student's name
     * @return true if student was added, false if student already exists
     */
    public boolean addStudent(String name) {
        // Check if student already exists
        for (Student student : students) {
            if (student.getName().equalsIgnoreCase(name)) {
                return false;
            }
        }
        students.add(new Student(name, MAX_GRADES_PER_STUDENT));
        return true;
    }

    /**
     * Add a grade to a student
     * @param studentName the student's name
     * @param grade the grade to add
     * @return true if grade was added, false otherwise
     */
    public boolean addGradeToStudent(String studentName, double grade) {
        for (Student student : students) {
            if (student.getName().equalsIgnoreCase(studentName)) {
                return student.addGrade(grade);
            }
        }
        return false;
    }

    /**
     * Get a student by name
     * @param studentName the student's name
     * @return the Student object or null if not found
     */
    public Student getStudent(String studentName) {
        for (Student student : students) {
            if (student.getName().equalsIgnoreCase(studentName)) {
                return student;
            }
        }
        return null;
    }

    /**
     * Get all students
     * @return ArrayList of all students
     */
    public ArrayList<Student> getAllStudents() {
        return new ArrayList<>(students);
    }

    /**
     * Calculate the overall average grade across all students
     * @return the average or 0 if no grades
     */
    public double getOverallAverage() {
        if (students.isEmpty()) {
            return 0;
        }
        double totalGrades = 0;
        int gradeCount = 0;
        for (Student student : students) {
            totalGrades += getStudentTotal(student);
            gradeCount += student.getGradeCount();
        }
        return gradeCount == 0 ? 0 : totalGrades / gradeCount;
    }

    /**
     * Get the highest grade among all students
     * @return the highest grade or -1 if no grades
     */
    public double getHighestGradeOverall() {
        double highest = -1;
        for (Student student : students) {
            double studentHighest = student.getHighestGrade();
            if (studentHighest > highest) {
                highest = studentHighest;
            }
        }
        return highest;
    }

    /**
     * Get the lowest grade among all students
     * @return the lowest grade or -1 if no grades
     */
    public double getLowestGradeOverall() {
        double lowest = 101;
        for (Student student : students) {
            double studentLowest = student.getLowestGrade();
            if (studentLowest >= 0 && studentLowest < lowest) {
                lowest = studentLowest;
            }
        }
        return lowest == 101 ? -1 : lowest;
    }

    /**
     * Get the total of all grades for a student
     * @param student the student
     * @return the sum of all grades
     */
    private double getStudentTotal(Student student) {
        double total = 0;
        for (double grade : student.getGrades()) {
            total += grade;
        }
        return total;
    }

    /**
     * Display summary report of all students
     */
    public String generateSummaryReport() {
        StringBuilder report = new StringBuilder();
        report.append("\n========== GRADE SUMMARY REPORT ==========\n");
        report.append(String.format("Total Students: %d\n", students.size()));
        
        if (students.isEmpty()) {
            report.append("No students in the system.\n");
        } else {
            report.append("\n--- Individual Student Summary ---\n");
            for (Student student : students) {
                report.append(String.format("\nStudent: %s\n", student.getName()));
                report.append(String.format("  Grades: %d\n", student.getGradeCount()));
                if (student.getGradeCount() > 0) {
                    report.append(String.format("  Average: %.2f\n", student.getAverageGrade()));
                    report.append(String.format("  Highest: %.2f\n", student.getHighestGrade()));
                    report.append(String.format("  Lowest: %.2f\n", student.getLowestGrade()));
                } else {
                    report.append("  No grades recorded.\n");
                }
            }
        }
        
        report.append("\n--- Overall Statistics ---\n");
        report.append(String.format("Overall Average: %.2f\n", getOverallAverage()));
        report.append(String.format("Highest Grade: %.2f\n", getHighestGradeOverall()));
        report.append(String.format("Lowest Grade: %.2f\n", getLowestGradeOverall()));
        report.append("\n=========================================\n");
        
        return report.toString();
    }
}
