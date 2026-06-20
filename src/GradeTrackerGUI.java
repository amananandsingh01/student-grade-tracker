import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

/**
 * GUI version of the Student Grade Tracker using Swing
 */
public class GradeTrackerGUI extends JFrame {
    private GradeTracker gradeTracker;
    private JTextArea displayArea;
    private JTextField studentNameField;
    private JTextField gradeField;
    private JComboBox<String> studentComboBox;

    public GradeTrackerGUI() {
        gradeTracker = new GradeTracker();
        initializeGUI();
    }

    /**
     * Initialize the GUI components
     */
    private void initializeGUI() {
        setTitle("Student Grade Tracker");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setSize(800, 700);
        setLocationRelativeTo(null);
        setResizable(true);

        // Main panel
        JPanel mainPanel = new JPanel(new BorderLayout(10, 10));
        mainPanel.setBorder(BorderFactory.createEmptyBorder(10, 10, 10, 10));

        // Top panel for input
        JPanel inputPanel = createInputPanel();
        mainPanel.add(inputPanel, BorderLayout.NORTH);

        // Center panel for display
        displayArea = new JTextArea();
        displayArea.setEditable(false);
        displayArea.setFont(new Font("Monospaced", Font.PLAIN, 12));
        JScrollPane scrollPane = new JScrollPane(displayArea);
        mainPanel.add(scrollPane, BorderLayout.CENTER);

        // Bottom panel for buttons
        JPanel buttonPanel = createButtonPanel();
        mainPanel.add(buttonPanel, BorderLayout.SOUTH);

        add(mainPanel);
        setVisible(true);
        displayWelcomeMessage();
    }

    /**
     * Create the input panel
     */
    private JPanel createInputPanel() {
        JPanel panel = new JPanel();
        panel.setLayout(new BoxLayout(panel, BoxLayout.Y_AXIS));
        panel.setBorder(BorderFactory.createTitledBorder("Input Section"));

        // Student name input
        JPanel namePanel = new JPanel(new FlowLayout(FlowLayout.LEFT));
        namePanel.add(new JLabel("Student Name:"));
        studentNameField = new JTextField(15);
        namePanel.add(studentNameField);
        JButton addStudentBtn = new JButton("Add Student");
        addStudentBtn.addActionListener(e -> addNewStudent());
        namePanel.add(addStudentBtn);
        panel.add(namePanel);

        // Grade input
        JPanel gradePanel = new JPanel(new FlowLayout(FlowLayout.LEFT));
        gradePanel.add(new JLabel("Select Student:"));
        studentComboBox = new JComboBox<>();
        gradePanel.add(studentComboBox);
        gradePanel.add(new JLabel("Grade (0-100):"));
        gradeField = new JTextField(5);
        gradePanel.add(gradeField);
        JButton addGradeBtn = new JButton("Add Grade");
        addGradeBtn.addActionListener(e -> addGradeToStudent());
        gradePanel.add(addGradeBtn);
        panel.add(gradePanel);

        return panel;
    }

    /**
     * Create the button panel
     */
    private JPanel createButtonPanel() {
        JPanel panel = new JPanel(new FlowLayout(FlowLayout.CENTER, 10, 10));
        panel.setBorder(BorderFactory.createTitledBorder("Actions"));

        JButton displayAllBtn = new JButton("Display All Students");
        displayAllBtn.addActionListener(e -> displayAllStudents());
        panel.add(displayAllBtn);

        JButton summaryBtn = new JButton("Show Summary Report");
        summaryBtn.addActionListener(e -> showSummaryReport());
        panel.add(summaryBtn);

        JButton clearBtn = new JButton("Clear Display");
        clearBtn.addActionListener(e -> displayArea.setText(""));
        panel.add(clearBtn);

        JButton exitBtn = new JButton("Exit");
        exitBtn.addActionListener(e -> System.exit(0));
        panel.add(exitBtn);

        return panel;
    }

    /**
     * Add a new student
     */
    private void addNewStudent() {
        String name = studentNameField.getText().trim();
        if (name.isEmpty()) {
            displayArea.setText("Error: Student name cannot be empty!");
            return;
        }

        if (gradeTracker.addStudent(name)) {
            displayArea.setText("✓ Student \"" + name + "\" added successfully!");
            studentNameField.setText("");
            updateStudentComboBox();
        } else {
            displayArea.setText("✗ Student \"" + name + "\" already exists!");
        }
    }

    /**
     * Add a grade to a student
     */
    private void addGradeToStudent() {
        if (studentComboBox.getItemCount() == 0) {
            displayArea.setText("Error: No students available. Please add a student first.");
            return;
        }

        String studentName = (String) studentComboBox.getSelectedItem();
        String gradeStr = gradeField.getText().trim();

        if (gradeStr.isEmpty()) {
            displayArea.setText("Error: Please enter a grade.");
            return;
        }

        try {
            double grade = Double.parseDouble(gradeStr);
            if (grade < 0 || grade > 100) {
                displayArea.setText("Error: Grade must be between 0 and 100.");
                return;
            }

            if (gradeTracker.addGradeToStudent(studentName, grade)) {
                displayArea.setText("✓ Grade " + grade + " added to " + studentName + " successfully!");
                gradeField.setText("");
            } else {
                displayArea.setText("✗ Could not add grade. Maximum grades reached.");
            }
        } catch (NumberFormatException e) {
            displayArea.setText("Error: Please enter a valid number.");
        }
    }

    /**
     * Display all students
     */
    private void displayAllStudents() {
        StringBuilder sb = new StringBuilder();
        sb.append("--- ALL STUDENTS ---\n\n");
        java.util.ArrayList<Student> students = gradeTracker.getAllStudents();

        if (students.isEmpty()) {
            sb.append("No students in the system.");
        } else {
            for (int i = 0; i < students.size(); i++) {
                sb.append((i + 1)).append(". ").append(students.get(i)).append("\n");
            }
        }
        displayArea.setText(sb.toString());
    }

    /**
     * Show summary report
     */
    private void showSummaryReport() {
        displayArea.setText(gradeTracker.generateSummaryReport());
    }

    /**
     * Update the student combo box
     */
    private void updateStudentComboBox() {
        studentComboBox.removeAllItems();
        for (Student student : gradeTracker.getAllStudents()) {
            studentComboBox.addItem(student.getName());
        }
    }

    /**
     * Display welcome message
     */
    private void displayWelcomeMessage() {
        displayArea.setText("Welcome to Student Grade Tracker!\n\n" +
                           "Instructions:\n" +
                           "1. Enter a student name and click 'Add Student'\n" +
                           "2. Select the student and enter a grade (0-100)\n" +
                           "3. Click 'Add Grade' to save the grade\n" +
                           "4. Use 'Display All Students' to view all students\n" +
                           "5. Use 'Show Summary Report' for statistics");
    }

    /**
     * Main method to run the GUI
     */
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> new GradeTrackerGUI());
    }
}
