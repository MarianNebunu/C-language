# My First program in pytho\

from MyFirstProgram import MyPrint, test   
import statistics
import sys
 
def hello(to):
    print(f"Hello: {to}")

def Square(base, exponent):
    return pow(base, exponent)   



def main():
    for arg in sys.argv[:-5]:
        print("Hello there", arg)
    
    
main()