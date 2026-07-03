"""
Student Management System - Model Module
Defines Student class with validation and grade calculation
"""

import re
from datetime import datetime


class Student:
    """Student class to represent a single student record"""
    
    def __init__(self, student_id, name, email, phone, age):
        """
        Initialize a student object
        
        Args:
            student_id: Unique student identifier
            name: Student's full name
            email: Student's email address
            phone: Student's phone number
            age: Student's age
        
        Raises:
            ValueError: If any validation fails
        """
        self.student_id = self._validate_id(student_id)
        self.name = self._validate_name(name)
        self.email = self._validate_email(email)
        self.phone = self._validate_phone(phone)
        self.age = self._validate_age(age)
        self.marks = {}  # Dictionary to store subject marks
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    @staticmethod
    def _validate_id(student_id):
        """Validate student ID"""
        try:
            sid = int(student_id)
            if sid <= 0:
                raise ValueError("Student ID must be a positive number")
            return sid
        except ValueError:
            raise ValueError("Student ID must be a valid positive integer")
    
    @staticmethod
    def _validate_name(name):
        """Validate student name"""
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string")
        if len(name.strip()) < 2:
            raise ValueError("Name must be at least 2 characters long")
        if not name.replace(" ", "").isalpha():
            raise ValueError("Name can only contain letters and spaces")
        return name.strip()
    
    @staticmethod
    def _validate_email(email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            raise ValueError("Invalid email format. Use format: example@domain.com")
        return email.lower()
    
    @staticmethod
    def _validate_phone(phone):
        """Validate phone number (10 digits)"""
        phone_str = str(phone).strip()
        if not phone_str.isdigit() or len(phone_str) != 10:
            raise ValueError("Phone number must be exactly 10 digits")
        return phone_str
    
    @staticmethod
    def _validate_age(age):
        """Validate age"""
        try:
            age_int = int(age)
            if age_int < 5 or age_int > 100:
                raise ValueError("Age must be between 5 and 100")
            return age_int
        except ValueError:
            raise ValueError("Age must be a valid integer between 5 and 100")
    
    @staticmethod
    def _validate_marks(marks):
        """Validate marks value (0-100)"""
        try:
            marks_float = float(marks)
            if marks_float < 0 or marks_float > 100:
                raise ValueError("Marks must be between 0 and 100")
            return marks_float
        except ValueError:
            raise ValueError("Marks must be a valid number between 0 and 100")
    
    def add_marks(self, subject, marks):
        """
        Add marks for a subject
        
        Args:
            subject: Subject name
            marks: Marks obtained (0-100)
        
        Raises:
            ValueError: If validation fails
        """
        subject = subject.strip().lower()
        if not subject:
            raise ValueError("Subject name cannot be empty")
        
        validated_marks = self._validate_marks(marks)
        self.marks[subject] = validated_marks
    
    def get_average(self):
        """Calculate average marks across all subjects"""
        if not self.marks:
            return 0.0
        return sum(self.marks.values()) / len(self.marks)
    
    def calculate_grade(self):
        """Calculate letter grade based on average marks"""
        average = self.get_average()
        
        if average >= 90:
            return 'A+'
        elif average >= 80:
            return 'A'
        elif average >= 70:
            return 'B'
        elif average >= 60:
            return 'C'
        elif average >= 50:
            return 'D'
        elif average >= 0:
            return 'F'
        return 'N/A'
    
    def get_details(self):
        """Return complete student details as dictionary"""
        return {
            'student_id': self.student_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'age': self.age,
            'marks': self.marks,
            'average': round(self.get_average(), 2),
            'grade': self.calculate_grade(),
            'created_at': self.created_at
        }
    
    def __str__(self):
        """String representation of student"""
        return f"ID: {self.student_id} | Name: {self.name} | Email: {self.email} | Grade: {self.calculate_grade()}"
    
    def __repr__(self):
        """Representation for debugging"""
        return f"Student(id={self.student_id}, name='{self.name}', grade={self.calculate_grade()})"
