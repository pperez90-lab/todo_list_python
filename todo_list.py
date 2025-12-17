tasks = []

# Print welcome message
print("Welcome to the To-do List Application!")

# Print message indicating what the user can do
print("From here, you can add, view, and remove tasks from your to-do list.")


#Define user menu functions

def user_menu():
    #Print the user menu options
    print("\n--- To-Do List Menu ---")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Delete a task")
    print("4. Quit")
    print("------------------------")
    
    
def add_task():
    #function to add a task to the to-do list
    task = input("Enter the task you want to add: ")
    tasks.append(task)
    print(f'Task "{task}" added to the list.')
    
def view_tasks():
    #function to view all tasks in the to-do list
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
            
def delete_task():
    #function to delete a task from the to-do list
    if not tasks:
        print("Your to-do list is empty. No tasks to delete.")
        return
    
    view_tasks()
    try:
        choice = input("Enter the number of the task you want to delete: ").strip()
        task_num = int(choice)
        
        index = task_num - 1
        
        if 0 <= index < len(tasks):
            removed_task = tasks.pop(index)
            print(f'Task "{removed_task}" has been deleted from the list.')
        else:
            print(f"Invalid task number. Please try again. Enter a number between 1 and {len(tasks)}.")
            
    except ValueError:
        print("Invalid input. Please enter a valid task number.")
        
    except Exception as e:
        print(f"An error occurred: {e}")
        

def main():
    #function to run the main loop of the to-do list application
    while True:
        user_menu()
        
        try:
            choice = input("Enter your choice (1-4): ").strip()
            
            if choice == '1':
                add_task()
            elif choice == '2':
                view_tasks()
            elif choice == '3':
                delete_task()
            elif choice == '4':
                print("Exiting the To-do List Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 4.")
                
                
        except KeyboardInterrupt:
            print("\nExiting the To-do List Application. Goodbye!")
            break
        
        except Exception as e:
            print(f"An error occurred: {e}")
if __name__ == "__main__":
    main()
    
    