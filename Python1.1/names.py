def inputName():
     
    numberOfNames = int( input("Enter how many names are you wanted to add in the list:"))
    names = []

    for numberOfName in range(numberOfNames):
        name = input("Name is: ")
        names.append(name)
    index = 0
    for name in sorted(names):
        print(name)
        index += 1
    
def main():
   # inputName()
    name = input("Name is: ")
    with open("name.txt", "a") as filed:
        filed.write(f"{name}, \n")
    
    with open("name.txt", "r") as file:
        lines = file.readlines()
        
    for line in lines:
        print(line)
    
    
if __name__ == "__main__":    
    main()
    