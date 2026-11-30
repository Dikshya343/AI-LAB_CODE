#2 handling multiple  error:;

try:
    a = int(input("enter a number:"))
    b = int(input("enter a divisor:"))
    result = a / b
    print(f"result : {result}")
except ZeroDivisionError:
    print("cant divide by zero")
    
except ValueError:
    print("please enter a valid number")
    
except Exception as e:
    print(f"unexcepted error : {e}")           
