class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []
    
    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
            print(f"✅ {grade} baho qo‘shildi")
        else:
            print("Xato: Baho 0-100 oralig‘ida bo‘lishi kerak")
    
    def average_grade(self):
        if not self.grades:
            return "Baholar hali yo‘q"
        avg = sum(self.grades) / len(self.grades)
        return round(avg, 2)

# Test
student = Student("Madina")
student.add_grade(85)
student.add_grade(92)
student.add_grade(78)
print(f"{student.name}ning o‘rtacha bahosi: {student.average_grade()}")
