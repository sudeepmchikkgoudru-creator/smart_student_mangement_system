"""
Smart Student Management System - Main Module
Menu-driven console application
"""

from service import StudentManagement


class StudentManagementUI:
    """User interface for Student Management System"""
    
    def __init__(self):
        """Initialize the UI and load student management service"""
        self.service = StudentManagement('data.txt')
    
    def display_header(self):
        """Display application header"""
        print("\n" + "="*60)
        print("       SMART STUDENT MANAGEMENT SYSTEM")
        print("="*60 + "\n")
    
    def display_menu(self):
        """Display main menu options"""
        print("\n" + "-"*60)
        print("MAIN MENU")
        print("-"*60)
        print("1.  Add New Student")
        print("2.  View All Students")
        print("3.  Search Student by ID")
        print("4.  Search Student by Name")
        print("5.  Search Student by Email")
        print("6.  Add Marks for Student")
        print("7.  View Student Performance")
        print("8.  Update Student Information")
        print("9.  Delete Student")
        print("10. Sort Students")
        print("11. Filter Students")
        print("12. Performance Report")
        print("13. Exit")
        print("-"*60)
    
    def get_input(self, prompt):
        """Get user input with error handling"""
        try:
            return input(prompt).strip()
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")
            return None
    
    def add_new_student(self):
        """Add a new student to the system"""
        print("\n" + "="*60)
        print("ADD NEW STUDENT")
        print("="*60)
        
        try:
            student_id = self.get_input("Enter Student ID (unique positive integer): ")
            if student_id is None:
                return
            
            name = self.get_input("Enter Student Name: ")
            if name is None:
                return
            
            email = self.get_input("Enter Email Address: ")
            if email is None:
                return
            
            phone = self.get_input("Enter Phone Number (10 digits): ")
            if phone is None:
                return
            
            age = self.get_input("Enter Age: ")
            if age is None:
                return
            
            student = self.service.add_student(student_id, name, email, phone, age)
            print(f"\n✓ Student added successfully!")
            print(f"  Student ID: {student.student_id}")
            print(f"  Name: {student.name}")
            print(f"  Email: {student.email}")
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def view_all_students(self):
        """Display all students"""
        print("\n" + "="*60)
        print("ALL STUDENTS")
        print("="*60)
        
        try:
            students = self.service.view_all_students()
            print(f"\nTotal Students: {len(students)}\n")
            
            for i, student in enumerate(students, 1):
                avg = round(student.get_average(), 2)
                print(f"{i}. {student}")
                print(f"   Average: {avg} | Subjects: {len(student.marks)}")
            
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    def search_by_id(self):
        """Search student by ID"""
        print("\n" + "="*60)
        print("SEARCH STUDENT BY ID")
        print("="*60)
        
        try:
            student_id = self.get_input("\nEnter Student ID: ")
            if student_id is None:
                return
            
            student = self.service.search_by_id(student_id)
            self._display_student_details(student)
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def search_by_name(self):
        """Search students by name"""
        print("\n" + "="*60)
        print("SEARCH STUDENTS BY NAME")
        print("="*60)
        
        try:
            name = self.get_input("\nEnter Name (or part of name): ")
            if name is None:
                return
            
            students = self.service.search_by_name(name)
            print(f"\nFound {len(students)} student(s):\n")
            
            for i, student in enumerate(students, 1):
                avg = round(student.get_average(), 2)
                print(f"{i}. {student}")
                print(f"   Average: {avg}\n")
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def search_by_email(self):
        """Search student by email"""
        print("\n" + "="*60)
        print("SEARCH STUDENT BY EMAIL")
        print("="*60)
        
        try:
            email = self.get_input("\nEnter Email Address: ")
            if email is None:
                return
            
            student = self.service.search_by_email(email)
            self._display_student_details(student)
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def add_marks(self):
        """Add marks for a student"""
        print("\n" + "="*60)
        print("ADD MARKS FOR STUDENT")
        print("="*60)
        
        try:
            student_id = self.get_input("\nEnter Student ID: ")
            if student_id is None:
                return
            
            # Verify student exists
            student = self.service.search_by_id(student_id)
            print(f"\nAdding marks for: {student.name}")
            
            subject = self.get_input("Enter Subject Name: ")
            if subject is None:
                return
            
            marks = self.get_input("Enter Marks (0-100): ")
            if marks is None:
                return
            
            self.service.add_marks(student_id, subject, marks)
            
            # Get updated student
            updated_student = self.service.search_by_id(student_id)
            print(f"\n✓ Marks added successfully!")
            print(f"  Subject: {subject}")
            print(f"  Marks: {marks}")
            print(f"  Current Average: {round(updated_student.get_average(), 2)}")
            print(f"  Current Grade: {updated_student.calculate_grade()}")
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def view_performance(self):
        """View student performance"""
        print("\n" + "="*60)
        print("VIEW STUDENT PERFORMANCE")
        print("="*60)
        
        try:
            student_id = self.get_input("\nEnter Student ID: ")
            if student_id is None:
                return
            
            student = self.service.search_by_id(student_id)
            details = student.get_details()
            
            print(f"\n{'='*60}")
            print(f"PERFORMANCE REPORT - {student.name.upper()}")
            print(f"{'='*60}")
            print(f"Student ID: {details['student_id']}")
            print(f"Email: {details['email']}")
            print(f"Phone: {details['phone']}")
            print(f"Age: {details['age']}")
            print(f"Joined: {details['created_at']}")
            
            if details['marks']:
                print(f"\n{'Subject':<20} {'Marks':>10}")
                print("-"*30)
                for subject, marks in details['marks'].items():
                    print(f"{subject.title():<20} {marks:>10.2f}")
                print("-"*30)
                print(f"{'Average':<20} {details['average']:>10.2f}")
                print(f"{'Grade':<20} {details['grade']:>10}")
            else:
                print("\nNo marks added yet.")
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def update_student(self):
        """Update student information"""
        print("\n" + "="*60)
        print("UPDATE STUDENT INFORMATION")
        print("="*60)
        
        try:
            student_id = self.get_input("\nEnter Student ID: ")
            if student_id is None:
                return
            
            student = self.service.search_by_id(student_id)
            print(f"\nCurrent Information:")
            print(f"  Name: {student.name}")
            print(f"  Email: {student.email}")
            print(f"  Phone: {student.phone}")
            print(f"  Age: {student.age}")
            
            print(f"\nEnter new values (press Enter to skip):")
            name = self.get_input("New Name: ")
            if name is None:
                return
            
            email = self.get_input("New Email: ")
            if email is None:
                return
            
            phone = self.get_input("New Phone: ")
            if phone is None:
                return
            
            age = self.get_input("New Age: ")
            if age is None:
                return
            
            # Only update if new value is provided
            updated_student = self.service.update_student(
                student_id,
                name if name else None,
                email if email else None,
                phone if phone else None,
                age if age else None
            )
            
            print(f"\n✓ Student updated successfully!")
            print(f"  Name: {updated_student.name}")
            print(f"  Email: {updated_student.email}")
            print(f"  Phone: {updated_student.phone}")
            print(f"  Age: {updated_student.age}")
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def delete_student(self):
        """Delete a student"""
        print("\n" + "="*60)
        print("DELETE STUDENT")
        print("="*60)
        
        try:
            student_id = self.get_input("\nEnter Student ID to delete: ")
            if student_id is None:
                return
            
            # Verify student exists first
            student = self.service.search_by_id(student_id)
            
            confirm = self.get_input(f"\nAre you sure you want to delete {student.name}? (yes/no): ")
            if confirm and confirm.lower() in ['yes', 'y']:
                deleted_name = self.service.delete_student(student_id)
                print(f"\n✓ Student '{deleted_name}' deleted successfully!")
            else:
                print("\n✗ Deletion cancelled.")
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def sort_students_menu(self):
        """Display sorting options"""
        print("\n" + "="*60)
        print("SORT STUDENTS")
        print("="*60)
        print("1. Sort by Name (A-Z)")
        print("2. Sort by Grade (A+ to F)")
        print("3. Sort by Average Marks (Highest to Lowest)")
        print("4. Back to Main Menu")
        print("-"*60)
        
        choice = self.get_input("Enter choice (1-4): ")
        if choice is None:
            return
        
        try:
            if choice == '1':
                students = self.service.sort_students_by_name()
                print("\nStudents sorted by Name:\n")
                for i, student in enumerate(students, 1):
                    print(f"{i}. {student.name} (ID: {student.student_id})")
            
            elif choice == '2':
                students = self.service.sort_students_by_grade()
                print("\nStudents sorted by Grade:\n")
                for i, student in enumerate(students, 1):
                    avg = round(student.get_average(), 2)
                    print(f"{i}. {student.name} | Grade: {student.calculate_grade()} | Avg: {avg}")
            
            elif choice == '3':
                students = self.service.sort_students_by_marks()
                print("\nStudents sorted by Average Marks:\n")
                for i, student in enumerate(students, 1):
                    avg = round(student.get_average(), 2)
                    print(f"{i}. {student.name} | Avg: {avg} | Grade: {student.calculate_grade()}")
            
            elif choice == '4':
                return
            
            else:
                print("\n✗ Invalid choice. Please try again.")
        
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    def filter_students_menu(self):
        """Display filtering options"""
        print("\n" + "="*60)
        print("FILTER STUDENTS")
        print("="*60)
        print("1. Filter by Grade")
        print("2. Filter by Marks Range")
        print("3. Back to Main Menu")
        print("-"*60)
        
        choice = self.get_input("Enter choice (1-3): ")
        if choice is None:
            return
        
        try:
            if choice == '1':
                grade = self.get_input("\nEnter Grade (A+, A, B, C, D, F): ")
                if grade:
                    students = self.service.filter_by_grade(grade)
                    print(f"\nStudents with grade {grade.upper()}:\n")
                    for i, student in enumerate(students, 1):
                        avg = round(student.get_average(), 2)
                        print(f"{i}. {student.name} (ID: {student.student_id}) | Avg: {avg}")
            
            elif choice == '2':
                min_marks = self.get_input("\nEnter Minimum Average Marks (0-100): ")
                if min_marks is None:
                    return
                
                max_marks = self.get_input("Enter Maximum Average Marks (0-100): ")
                if max_marks is None:
                    return
                
                students = self.service.filter_by_marks_range(min_marks, max_marks)
                print(f"\nStudents with average marks between {min_marks} and {max_marks}:\n")
                for i, student in enumerate(students, 1):
                    avg = round(student.get_average(), 2)
                    print(f"{i}. {student.name} (ID: {student.student_id}) | Avg: {avg} | Grade: {student.calculate_grade()}")
            
            elif choice == '3':
                return
            
            else:
                print("\n✗ Invalid choice. Please try again.")
        
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    def performance_report(self):
        """Display overall performance report"""
        print("\n" + "="*60)
        print("PERFORMANCE REPORT")
        print("="*60)
        
        try:
            report = self.service.get_performance_report()
            
            print(f"\nTotal Students: {report['total_students']}")
            print(f"Class Average: {report['class_average']}")
            print(f"Highest Average: {report['highest_average']}")
            print(f"Lowest Average: {report['lowest_average']}")
            
            print(f"\nGrade Distribution:")
            print("-"*30)
            for grade, count in report['grade_distribution'].items():
                if count > 0:
                    percentage = (count / report['total_students']) * 100
                    print(f"  {grade}: {count} students ({percentage:.1f}%)")
            
            print(f"\nTop 5 Students:")
            print("-"*30)
            for i, student in enumerate(report['top_students'], 1):
                print(f"  {i}. {student['name']} (ID: {student['id']}) - {student['average']}")
            
            print(f"\nBottom 5 Students:")
            print("-"*30)
            for i, student in enumerate(report['bottom_students'], 1):
                print(f"  {i}. {student['name']} (ID: {student['id']}) - {student['average']}")
            
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    def _display_student_details(self, student):
        """Display detailed information for a single student"""
        details = student.get_details()
        
        print(f"\n{'='*60}")
        print(f"STUDENT DETAILS - {student.name.upper()}")
        print(f"{'='*60}")
        print(f"Student ID: {details['student_id']}")
        print(f"Email: {details['email']}")
        print(f"Phone: {details['phone']}")
        print(f"Age: {details['age']}")
        print(f"Joined: {details['created_at']}")
        
        if details['marks']:
            print(f"\n{'Subject':<20} {'Marks':>10}")
            print("-"*30)
            for subject, marks in details['marks'].items():
                print(f"{subject.title():<20} {marks:>10.2f}")
            print("-"*30)
            print(f"{'Average':<20} {details['average']:>10.2f}")
            print(f"{'Grade':<20} {details['grade']:>10}")
        else:
            print("\nNo marks added yet.")
    
    def run(self):
        """Main application loop"""
        self.display_header()
        
        while True:
            self.display_menu()
            choice = self.get_input("Enter your choice (1-13): ")
            
            if choice is None:
                continue
            
            try:
                if choice == '1':
                    self.add_new_student()
                
                elif choice == '2':
                    self.view_all_students()
                
                elif choice == '3':
                    self.search_by_id()
                
                elif choice == '4':
                    self.search_by_name()
                
                elif choice == '5':
                    self.search_by_email()
                
                elif choice == '6':
                    self.add_marks()
                
                elif choice == '7':
                    self.view_performance()
                
                elif choice == '8':
                    self.update_student()
                
                elif choice == '9':
                    self.delete_student()
                
                elif choice == '10':
                    self.sort_students_menu()
                
                elif choice == '11':
                    self.filter_students_menu()
                
                elif choice == '12':
                    self.performance_report()
                
                elif choice == '13':
                    print("\n" + "="*60)
                    print("Thank you for using Smart Student Management System!")
                    print("="*60 + "\n")
                    break
                
                else:
                    print("\n✗ Invalid choice. Please enter a number between 1 and 13.")
            
            except Exception as e:
                print(f"\n✗ Unexpected error: {e}")


if __name__ == "__main__":
    app = StudentManagementUI()
    app.run()
