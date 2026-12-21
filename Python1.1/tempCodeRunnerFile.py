   
def get_name():
    name = input("Name is:")
    return name

def get_house():
    house = input("House is is:")
    return house
    
def print_information(name = "Name", house = "house"):
    print(f"Name is {name}\nHouse is {house}")

def get_student():
    student = {}
    student["name"] = input("Name: ")
    student["house"] = input("Hause: ")
    return student
     

def main():
    
    student = get_student()
      
    print("Student;s house is: ",student['house'])
    
if __name__ == "__main__":
    main()    
