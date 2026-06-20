import java.util.Scanner;

/**
 * Main console application for Student Grade Tracker
 */
public class StudentGradeTracker {
    private static GradeTracker gradeTracker;
    private static Scanner scanner;

    public static void main(String[] args) {
        gradeTracker = new GradeTracker();
        scanner = new Scanner(System.in);
        
        System.out.println("\n===================================");
        System.out.println("  STUDENT GRADE TRACKER");
        System.out.println("===================================");
        
        boolean running = true;
        while (running) {
            displayMenu();
            int choice = getIntInput("Enter your choice (1-7): ");
            
            switch (choice) {
                case 1:
                    addNewStudent();
                    break;
                case 2:
                    displayAllStudents();
                    break;
                case 3:
                    addGradeToStudent();
                    break;
                case 4:
                    displayAverageGrade();
                    break;
                case 5:
                    displayHighestGrade();
                    break;
                case 6:
                    displayLowestGrade();
                    break;
                case 7:
                    displaySummaryReport();
                    break;
                case 8:
                    running = false;
                    System.out.println("\nThank you for using Student Grade Tracker!");
                    break;
                default:
                    System.out.println("Invalid choice. Please try again.");
            }
        }
        
        scanner.close();
    }

    /**
     * Display the main menu
     */
    private static void displayMenu() {
        System.out.println("\n--- MENU ---");
        System.out.println("1. Add a new student");
        System.out.println("2. Display all students");
        System.out.println("3. Add grade to student");
        System.out.println("4. Calculate average grade");
        System.out.println("5. Find highest grade");
        System.out.println("6. Find lowest grade");
        System.out.println("7. Display summary report");
        System.out.println("8. Exit");
    }

    /**
     * Add a new student
     */
    private static void addNewStudent() {
        System.out.print("\nEnter student name: ");
        String name = scanner.nextLine().trim();
        
        if (name.isEmpty()) {
            System.out.println("Student name cannot be empty!");
            return;
        }
        
        if (gradeTracker.addStudent(name)) {
            System.out.println("✓ Student \"" + name + "\" added successfully!");
        } else {
            System.out.println("✗ Student \"" + name + "\" already exists!");
        }
    }

    /**
     * Display all students
     */
    private static void displayAllStudents() {
        System.out.println("\n--- ALL STUDENTS ---");
        java.util.ArrayList<Student> students = gradeTracker.getAllStudents();
        
        if (students.isEmpty()) {
            System.out.println("No students in the system.");
        } else {
            for (int i = 0; i < students.size(); i++) {
                System.out.println((i + 1) + ". " + students.get(i));
            }
        }
    }

    /**
     * Add a grade to a student
     */
    private static void addGradeToStudent() {
        System.out.print("\nEnter student name: ");
        String name = scanner.nextLine().trim();
        
        Student student = gradeTracker.getStudent(name);
        if (student == null) {
            System.out.println("✗ Student not found!");
            return;
        }
        
        double grade = getDoubleInput("Enter grade (0-100): ");
        
        if (grade < 0 || grade > 100) {
            System.out.println("✗ Invalid grade! Grade must be between 0 and 100.");
            return;
        }
        
        if (gradeTracker.addGradeToStudent(name, grade)) {
            System.out.println("✓ Grade " + grade + " added to " + name + " successfully!");
        } else {
            System.out.println("✗ Could not add grade. Maximum grades reached.");
        }
    }

    /**
     * Display average grade for a student
     */
    private static void displayAverageGrade() {
        System.out.print("\nEnter student name: ");
        String name = scanner.nextLine().trim();
        
        Student student = gradeTracker.getStudent(name);
        if (student == null) {
            System.out.println("✗ Student not found!");
            return;
        }
        
        if (student.getGradeCount() == 0) {
            System.out.println(name + " has no grades yet.");
        } else {
            System.out.println("Average grade for " + name + ": " + 
                             String.format("%.2f", student.getAverageGrade()));
        }
    }

    /**
     * Display highest grade for a student
     */
    private static void displayHighestGrade() {
        System.out.print("\nEnter student name: ");
        String name = scanner.nextLine().trim();
        
        Student student = gradeTracker.getStudent(name);
        if (student == null) {
            System.out.println("✗ Student not found!");
            return;
        }
        
        if (student.getGradeCount() == 0) {
            System.out.println(name + " has no grades yet.");
        } else {
            System.out.println("Highest grade for " + name + ": " + 
                             String.format("%.2f", student.getHighestGrade()));
        }
    }

    /**
     * Display lowest grade for a student
     */
    private static void displayLowestGrade() {
        System.out.print("\nEnter student name: ");
        String name = scanner.nextLine().trim();
        
        Student student = gradeTracker.getStudent(name);
        if (student == null) {
            System.out.println("✗ Student not found!");
            return;
        }
        
        if (student.getGradeCount() == 0) {
            System.out.println(name + " has no grades yet.");
        } else {
            System.out.println("Lowest grade for " + name + ": " + 
                             String.format("%.2f", student.getLowestGrade()));
        }
    }

    /**
     * Display summary report
     */
    private static void displaySummaryReport() {
        System.out.println(gradeTracker.generateSummaryReport());
    }

    /**
     * Get integer input from user
     */
    private static int getIntInput(String prompt) {
        System.out.print(prompt);
        try {
            int value = Integer.parseInt(scanner.nextLine().trim());
            return value;
        } catch (NumberFormatException e) {
            return -1;
        }
    }

    /**
     * Get double input from user
     */
    private static double getDoubleInput(String prompt) {
        System.out.print(prompt);
        try {
            double value = Double.parseDouble(scanner.nextLine().trim());
            return value;
        } catch (NumberFormatException e) {
            return -1;
        }
    }
}
