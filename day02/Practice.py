#01 . ask for notes


def get_note():
    note = input("enter your notes:")
    return note


#02. persist to file safely

def save_note(note):

        
  with open("notes.txt","w") as f:
           f.write(note +"\n")
           print("note saved successfully") 
    
#03 ask for filename

def read_note():
    filename = input("Enter filename to read: ")
    
    try:

    
        with open(filename, "r") as f:
            content = f.read()
            print("\nYour saved note:")
            print(content)       


#04 Exception Handling
    except FileNotFoundError:
        print("Sorry! File does not exist.")
        
        
#05 lastly

def repeat_note(note):
    try:
        times = int(input("How many times do you want to repeat the note? "))

        if times < 0:
            print("Please enter a positive number.")
            return

        for i in range(times):
            print(note)

    except ValueError:
        print("Invalid input! Please enter a valid number.")


# 6. Main function
def main():
    note = get_note()

    save_note(note)

    read_note()

    repeat_note(note)


# Program execution
if __name__ == "__main__":
    main()


        
    
