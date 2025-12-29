from datetime import datetime
import random

EASTER_EGG_TASKS = [
    "debug the bugs (not the code kind 🐛)",
    "refactor life decisions",
    "push to production on a Friday (live dangerously)",
    "git commit -m 'fixed stuff'",
    "stack overflow research session"
]

def add_task(tasks, description, due_date):
    """Add a new task"""
    task = {
        "id": len(tasks) + 1,
        "description": description,
        "due_date": due_date,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    tasks.append(task)
    
    # Easter egg: special message for certain task names
    if "coffee" in description.lower():
        return "☕ Task added! Remember: code doesn't work without coffee."
    elif "bug" in description.lower():
        return "🐛 Task added! It's not a bug, it's an undocumented feature!"
    elif any(word in description.lower() for word in ["deadline", "urgent", "asap"]):
        return "⏰ Task added! Deadline detected. Panic mode: ACTIVATED."
    
    return "✓ Task added successfully!"

def list_tasks(tasks):
    """List all tasks"""
    if not tasks:
        return "No tasks found. Time to add some... or take a break! 🎉"
    
    output = "\n📋 Your Tasks:\n" + "=" * 50 + "\n"
    for task in tasks:
        status = "✓" if task["completed"] else "○"
        output += f"{status} [{task['id']}] {task['description']}\n"
        output += f"    Due: {task['due_date']}\n"
    
    # Easter egg: check if user has 42 tasks
    if len(tasks) == 42:
        output += "\n🌌 You have 42 tasks - the answer to life, universe, and everything!\n"
    
    return output

def remove_task(tasks, task_id):
    """Remove a task by ID"""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(i)
            # Easter egg: celebration for removing tasks
            messages = [
                "🎊 Task deleted! One less thing to worry about!",
                "💨 Poof! Task is gone. Magic? No, just Python.",
                "🗑️ Task removed! Marie Kondo would be proud.",
                "✨ Task eliminated! Your todo list thanks you."
            ]
            return random.choice(messages)
    return "❌ Task not found. Did it already escape?"

def complete_task(tasks, task_id):
    """Mark a task as completed"""
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                return "🤔 This task is already completed. Overachiever!"
            task["completed"] = True
            task["completed_at"] = datetime.now().isoformat()
            
            # Easter egg: special celebrations
            celebrations = [
                "🎉 Task completed! You're crushing it!",
                "⭐ Done! Take a victory lap around your desk!",
                "🏆 Task complete! Achievement unlocked!",
                "💪 Finished! You absolute legend!",
                "🚀 Task completed! To infinity and beyond!"
            ]
            return random.choice(celebrations)
    return "❌ Task not found. Are you sure it exists?"

def get_secret_command():
    """Easter egg: hidden command"""
    return """
    🎮 SECRET COMMANDS DISCOVERED! 🎮
    
    Try adding these special tasks:
    - "take a break" - Wise advice
    - "procrastinate" - Honest work
    - "imposter syndrome" - Relatable content
    - Any task with "coffee" - Caffeinated wisdom
    - Any task with "bug" - Developer humor
    
    Or complete exactly 5 tasks to unlock a surprise! ✨
    """