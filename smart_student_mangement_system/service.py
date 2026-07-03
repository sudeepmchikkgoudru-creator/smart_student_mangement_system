"""
Student Management System - Service Module
Handles business logic, data persistence, and CRUD operations
"""

import json
import os
from model import Student


class StudentManagement:
    """Service class to manage student records"""
    
    def __init__(self, data_file='data.txt'):
        """
        Initialize StudentManagement service
        
        Args:
            data_file: Path to JSON data file for persistence
        """
        self.data_file = data_file
        self.students = {}  # Dictionary to store students by ID
        self.load_data()
    
    def load_data(self):
        """Load student data from JSON file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as file:
                    data = json.load(file)
                    for student_data in data:
                        # Reconstruct Student objects
                        try:
                            student = Student(
                                student_data['student_id'],
                                student_data['name'],
                                student_data['email'],
                                student_data['phone'],
                                student_data['age']
                            )
                            # Restore marks
                            if 'marks' in student_data:
                                student.marks = student_data['marks']
                            if 'created_at' in student_data:
                                student.created_at = student_data['created_at']
                            
                            self.students[student.student_id] = student
                        except Exception as e:
                            print(f"Warning: Could not load student record: {e}")
        except json.JSONDecodeError:
            print("Warning: Data file corrupted. Starting fresh.")
            self.students = {}
        except Exception as e:
            print(f"Warning: Could not load data: {e}")
            self.students = {}
    
    def save_data(self):
        """Save student data to JSON file"""
        try:
            data = []
            for student in self.students.values():
                data.append(student.get_details())
            
            with open(self.data_file, 'w') as file:
                json.dump(data, file, indent=4)
        except Exception as e:
            raise Exception(f"Error saving data: {e}")
    
    def add_student(self, student_id, name, email, phone, age):
        """
        Add a new student
        
        Args:
            student_id: Unique student identifier
            name: Student's full name
            email: Student's email address
            phone: Student's phone number
            age: Student's age
        
        Raises:
            ValueError: If validation fails or ID already exists
        """
        try:
            # Check if student already exists
            if int(student_id) in self.students:
                raise ValueError(f"Student with ID {student_id} already exists!")
            
            # Create student object (validation happens in Student class)
            student = Student(student_id, name, email, phone, age)
            self.students[student.student_id] = student
            self.save_data()
            return student
        except ValueError as e:
            raise ValueError(f"Error adding student: {e}")
        except Exception as e:
            raise Exception(f"Unexpected error: {e}")
    
    def view_all_students(self):
        """Get all students"""
        if not self.students:
            raise Exception("No students found in the system")
        return list(self.students.values())
    
    def search_by_id(self, student_id):
        """
        Search student by ID
        
        Args:
            student_id: Student ID to search
        
        Raises:
            ValueError: If student not found
        """
        try:
            sid = int(student_id)
            if sid not in self.students:
                raise ValueError(f"Student with ID {sid} not found!")
            return self.students[sid]
        except ValueError as e:
            raise ValueError(str(e))
    
    def search_by_name(self, name):
        """
        Search students by name (partial match)
        
        Args:
            name: Name to search
        
        Raises:
            ValueError: If no students found
        """
        name_lower = name.strip().lower()
        results = [
            student for student in self.students.values()
            if name_lower in student.name.lower()
        ]
        
        if not results:
            raise ValueError(f"No students found with name containing '{name}'")
        return results
    
    def search_by_email(self, email):
        """
        Search student by email
        
        Args:
            email: Email address to search
        
        Raises:
            ValueError: If student not found
        """
        email_lower = email.strip().lower()
        for student in self.students.values():
            if student.email == email_lower:
                return student
        raise ValueError(f"No student found with email '{email}'")
    
    def add_marks(self, student_id, subject, marks):
        """
        Add marks for a student in a subject
        
        Args:
            student_id: Student ID
            subject: Subject name
            marks: Marks obtained (0-100)
        
        Raises:
            ValueError: If student not found or validation fails
        """
        try:
            student = self.search_by_id(student_id)
            student.add_marks(subject, marks)
            self.save_data()
        except ValueError as e:
            raise ValueError(str(e))
        except Exception as e:
            raise Exception(f"Error adding marks: {e}")
    
    def update_student(self, student_id, name=None, email=None, phone=None, age=None):
        """
        Update student information
        
        Args:
            student_id: Student ID
            name: New name (optional)
            email: New email (optional)
            phone: New phone (optional)
            age: New age (optional)
        
        Raises:
            ValueError: If student not found or validation fails
        """
        try:
            student = self.search_by_id(student_id)
            
            # Update only provided fields
            if name:
                student.name = Student._validate_name(name)
            if email:
                student.email = Student._validate_email(email)
            if phone:
                student.phone = Student._validate_phone(phone)
            if age:
                student.age = Student._validate_age(age)
            
            self.save_data()
            return student
        except ValueError as e:
            raise ValueError(str(e))
        except Exception as e:
            raise Exception(f"Error updating student: {e}")
    
    def delete_student(self, student_id):
        """
        Delete a student record
        
        Args:
            student_id: Student ID to delete
        
        Raises:
            ValueError: If student not found
        """
        try:
            sid = int(student_id)
            if sid not in self.students:
                raise ValueError(f"Student with ID {sid} not found!")
            
            name = self.students[sid].name
            del self.students[sid]
            self.save_data()
            return name
        except ValueError as e:
            raise ValueError(str(e))
        except Exception as e:
            raise Exception(f"Error deleting student: {e}")
    
    def get_student_performance(self, student_id):
        """
        Get detailed performance report for a student
        
        Args:
            student_id: Student ID
        
        Returns:
            Dictionary with performance details
        
        Raises:
            ValueError: If student not found
        """
        try:
            student = self.search_by_id(student_id)
            return student.get_details()
        except ValueError as e:
            raise ValueError(str(e))
    
    def sort_students_by_name(self):
        """Sort all students by name"""
        if not self.students:
            raise Exception("No students to sort")
        return sorted(self.students.values(), key=lambda s: s.name)
    
    def sort_students_by_grade(self):
        """Sort students by grade (descending) and then by average marks"""
        if not self.students:
            raise Exception("No students to sort")
        grade_order = {'A+': 0, 'A': 1, 'B': 2, 'C': 3, 'D': 4, 'F': 5, 'N/A': 6}
        return sorted(
            self.students.values(),
            key=lambda s: (grade_order.get(s.calculate_grade(), 7), -s.get_average())
        )
    
    def sort_students_by_marks(self):
        """Sort students by average marks (descending)"""
        if not self.students:
            raise Exception("No students to sort")
        return sorted(
            self.students.values(),
            key=lambda s: -s.get_average()
        )
    
    def filter_by_grade(self, grade):
        """
        Filter students by grade
        
        Args:
            grade: Grade to filter (A+, A, B, C, D, F)
        
        Returns:
            List of students with the specified grade
        
        Raises:
            ValueError: If invalid grade or no students found
        """
        valid_grades = ['A+', 'A', 'B', 'C', 'D', 'F']
        grade_upper = grade.strip().upper()
        
        if grade_upper not in valid_grades:
            raise ValueError(f"Invalid grade. Valid grades: {', '.join(valid_grades)}")
        
        results = [
            s for s in self.students.values()
            if s.calculate_grade() == grade_upper
        ]
        
        if not results:
            raise ValueError(f"No students found with grade {grade_upper}")
        return results
    
    def filter_by_marks_range(self, min_marks, max_marks):
        """
        Filter students by average marks range
        
        Args:
            min_marks: Minimum average marks
            max_marks: Maximum average marks
        
        Returns:
            List of students within marks range
        
        Raises:
            ValueError: If invalid range or no students found
        """
        try:
            min_m = float(min_marks)
            max_m = float(max_marks)
            
            if min_m < 0 or max_m > 100 or min_m > max_m:
                raise ValueError("Invalid range. Marks must be between 0-100 and min <= max")
            
            results = [
                s for s in self.students.values()
                if min_m <= s.get_average() <= max_m
            ]
            
            if not results:
                raise ValueError(f"No students found with average marks between {min_m} and {max_m}")
            return results
        except ValueError as e:
            raise ValueError(str(e))
    
    def get_performance_report(self):
        """
        Get comprehensive performance report for all students
        
        Returns:
            Dictionary with statistics
        
        Raises:
            Exception: If no students found
        """
        if not self.students:
            raise Exception("No students to generate report")
        
        total_students = len(self.students)
        all_averages = [s.get_average() for s in self.students.values()]
        
        report = {
            'total_students': total_students,
            'class_average': round(sum(all_averages) / total_students, 2),
            'highest_average': round(max(all_averages), 2),
            'lowest_average': round(min(all_averages), 2),
            'grade_distribution': self._get_grade_distribution(),
            'top_students': self._get_top_students(5),
            'bottom_students': self._get_bottom_students(5)
        }
        return report
    
    def _get_grade_distribution(self):
        """Get count of students in each grade"""
        distribution = {'A+': 0, 'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0, 'N/A': 0}
        for student in self.students.values():
            grade = student.calculate_grade()
            distribution[grade] += 1
        return distribution
    
    def _get_top_students(self, count=5):
        """Get top students by average marks"""
        sorted_students = self.sort_students_by_marks()
        return [
            {'name': s.name, 'id': s.student_id, 'average': round(s.get_average(), 2)}
            for s in sorted_students[:count]
        ]
    
    def _get_bottom_students(self, count=5):
        """Get bottom students by average marks"""
        sorted_students = self.sort_students_by_marks()
        return [
            {'name': s.name, 'id': s.student_id, 'average': round(s.get_average(), 2)}
            for s in sorted_students[-count:]
        ]
    
    def get_total_students(self):
        """Get total number of students"""
        return len(self.students)
