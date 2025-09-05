from notCategorizedYet.Student import Student

DUMMY_DATABASE = "data.txt"

def runConsole():
    student = Student(0, "Gipsz jakab", 19, True)
    print(student.id)
    print(student.name)
    print(student.QAParok)
    print(student.saveValaszokToDB(DUMMY_DATABASE))


