class Student:
        
    
    def __init__(self,name, house, varsta):
        self.name = name
        self.house = house
        self.vasta = 0
        
    def __str__(self):
        print(f"name: {self.name}")
        
        
    
def get_student( ):
    name = input("Introduceti numele studentului: ")
    house = input("Introduceti prenumele studentului: ")
    varsta  = int(input("Introduceti varsta student: "))
    print("\n")
    return Student(name, house, varsta)
        
    def print_student(self):
        print(f"Name is: {self.student['name']}")
        print(f"Prenume este: {self.student['prenume']}")
        print(f"Varsta este: {self.student['varsta']}")
    
    
def main():
    student = Student() 
    student.get_student()
    student.print_student()        
 
            
if __name__ == "__main__":
    main()
    
  