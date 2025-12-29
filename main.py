from storage import load_tasks, save_tasks
from task import add_task, list_tasks, remove_task, complete_task, get_secret_command

def print_menu():
    """Display the main menu"""
    print("\n" + "=" * 50)
    print("📝 TODO LIST MANAGER")
    print("=" * 50)
    print("1. Add a task")
    print("2. List all tasks")
    print("3. Remove a task")
    print("4. Complete a task")
    print("5. Exit")
    print("secret. ??? (Easter egg hint!)")
    print("=" * 50)

def main():
    """Main application loop"""
    tasks = load_tasks()
    completed_count = sum(1 for t in tasks if t["completed"])
    
    print("🎯 Welcome to Todo List Manager!")
    print("💡 Tip: Try typing 'secret' as a command...")
    
    # Easter egg: Check if user completed exactly 5 tasks
    if completed_count == 5:
        print("\n🎊 ACHIEVEMENT UNLOCKED: 'High Five!' 🎊")
        print("You've completed exactly 5 tasks. You deserve a break!\n")
    
    while True:
        print_menu()
        choice = input("\nEnter your choice: ").strip().lower()
        
        # Easter egg: hidden command
        if choice == "secret":
            print(get_secret_command())
            continue
        
        # Easter egg: fun responses to procrastination
        if choice in ["later", "tomorrow", "never"]:
            print("😄 Nice try! But these tasks won't complete themselves!")
            continue
        
        if choice == "1":
            description = input("Task description: ").strip()
            
            # Easter egg: special tasks
            if description.lower() == "take a break":
                print("🌴 Wise choice! But first, add your real tasks. 😉")
                continue
            elif description.lower() == "procrastinate":
                print("😂 Honesty is admirable! But let's add something productive instead.")
                continue
            elif "imposter syndrome" in description.lower():
                print("💙 You're doing great! We all feel this way sometimes.")
                print("Now let's add that task (you've got this!):")
                description = input("Task description: ").strip()
            
            due_date = input("Due date (YYYY-MM-DD): ").strip()
            message = add_task(tasks, description, due_date)
            print(message)
            save_tasks(tasks)
            
        elif choice == "2":
            print(list_tasks(tasks))
            
        elif choice == "3":
            try:
                task_id = int(input("Task number to remove: "))
                message = remove_task(tasks, task_id)
                print(message)
                save_tasks(tasks)
            except ValueError:
                print("❌ Please enter a valid number!")
                
        elif choice == "4":
            try:
                task_id = int(input("Task number to complete: "))
                message = complete_task(tasks, task_id)
                print(message)
                save_tasks(tasks)
            except ValueError:
                print("❌ Please enter a valid number!")
                
        elif choice == "5":
            print("\n👋 Thanks for using Todo List Manager!")
            print("🎯 Remember: Done is better than perfect!")
            save_tasks(tasks)
            break
            
        else:
            print("❌ Invalid choice. Try again!")

if __name__ == "__main__":
    main()