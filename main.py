tasks_list=[]


def convertTo_integer(duration):
    while True:
        value=input(duration).strip()
        try:
            new_value=int(value)
            if new_value>0:
                return new_value
            print("Time should be greater that 0.")
        except ValueError:
            print("Invalid Input.Please try again.")


def get_valid_input(prompt):
    while True:
        value=input(prompt).strip()
        if value:
            return value
        print("The input can't be empty.")

def generate_next_id(tasks_list):
    if not tasks_list:
        return 1
    highest_id=max(task["id"] for task in tasks_list)
    return highest_id+1

def add_task(tasks_list):
    title=get_valid_input("Enter the title of the task: ")
    category=get_valid_input("Enter the subject category of the task:: ")

    while True:
        priority=get_valid_input("Enter the priority('low','medium','high'): ").lower()
        if priority in ('low','medium','high'):
            break
        print("Priority must be 'low','medium','high'.")

    time_required=convertTo_integer("Enter the time duration of the task:")
    task_id=generate_next_id(tasks_list)
    record={
        'id':task_id,
        'title':title,
        'category':category,
        'priority':priority,
        'time_required':time_required,
        'status':'pending'
    }
    tasks_list.append(record)
    print(f"Task {task_id} added succesfully.")


def display_task(tasks_list):
    if not tasks_list:
        print("You have no assigned tasks.")
    else:
        for task in tasks_list:
            for key,value in task.items():
                print(f"{key}:{value}")
            print("---------")


def main():
    while True:
        print("*"*10,"TASK TRACKER","*"*10)
        print("\n")
        print("1.Add tasks.")
        print("2.Display all tasks.")
        print("3.Exit the application.")
        choice=input("Enter the choice: ")

        match(choice):
            case "1":
                add_task(tasks_list)
            case "2":
                display_task(tasks_list)
            case "3":
                return
            case _:
                print("Invalid Choice.")

       
if __name__=="__main__":
    main()        
          
