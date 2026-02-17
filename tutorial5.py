class StudentTranscript:
    uni_name = "Al-Khwarizmi"
    max_courseps = 6
    grade_point_map = {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0}
    def __init__(self, student_name, student_id, student_major):
        self.student_name = student_name
        self.student_id = student_id
        self.student_major = student_major
        self.completed_courses = []
    def add_course(self, course_name, credits, grade):
        if len(self.completed_courses) < 7:
            self.completed_courses.append([course_name, credits, grade])
            print("Added to all courses list")
    def calculate_gpa(self):
        


        
