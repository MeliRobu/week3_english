"""
Step 2: Persistent creation (Write/Append)

Implement a function that asks the user for their "Daily Blocker." Use the with open() statement in Append (a) mode to save this string to database.txt.

Step 3: Data retrieval (Read)

Create a "Fetch" feature. Use a for loop or .readlines() to read the file and display all saved blockers in the Terminal.

Step 4: Error handling and logic

Use if/else logic to check if the file exists before reading. If the user tries to overwrite the file accidentally, the script must provide a warning in the console.

Step 5: English practice

In a comment block at the end of your code, complete the following tasks:

Protocol selection: Write 3 sentences explaining which channel (Slack, Email, or Jira) you would use to report a file error. Use the 3-C Rule (Clear, Concise, Courteous).
Example: "I will reach out to the team via Slack because the issue is an immediate blocker."
Vocabulary integration: Write a short paragraph describing your script's logic using the terms: Fetch, Overwrite, Persistence, and Reach out.

"""
from pathlib import Path

data_file= Path("database.txt")

def daily_blocker():
    answer= input("\nWrite your daily blocker: ")
    return answer
if data_file.exists():
    print("!!!!-- WARNING --!!!!\nThis file exists, the data that you will type is going to be appended not overwritten.")
    with open("database.txt", 'a') as file:
        file.write("DAILY BLOCKER:\n")
    with open("database.txt", 'a', encoding= "utf-8") as file:
        file.write(f"{daily_blocker()}\n")
def read_feature():
    try: 
        read_file = int(input("\nDo you want to watch the file?\n1.Yes\n2.No \nSelect a number : "))
        match read_file:
            case 1:
                if data_file.exists():
                    with open ("database.txt", 'r',encoding= "utf-8") as file:
                        for line in file:
                            print (line.strip())
                else:
                    print("***This file does not exist, nothing to read***")
                return read_file
            case 2:
                print("\nYour information was saved")
                return read_file
            case _:
                print("\nIncorrect choise")
                read_feature()
    except ValueError:
        print("\nYou had to insert a number")
        read_feature()
    
read_feature()