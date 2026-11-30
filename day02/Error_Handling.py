#1 handling single error:

try:

   division = 5 % 0
except ZeroDivisionError:
   print("cant diivide by zero")
   
   
print("program ended")   
