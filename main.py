tasks_list = []


def convert_to_minutes(prompt):
    while True:
        value = input(prompt).strip()

        try:
            parts = value.split(":")
            if len(parts) != 2:
                print("Invalid time. Use hours:minutes, for example 05:40.")
                continue

            hours_text, minutes_text = parts
            hours = int(hours_text)
            minutes = int(minutes_text)

            if hours < 0 or minutes < 0 or minutes >= 60:
                print("Invalid time. Use hours:minutes, for example 05:40.")
                continue

            total_minutes = (hours * 60) + minutes
            if total_minutes > 0:
                return total_minutes

            print("Time should be greater than 0.")
        except ValueError:
            print("Invalid input. Use hours:minutes, for example 05:40.")


def get_valid_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("The input can't be empty.")


def generate_next_id(tasks_list):
    if not tasks_list:
        return 1
    highest_id = max(task["id"] for task in tasks_list)
    return highest_id + 1


def find_id(tasks_list):
    while True:
        value = input("Enter the id: ").strip()
        try:
            search_id = int(value)
            if search_id <= 0:
                print("Search id should be greater than 0.")
                continue

            for task in tasks_list:
                if task.get("id") == search_id:
                    return search_id
            print("Cannot find a task with this ID.")
        except ValueError:
            print("Invalid input. Please try again.")


def format_time(total_minutes):
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f"{hours}:{minutes:02d}"


def add_task(tasks_list):
    title = get_valid_input("Enter the title of the task: ")
    category = get_valid_input("Enter the subject category of the task: ")

    while True:
        priority = get_valid_input(
            "Enter the priority ('low', 'medium', 'high'): "
        ).lower()
        if priority in ("low", "medium", "high"):
            break
        print("Priority must be 'low', 'medium', or 'high'.")

    time_required = convert_to_minutes(
        "Enter the time duration of the task (hr:min): "
    )
    task_id = generate_next_id(tasks_list)
    record = {
        "id": task_id,
        "title": title,
        "category": category,
        "priority": priority,
        "time_required": time_required,
        "status": "pending",
    }
    tasks_list.append(record)
    print(f"Task {task_id} added successfully.")


def display_task(tasks_list):
    if not tasks_list:
        print("You have no assigned tasks.")
        return

    for task in tasks_list:
        for key, value in task.items():
            if key == "time_required":
                value = format_time(value)
            print(f"{key}:{value}")
        print("---------")


def mark_task_completed(tasks_list):
    if not tasks_list:
        print("There are no tasks assigned.")
        return

    display_task(tasks_list)
    target_id = find_id(tasks_list)
    for task in tasks_list:
        if task.get("id") == target_id:
            task["status"] = "completed"
            print(f"Task #{target_id} is marked completed.")
            break


def delete_task(tasks_list):
    if not tasks_list:
        print("There are no tasks assigned.")
        return

    display_task(tasks_list)
    target_id = find_id(tasks_list)
    choice = input(
        "Are you sure you want to delete this task ('yes'/'no'): "
    ).strip().lower()

    if choice == "yes":
        for task in tasks_list:
            if task.get("id") == target_id:
                tasks_list.remove(task)
                print(f"Task with id:{target_id} is successfully deleted.")
                break
    else:
        print("Deletion canceled.")


def study_summary(tasks_list):
    if not tasks_list:
        print("No tasks to summarize.")
        return

    total_tasks = len(tasks_list)
    completed_task = sum(
        task.get("status") == "completed"
        for task in tasks_list
    )
    pending_task = sum(
        task.get("status") != "completed"
        for task in tasks_list
    )
    remaining_minutes = sum(
        task.get("time_required", 0)
        for task in tasks_list
        if task.get("status") != "completed"
    )

    completion_rate = (completed_task / total_tasks) * 100
    remaining_time = format_time(remaining_minutes)

    print(
        f"Total_tasks={total_tasks}\n"
        f"Completed_tasks={completed_task}\n"
        f"Completion_Rate={completion_rate:.1f}%\n"
        f"Remaining_tasks={pending_task}\n"
        f"Remaining_time={remaining_time}"
    )

    if pending_task == 0:
        print("All caught up.")


def main():
    while True:
        print("*" * 10, "TASK TRACKER", "*" * 10)
        print()
        print("1.Add tasks.")
        print("2.Display all tasks.")
        print("3.Mark a task completed.")
        print("4.Delete a task.")
        print("5.Study Summary.")
        print("6.Exit the application.")
        choice = input("\nEnter the choice: ").strip()

        match choice:
            case "1":
                add_task(tasks_list)
            case "2":
                display_task(tasks_list)
            case "3":
                mark_task_completed(tasks_list)
            case "4":
                delete_task(tasks_list)
            case "5":
                study_summary(tasks_list)
            case "6":
                return
            case _:
                print("Invalid Choice.")


if __name__ == "__main__":
    main()
