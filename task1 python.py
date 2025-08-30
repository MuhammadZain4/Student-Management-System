import json
class Student_Management_System:
    def __init__(self, filename='SMSS.json'):   
        self.students = []
        self.filename = filename
        self.load_data()  

    def save_data(self):
        with open(self.filename, 'w') as f:
            json.dump(self.students, f, indent=4)

    def load_data(self):
        try:
            with open(self.filename, 'r') as f:
                self.students = json.load(f)
        except FileNotFoundError:
            self.students = []

    def add_student(self):
        roll_no = int(input("Enter roll number: "))
        name = input("Enter name: ")
        marks = []
        for i in range(3):
            m = float(input(f"Enter marks for subject {i+1}: "))
            marks.append(m)
        student_record = {"roll_no": roll_no, "name": name, "marks": marks}
        self.students.append(student_record)
        print("Student record added successfully!")
        self.save_data()

    def view_students(self):
        if not self.students:
            print("No student records found!")
        else:
            print("All Students:")
            for student in self.students:
                print('Roll No:', student['roll_no'])
                print('Name:', student['name'])
                print('Marks:', student['marks'])

    def search_roll_no(self):
        search_roll_no = int(input("\nEnter roll number for searching: "))
        for student in self.students:
            if student["roll_no"] == search_roll_no:
                print("Student Found:")
                print("Roll No:", student["roll_no"])
                print("Name:", student["name"])
                print("Marks:", student["marks"])
                self.calculate_grade(student["marks"])
                return
        print("Student not found!")

    def calculate_grade(self, marks):
        avg = sum(marks) / len(marks)
        print("Average Marks:", avg)
        if avg >= 90:
            grade = "A"
        elif avg >= 80:
            grade = "B"
        elif avg >= 70:
            grade = "C"
        elif avg >= 60:
            grade = "D"
        else:
            grade = "Fail"
        print("Grade:", grade)


# Menu System
system = Student_Management_System()

while True:
    print("\n--- Student Management System Menu ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll No")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        system.add_student()
    elif choice == "2":
        system.view_students()
    elif choice == "3":
        system.search_roll_no()
    elif choice == "4":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
