/**
 * Student class to store student information and grades
 */
public class Student {
    private String name;
    private double[] grades;
    private int gradeCount;

    /**
     * Constructor to initialize a student with a name and capacity for grades
     * @param name the student's name
     * @param capacity the maximum number of grades
     */
    public Student(String name, int capacity) {
        this.name = name;
        this.grades = new double[capacity];
        this.gradeCount = 0;
    }

    /**
     * Get the student's name
     * @return the name
     */
    public String getName() {
        return name;
    }

    /**
     * Add a grade for the student
     * @param grade the grade to add
     * @return true if grade was added, false if at capacity
     */
    public boolean addGrade(double grade) {
        if (gradeCount < grades.length && grade >= 0 && grade <= 100) {
            grades[gradeCount] = grade;
            gradeCount++;
            return true;
        }
        return false;
    }

    /**
     * Get the number of grades
     * @return the count of grades
     */
    public int getGradeCount() {
        return gradeCount;
    }

    /**
     * Get all grades
     * @return array of grades
     */
    public double[] getGrades() {
        double[] result = new double[gradeCount];
        System.arraycopy(grades, 0, result, 0, gradeCount);
        return result;
    }

    /**
     * Calculate the average grade
     * @return the average or 0 if no grades
     */
    public double getAverageGrade() {
        if (gradeCount == 0) {
            return 0;
        }
        double sum = 0;
        for (int i = 0; i < gradeCount; i++) {
            sum += grades[i];
        }
        return sum / gradeCount;
    }

    /**
     * Get the highest grade
     * @return the highest grade or -1 if no grades
     */
    public double getHighestGrade() {
        if (gradeCount == 0) {
            return -1;
        }
        double highest = grades[0];
        for (int i = 1; i < gradeCount; i++) {
            if (grades[i] > highest) {
                highest = grades[i];
            }
        }
        return highest;
    }

    /**
     * Get the lowest grade
     * @return the lowest grade or -1 if no grades
     */
    public double getLowestGrade() {
        if (gradeCount == 0) {
            return -1;
        }
        double lowest = grades[0];
        for (int i = 1; i < gradeCount; i++) {
            if (grades[i] < lowest) {
                lowest = grades[i];
            }
        }
        return lowest;
    }

    /**
     * Get grade details as a formatted string
     * @return formatted string with all grades
     */
    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder();
        sb.append(String.format("Name: %s | Grades: ", name));
        if (gradeCount == 0) {
            sb.append("No grades yet");
        } else {
            for (int i = 0; i < gradeCount; i++) {
                sb.append(grades[i]);
                if (i < gradeCount - 1) {
                    sb.append(", ");
                }
            }
        }
        return sb.toString();
    }
}
