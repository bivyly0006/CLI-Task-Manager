import sys
import json

FILE_NAME = "tasks.json"



def load_tasks():
   try:
      with open(FILE_NAME, "r") as file:
        tasks = json.load(file)
        return tasks
   except FileNotFoundError:
      return[]
   except json.JSONDecodeError:
      return[]
   

def save_tasks(tasks):
   with open(FILE_NAME, "w") as file:
      json.dump(tasks, file, indent=4)
   
   



def add_task(title):
    tasks = load_tasks()
    if not tasks:
       new_id = 1
    else:
       new_id = max(task["id"] for task in tasks) + 1  

    new_task = {
       "id" : new_id,
       "title" : title,
       "completed" : False
    } 

    tasks.append(new_task)
    save_tasks(tasks) 
    print("Task added successfully.")   
    


def list_tasks():
    tasks = load_tasks()

    if not tasks:
       print("No tasks available")
       return
    for task in tasks:
       
       if task["completed"]:
          status = "[X]"
       else:
          status = "[ ]"
       print(status, task["id"], task["title"])
    

def mark_done(task_id):
    tasks = load_tasks()

    for task in tasks:
       if task["id"] == task_id:
          task["completed"] = True
          save_tasks(tasks)
          print(task["title"], "marked done")
          return
    print("Task not found")
    

def delete_task(task_id):
    tasks = load_tasks()
    updated_tasks = []

    for task in tasks:
       if task["id"] != task_id:
          updated_tasks.append(task)
    save_tasks(updated_tasks)   
    if len(updated_tasks) == len(tasks):
       print("Task not deleted")
    else:
       print("Task successfully deleted")   
    

def main():
 if len(sys.argv)<2:
    print ("Provide command")
    sys.exit()
 command = sys.argv[1]
 
 if command == "add":
     if len(sys.argv) < 3:
        print("Provide task title")
     else:
        title = " ".join(sys.argv[2:])
        add_task(title)
 elif command == "list":
     list_tasks()
 elif command == "done":
     if len(sys.argv)<3:
        print("Provide task ID")
     else:
        try:
         task_id = int(sys.argv[2])
        except ValueError:
           print("Task ID must be a number")
           return
        mark_done(task_id)
 elif command == "delete":
     if len(sys.argv)<3:
        print("Provide task ID")
     else:
        try:
         task_id = int(sys.argv[2])
        except ValueError:
           print("Task ID must be a number")
           return
        delete_task(task_id)
 else:
    print("Invalid command!") 
 

if __name__ == "__main__":
    main()
