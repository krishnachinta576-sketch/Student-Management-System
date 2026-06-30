
# STUDENT MANAGEMENT MINI PROJECT

class Student:
    student_dictionary = {}
    school_name = "XYZ"

    def __init__(self):
        self.rollno = input("\n\tEnter the student roll Number: ")
        self.name = input("\n\tEnter the Student Name: ")
        self.phoneno = input("\n\tEnter the Student phone number: ")
        self.address = input("\n\tEnter the Student Address: ")
        student_class = input("\tEnter the Student class [ex: 1 2 3 4 5 6 7 8]")

        if student_class in StudentClass.classes:
            StudentClass.classes[student_class].studentList.append(self)
        else:
            new_class = StudentClass(student_class)
            new_class.studentList.append(self)
            StudentClass.classes[student_class] = new_class
        
        self.student_class = StudentClass.classes[student_class]

        print("\n Student added successfully")
        self.getStudent()

    def getStudent(self):
        print("\n.....STUDENT DETAILS....\n")
        print("\t Roll Number", self.rollno)
        print("\tName: ",self.name)
        print("\tPhone Number:",self.phoneno)
        print("\taddress:",self.address)
        print("\tclass:",self.student_class.name)
    def updateStudent(self):
        print("\t\tselect option to update student details\n")
        print("\t\t1) To change Student Name")
        print("\t\t2) To change student phone number")
        print("\t\t3) To change student Address")
        print("\t\t4) To change student class\n")
        option = input("\t\t Enter any above given option: ")
        print()

        if option in ["1","2","3",'4']:
            if option =="1":
                self.name = input("\t\tEnter the Student new name: ")
                print("\n\t\t Student name changed successfully\n")
            elif option =="2":
                self.phoneno=input("\t\tEnter the Student new phone number: ")
                print("\n\t\tStudent phone number changed successfully")
            elif option =="3":
                self.address = input("\t\tEnter the Student New Address: ")
                print("\n\t\tStudent Address changed successfully")

            else:
                new_class = input("\t\tEnter the Student new class name: ")
                self.student_class.studentList.remove(self)
                try:
                    self.studet_class = StudentClass.classes[new_class]
                    self.student_class.studentList.append(self)
                except:
                    addClass = StudentClass(new_class)
                    self.student_class = addClass
                    addClass.studentList.append(self)
                print("\n\t\tStudent class changed successfully")

            self.getStudent()
        else:
            print("\n\t\tYou have choosen wrong option")
    @classmethod
    def updateSchoolName(cls,new_school_name):
        cls.school_name = new_school_name
    @classmethod
    def getTotalStudentsCount(cls):
        return len(cls.student_dictionary)

class StudentClass:

    classes = {}   
    def __init__(self,name):
        self.name = name
        StudentClass.classes[name] = self
        self.studentList = []   

def main():
    print(f"Welcome To {Student.school_name} XYZ School......\n")
    print("\t1) To Get Student Details")
    print("\t2) To Add New Student")
    print("\t3) To Remove Student")
    print("\t4) To Update Student Details")
    print("\t5) To Update School Name")
    print("\t6) To Get Number of Students in School")
    print("\t7) To Get All Student Details")
    print("\t8) To Get Any Class Student Details")

    option = input("Enter any above given option: ")
    print()

    if option =="1":
        roll_no = input("\tEnter the Roll Number of a Student: ")
        try:
            Student.student_dictionary[roll_no].getStudent()
        except:
            print("\t you have entered the wrong roll number")
    elif option =="2":
        new_student = Student()
        Student.student_dictionary[new_student.rollno]=new_student
    elif option =="3":
        roll_no = input("\t Enter the Roll Number of a student: ")
        try:
            student = Student.student_dictionary.pop(roll_no)
            student.student_class.studentList.remove(student)
            print("\t\t","",roll_no,"","Student deleted successfully")
        except:
            print("\t\tNo Student there to delete")

    elif option =="4":
        roll_no = input("\tEnter the Roll Number of a student: ")
        print()
        try:
            Student.student_dictionary[roll_no].updateStudent()
        except:
            print("\n\t\t You have entered wrong roll number")
    elif option =="5":
        new_school_name = input("\t\tEnter the new school name: ")
        Student.updateSchoolName(new_school_name)
        print("School Name changed successfully")

    elif option == "6":
        print("Total Number of students in school:",Student.getTotalStudentsCount())
    elif option =="7":
        if Student.student_dictionary:
            print("Total number of students in school:",Student.getTotalStudentsCount())
            print("\n Total Student List with Details\n")
            for sNo,student in enumerate (Student.student_dictionary.values()):
                print("Student -",sNo+1)
                student.getStudent()
                print()
        else:
            print("\tNo Student there")
    elif option =="8":
        try:

            students = StudentClass.classes[input("\tEnter the class Name: ")]
            print("\nStudents of class-",students.name)
            print(f"\n Total Number of Students in class {students.name}: {len(students.studentList)}")
            print()
            for sNo,student in enumerate(Student.studentList):
                print("Student-",sNo+1)
                student.getStudent()
                print()
        except:
            print("\nYou entered wrong class name or no students there")
if __name__=="__main__":
    option = "y"
    while option == "y":
        main()
        option = input("\nDo you want to Continue[y/N?]")
        print()  
