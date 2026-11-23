shopping_list =["apple","banana","box","pen"]
print(shopping_list)

shopping_list.append("mango")


print(shopping_list)

shopping_list.remove("box")
print(shopping_list)



if "banana" in shopping_list:
    print("banana is present in the list")
    
print(len(shopping_list))


for i in shopping_list:
    print(i)
    
    
for i, item in enumerate(shopping_list, start=1):
    print(f"{i}. {item}")  
        

    
    
    

