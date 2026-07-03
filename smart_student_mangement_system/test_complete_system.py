"""
Automated Test Suite for Smart Student Management System
Tests all functionalities and verifies correctness
"""

import os
import sys
from service import StudentManagement
from model import Student


class TestStudentManagementSystem:
    """Comprehensive test suite"""
    
    def __init__(self):
        """Initialize test suite"""
        self.test_data_file = 'test_data.txt'
        self.passed = 0
        self.failed = 0
    
    def cleanup(self):
        """Clean up test data file"""
        if os.path.exists(self.test_data_file):
            os.remove(self.test_data_file)
    
    def assert_equal(self, actual, expected, test_name):
        """Assert equality helper"""
        if actual == expected:
            print(f"✓ {test_name}")
            self.passed += 1
        else:
            print(f"✗ {test_name}")
            print(f"  Expected: {expected}, Got: {actual}")
            self.failed += 1
    
    def assert_true(self, condition, test_name):
        """Assert true helper"""
        if condition:
            print(f"✓ {test_name}")
            self.passed += 1
        else:
            print(f"✗ {test_name}")
            self.failed += 1
    
    def assert_raises(self, func, exception_type, test_name):
        """Assert exception raised helper"""
        try:
            func()
            print(f"✗ {test_name}")
            self.failed += 1
        except exception_type:
            print(f"✓ {test_name}")
            self.passed += 1
        except Exception as e:
            print(f"✗ {test_name} - Wrong exception: {type(e).__name__}")
            self.failed += 1
    
    def test_student_creation(self):
        """Test 1: Student Creation and Validation"""
        print("\n" + "="*60)
        print("TEST 1: STUDENT CREATION AND VALIDATION")
        print("="*60)
        
        # Valid student creation
        try:
            student = Student(101, "John Doe", "john@example.com", "9876543210", 20)
            self.assert_equal(student.student_id, 101, "Student ID assigned correctly")
            self.assert_equal(student.name, "John Doe", "Student name assigned correctly")
            self.assert_equal(student.email, "john@example.com", "Student email assigned correctly")
        except Exception as e:
            print(f"✗ Valid student creation failed: {e}")
            self.failed += 1
        
        # Invalid ID (zero)
        self.assert_raises(
            lambda: Student(0, "Jane", "jane@example.com", "9876543210", 20),
            ValueError,
            "Rejects zero student ID"
        )
        
        # Invalid name (too short)
        self.assert_raises(
            lambda: Student(102, "A", "a@example.com", "9876543210", 20),
            ValueError,
            "Rejects name with less than 2 characters"
        )
        
        # Invalid email format
        self.assert_raises(
            lambda: Student(103, "Bob", "invalidemail", "9876543210", 20),
            ValueError,
            "Rejects invalid email format"
        )
        
        # Invalid phone (not 10 digits)
        self.assert_raises(
            lambda: Student(104, "Charlie", "charlie@example.com", "12345", 20),
            ValueError,
            "Rejects phone number not equal to 10 digits"
        )
        
        # Invalid age (out of range)
        self.assert_raises(
            lambda: Student(105, "Diana", "diana@example.com", "9876543210", 150),
            ValueError,
            "Rejects age above 100"
        )
    
    def test_marks_and_grades(self):
        """Test 2: Marks Entry and Grade Calculation"""
        print("\n" + "="*60)
        print("TEST 2: MARKS ENTRY AND GRADE CALCULATION")
        print("="*60)
        
        student = Student(201, "Emma Smith", "emma@example.com", "9876543211", 19)
        
        # Add valid marks
        try:
            student.add_marks("Mathematics", 85)
            student.add_marks("English", 90)
            student.add_marks("Science", 78)
            self.assert_equal(len(student.marks), 3, "All marks added successfully")
        except Exception as e:
            print(f"✗ Adding marks failed: {e}")
            self.failed += 1
        
        # Test average calculation
        expected_avg = (85 + 90 + 78) / 3
        self.assert_equal(round(student.get_average(), 2), round(expected_avg, 2), "Average calculated correctly")
        
        # Test grade calculation
        self.assert_equal(student.calculate_grade(), "A", "Grade A assigned for 84.33 average")
        
        # Invalid marks (above 100)
        self.assert_raises(
            lambda: student.add_marks("History", 105),
            ValueError,
            "Rejects marks above 100"
        )
        
        # Invalid marks (negative)
        self.assert_raises(
            lambda: student.add_marks("History", -5),
            ValueError,
            "Rejects negative marks"
        )
        
        # Test grade boundaries
        student2 = Student(202, "Frank", "frank@example.com", "9876543212", 20)
        student2.add_marks("Sub1", 95)
        self.assert_equal(student2.calculate_grade(), "A+", "Grade A+ for 95 average")
        
        student3 = Student(203, "Grace", "grace@example.com", "9876543213", 20)
        student3.add_marks("Sub1", 45)
        self.assert_equal(student3.calculate_grade(), "F", "Grade F for 45 average")
    
    def test_crud_operations(self):
        """Test 3: CRUD Operations"""
        print("\n" + "="*60)
        print("TEST 3: CRUD OPERATIONS")
        print("="*60)
        
        self.cleanup()
        service = StudentManagement(self.test_data_file)
        
        # CREATE - Add students
        try:
            student1 = service.add_student(301, "Alice Johnson", "alice@example.com", "9876543214", 18)
            self.assert_equal(service.get_total_students(), 1, "Student added to system")
            
            student2 = service.add_student(302, "Bob Wilson", "bob@example.com", "9876543215", 19)
            self.assert_equal(service.get_total_students(), 2, "Second student added")
        except Exception as e:
            print(f"✗ Create operation failed: {e}")
            self.failed += 1
        
        # READ - View all students
        try:
            all_students = service.view_all_students()
            self.assert_equal(len(all_students), 2, "View all students works")
        except Exception as e:
            print(f"✗ Read operation failed: {e}")
            self.failed += 1
        
        # UPDATE - Modify student
        try:
            updated = service.update_student(301, name="Alice Brown")
            self.assert_equal(updated.name, "Alice Brown", "Student name updated")
        except Exception as e:
            print(f"✗ Update operation failed: {e}")
            self.failed += 1
        
        # DELETE - Remove student
        try:
            deleted_name = service.delete_student(302)
            self.assert_equal(service.get_total_students(), 1, "Student deleted from system")
        except Exception as e:
            print(f"✗ Delete operation failed: {e}")
            self.failed += 1
    
    def test_search_operations(self):
        """Test 4: Search Operations"""
        print("\n" + "="*60)
        print("TEST 4: SEARCH OPERATIONS")
        print("="*60)
        
        self.cleanup()
        service = StudentManagement(self.test_data_file)
        
        # Add test data
        service.add_student(401, "Charlie Davis", "charlie@example.com", "9876543216", 20)
        service.add_student(402, "Charlotte Lee", "charlotte@example.com", "9876543217", 19)
        service.add_student(403, "David Brown", "david@example.com", "9876543218", 21)
        
        # Search by ID
        try:
            student = service.search_by_id(401)
            self.assert_equal(student.name, "Charlie Davis", "Search by ID works")
        except Exception as e:
            print(f"✗ Search by ID failed: {e}")
            self.failed += 1
        
        # Search by name (partial)
        try:
            results = service.search_by_name("Char")
            self.assert_equal(len(results), 2, "Partial name search returns correct count")
        except Exception as e:
            print(f"✗ Search by name failed: {e}")
            self.failed += 1
        
        # Search by email
        try:
            student = service.search_by_email("david@example.com")
            self.assert_equal(student.student_id, 403, "Search by email works")
        except Exception as e:
            print(f"✗ Search by email failed: {e}")
            self.failed += 1
        
        # Search non-existent student
        self.assert_raises(
            lambda: service.search_by_id(999),
            ValueError,
            "Search for non-existent ID raises error"
        )
    
    def test_sorting_operations(self):
        """Test 5: Sorting Operations"""
        print("\n" + "="*60)
        print("TEST 5: SORTING OPERATIONS")
        print("="*60)
        
        self.cleanup()
        service = StudentManagement(self.test_data_file)
        
        # Add students with different marks
        s1 = service.add_student(501, "Zara", "zara@example.com", "9876543219", 20)
        s1.add_marks("Math", 95)
        service.save_data()
        
        s2 = service.add_student(502, "Alice", "alice@example.com", "9876543220", 20)
        s2.add_marks("Math", 85)
        service.save_data()
        
        s3 = service.add_student(503, "Bob", "bob@example.com", "9876543221", 20)
        s3.add_marks("Math", 75)
        service.save_data()
        
        # Sort by name
        try:
            sorted_by_name = service.sort_students_by_name()
            names = [s.name for s in sorted_by_name]
            self.assert_equal(names, ["Alice", "Bob", "Zara"], "Sort by name works correctly")
        except Exception as e:
            print(f"✗ Sort by name failed: {e}")
            self.failed += 1
        
        # Sort by marks (highest first)
        try:
            sorted_by_marks = service.sort_students_by_marks()
            marks = [s.get_average() for s in sorted_by_marks]
            is_descending = marks == sorted(marks, reverse=True)
            self.assert_true(is_descending, "Sort by marks works in descending order")
        except Exception as e:
            print(f"✗ Sort by marks failed: {e}")
            self.failed += 1
    
    def test_filtering_operations(self):
        """Test 6: Filtering Operations"""
        print("\n" + "="*60)
        print("TEST 6: FILTERING OPERATIONS")
        print("="*60)
        
        self.cleanup()
        service = StudentManagement(self.test_data_file)
        
        # Add students with different grades
        s1 = service.add_student(601, "Student A", "a@example.com", "9876543222", 20)
        s1.add_marks("Math", 95)
        service.save_data()
        
        s2 = service.add_student(602, "Student B", "b@example.com", "9876543223", 20)
        s2.add_marks("Math", 85)
        service.save_data()
        
        s3 = service.add_student(603, "Student C", "c@example.com", "9876543224", 20)
        s3.add_marks("Math", 45)
        service.save_data()
        
        # Filter by grade
        try:
            grade_a = service.filter_by_grade("A")
            self.assert_equal(len(grade_a), 1, "Filter by grade A returns correct count")
        except Exception as e:
            print(f"✗ Filter by grade failed: {e}")
            self.failed += 1
        
        # Filter by marks range
        try:
            range_80_100 = service.filter_by_marks_range(80, 100)
            self.assert_equal(len(range_80_100), 2, "Filter by marks range returns correct count")
        except Exception as e:
            print(f"✗ Filter by marks range failed: {e}")
            self.failed += 1
    
    def test_performance_report(self):
        """Test 7: Performance Report"""
        print("\n" + "="*60)
        print("TEST 7: PERFORMANCE REPORT")
        print("="*60)
        
        self.cleanup()
        service = StudentManagement(self.test_data_file)
        
        # Add students with marks
        s1 = service.add_student(701, "Report Test 1", "rt1@example.com", "9876543225", 20)
        s1.add_marks("Math", 90)
        service.save_data()
        
        s2 = service.add_student(702, "Report Test 2", "rt2@example.com", "9876543226", 20)
        s2.add_marks("Math", 80)
        service.save_data()
        
        # Generate report
        try:
            report = service.get_performance_report()
            self.assert_equal(report['total_students'], 2, "Report shows correct total students")
            self.assert_equal(report['class_average'], 85.0, "Report calculates class average correctly")
        except Exception as e:
            print(f"✗ Performance report failed: {e}")
            self.failed += 1
    
    def test_data_persistence(self):
        """Test 8: Data Persistence"""
        print("\n" + "="*60)
        print("TEST 8: DATA PERSISTENCE")
        print("="*60)
        
        self.cleanup()
        
        # Create and save data
        service1 = StudentManagement(self.test_data_file)
        service1.add_student(801, "Persist Test", "persist@example.com", "9876543227", 20)
        
        # Load data in new instance
        service2 = StudentManagement(self.test_data_file)
        try:
            student = service2.search_by_id(801)
            self.assert_equal(student.name, "Persist Test", "Data persisted to file correctly")
        except Exception as e:
            print(f"✗ Data persistence failed: {e}")
            self.failed += 1
    
    def test_duplicate_id_prevention(self):
        """Test 9: Duplicate ID Prevention"""
        print("\n" + "="*60)
        print("TEST 9: DUPLICATE ID PREVENTION")
        print("="*60)
        
        self.cleanup()
        service = StudentManagement(self.test_data_file)
        
        service.add_student(901, "First Student", "first@example.com", "9876543228", 20)
        
        # Try to add duplicate ID
        self.assert_raises(
            lambda: service.add_student(901, "Duplicate", "dup@example.com", "9876543229", 20),
            ValueError,
            "System rejects duplicate student ID"
        )
    
    def test_invalid_input_handling(self):
        """Test 10: Invalid Input Handling"""
        print("\n" + "="*60)
        print("TEST 10: INVALID INPUT HANDLING")
        print("="*60)
        
        service = StudentManagement('test_invalid.txt')
        
        # Invalid student creation inputs
        self.assert_raises(
            lambda: service.add_student("abc", "Name", "email@example.com", "9876543230", 20),
            ValueError,
            "Rejects non-integer student ID"
        )
        
        self.assert_raises(
            lambda: service.add_student(1001, "", "email@example.com", "9876543231", 20),
            ValueError,
            "Rejects empty name"
        )
        
        self.assert_raises(
            lambda: service.add_student(1002, "Name", "invalidemail", "9876543232", 20),
            ValueError,
            "Rejects invalid email"
        )
        
        self.cleanup()
    
    def run_all_tests(self):
        """Run all tests"""
        print("\n" + "="*60)
        print("SMART STUDENT MANAGEMENT SYSTEM - TEST SUITE")
        print("="*60)
        
        self.test_student_creation()
        self.test_marks_and_grades()
        self.test_crud_operations()
        self.test_search_operations()
        self.test_sorting_operations()
        self.test_filtering_operations()
        self.test_performance_report()
        self.test_data_persistence()
        self.test_duplicate_id_prevention()
        self.test_invalid_input_handling()
        
        # Summary
        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60)
        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")
        print(f"Total:  {self.passed + self.failed}")
        print("="*60 + "\n")
        
        if self.failed == 0:
            print("✓ ALL TESTS PASSED!")
        else:
            print(f"✗ {self.failed} TESTS FAILED")
        
        self.cleanup()


if __name__ == "__main__":
    tester = TestStudentManagementSystem()
    tester.run_all_tests()
