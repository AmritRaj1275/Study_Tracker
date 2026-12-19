tasks_list=[]
next_id=1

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
        try:
            value=input(prompt).strip()
            if value:
                return value
        except ValueError:
            print("Input cannot be empty,Please try again.")

def add_task(tasks_list):
    title=get_valid_input("Enter the title of the task: ")
    category=get_valid_input("Enter the subject category of the task:: ")
    priority=get_valid_input("Enter the priority('low','medium','high'): ")
    time_required=convertTo_integer("Enter the time duration of the task:")
    record={
        'title':title,
        'category':category,
        'priority':priority,
        'time_required':time_required
    }
    tasks_list.append(record)
    next_id+=1


def display_task(tasks_list):
    pass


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
          
