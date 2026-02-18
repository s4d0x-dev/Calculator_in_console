import sys
import modules.lib_if_elif as mathLib

MSG = "Welcome to the Console Calculator!\n" 
VERSION = "Version: 2.0.0\n" 
LICENSE = "License: AGPLv3 License\n" 
DESCRIPTION = "Description: A simple console-based calculator that performs basic arithmetic operations.\n" 

def data_entry():
    try:
        print(MSG)
        print(VERSION)
        a = int(input("1st operand: ")) 
        b = int(input("2nd operand: "))
        c = input("Select the Operator(+ - * /): ")

        if c == "+" or c == "-" or c == "/" or c == "*":
             if c == "+":
                 mathLib.sum(a, b, c)
             elif c == "-":
                 mathLib.sub(a, b, c)
             elif c == "*":
                 mathLib.mul(a, b, c)
             elif c == "/":
                 mathLib.div(a, b, c)
        else:
            print("Enter a valid operator (+, -, *, /):")
            data_entry() 
    except ValueError:
        print("Please enter valid integers.")
        data_entry()  
    except Exception as e0:
        print(e0)
        data_entry()
    except KeyboardInterrupt:
        print("\nSIGINT: The Program Exited by Ctrl+C")
        sys.exit(0)

data_entry()

