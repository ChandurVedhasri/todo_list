import os
import json
from datetime import datetime

class CuteTodoList:
    def __init__(self, filename="todo_list.json"):
        self.filename = filename
        self.tasks = self.load_tasks()
        self.colors = {
            'pink': '\033[95m',
            'blue': '\033[94m',
            'green': '\033[92m',
            'yellow': '\033[93m',
            'red': '\033[91m',
            'end': '\033[0m'
        }
        
    def load_tasks(self):
        """Load tasks from file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    return json.load(file)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def save_tasks(self):
        """Save tasks to file"""
        with open(self.filename, 'w') as file:
            json.dump(self.tasks, file, indent=4)
    
    def color_text(self, text, color):
        """Add color to text"""
        return f"{self.colors[color]}{text}{self.colors['end']}"
    
    def display_header(self):
        """Display cute header"""
        print("\n" + "🎀" * 25)
        print(self.color_text("🌈  CUTE TO-DO LIST MANAGER  🌈", 'pink'))
        print("🎀" * 25)
        print(self.color_text(f"📅 Today is: {datetime.now().strftime('%A, %B %d, %Y')}", 'blue'))
        print()
    
    def display_menu(self):
        """Display the main menu"""
        print(self.color_text("🌸 What would you like to do? 🌸", 'yellow'))
        print(self.color_text("1. 📝 Add a new task", 'green'))
        print(self.color_text("2. 👀 View all tasks", 'blue'))
        print(self.color_text("3. ✅ Mark task as completed", 'green'))
        print(self.color_text("4. 🗑️  Delete a task", 'red'))
        print(self.color_text("5. 📊 Show statistics", 'pink'))
        print(self.color_text("6. 💾 Save and exit", 'yellow'))
        print()
    
    def add_task(self):
        """Add a new task"""
        print(self.color_text("\n🎯 Let's add a new task!", 'pink'))
        task_description = input(self.color_text("📖 What's the task? ", 'blue')).strip()
        
        if task_description:
            task = {
                'id': len(self.tasks) + 1,
                'description': task_description,
                'completed': False,
                'created_at': datetime.now().strftime('%Y-%m-%d %H:%M'),
                'completed_at': None
            }
            self.tasks.append(task)
            self.save_tasks()
            print(self.color_text(f"✅ Yay! Task '{task_description}' added successfully! 🎉", 'green'))
        else:
            print(self.color_text("❌ Oops! Task description can't be empty!", 'red'))
    
    def view_tasks(self):
        """Display all tasks"""
        if not self.tasks:
            print(self.color_text("\n🎉 Your to-do list is empty! Time to relax! 🌟", 'yellow'))
            return
        
        print(self.color_text("\n📋 Your Tasks:", 'blue'))
        print("-" * 50)
        
        for task in self.tasks:
            status = self.color_text("✅ Completed", 'green') if task['completed'] else self.color_text("⏳ Pending", 'yellow')
            emoji = "✅" if task['completed'] else "📌"
            print(f"{emoji} {task['id']}. {task['description']}")
            print(f"   📅 Created: {task['created_at']}")
            if task['completed'] and task['completed_at']:
                print(f"   🎯 Completed: {task['completed_at']}")
            print(f"   📊 Status: {status}")
            print("-" * 50)
    
    def mark_completed(self):
        """Mark a task as completed"""
        self.view_tasks()
        if not self.tasks:
            return
        
        try:
            task_id = int(input(self.color_text("\n🎯 Enter the task number to mark as completed: ", 'blue')))
            task = next((t for t in self.tasks if t['id'] == task_id), None)
            
            if task:
                if not task['completed']:
                    task['completed'] = True
                    task['completed_at'] = datetime.now().strftime('%Y-%m-%d %H:%M')
                    self.save_tasks()
                    print(self.color_text(f"🎉 Great job! Task '{task['description']}' completed! 🏆", 'green'))
                else:
                    print(self.color_text("ℹ️  This task is already completed!", 'yellow'))
            else:
                print(self.color_text("❌ Task not found! Please check the task number.", 'red'))
        except ValueError:
            print(self.color_text("❌ Please enter a valid number!", 'red'))
    
    def delete_task(self):
        """Delete a task"""
        self.view_tasks()
        if not self.tasks:
            return
        
        try:
            task_id = int(input(self.color_text("\n🗑️  Enter the task number to delete: ", 'red')))
            task = next((t for t in self.tasks if t['id'] == task_id), None)
            
            if task:
                self.tasks = [t for t in self.tasks if t['id'] != task_id]
                # Reassign IDs
                for i, task in enumerate(self.tasks, 1):
                    task['id'] = i
                self.save_tasks()
                print(self.color_text(f"🗑️  Task deleted successfully! ✨", 'green'))
            else:
                print(self.color_text("❌ Task not found! Please check the task number.", 'red'))
        except ValueError:
            print(self.color_text("❌ Please enter a valid number!", 'red'))
    
    def show_statistics(self):
        """Show cute statistics"""
        if not self.tasks:
            print(self.color_text("\n📊 No tasks yet! Add some tasks to see statistics! 🌟", 'yellow'))
            return
        
        total_tasks = len(self.tasks)
        completed_tasks = sum(1 for task in self.tasks if task['completed'])
        pending_tasks = total_tasks - completed_tasks
        completion_rate = (completed_tasks / total_tasks) * 100 if total_tasks > 0 else 0
        
        print(self.color_text("\n📊 Your Progress Report:", 'pink'))
        print("📈" * 20)
        print(f"📋 Total tasks: {self.color_text(str(total_tasks), 'blue')}")
        print(f"✅ Completed: {self.color_text(str(completed_tasks), 'green')}")
        print(f"⏳ Pending: {self.color_text(str(pending_tasks), 'yellow')}")
        print(f"🎯 Completion rate: {self.color_text(f'{completion_rate:.1f}%', 'pink')}")
        
        if completion_rate == 100:
            print(self.color_text("🎉 Amazing! You've completed all tasks! 🌟", 'green'))
        elif completion_rate >= 75:
            print(self.color_text("💪 You're doing great! Keep it up! ✨", 'yellow'))
        elif completion_rate >= 50:
            print(self.color_text("👍 Good progress! You can do it! 🌈", 'blue'))
        else:
            print(self.color_text("🌱 Every journey starts with a single step! 🌟", 'pink'))
        print("📈" * 20)
    
    def run(self):
        """Main application loop"""
        print(self.color_text("\n✨ Welcome to your Cute To-Do List! ✨", 'pink'))
        print(self.color_text("Let's make productivity fun! 🎀", 'yellow'))
        
        while True:
            self.display_header()
            self.display_menu()
            
            choice = input(self.color_text("🎀 Enter your choice (1-6): ", 'pink')).strip()
            
            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.mark_completed()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.show_statistics()
            elif choice == '6':
                self.save_tasks()
                print(self.color_text("\n💾 Your tasks have been saved!", 'green'))
                print(self.color_text("👋 Thank you for using Cute To-Do List! Have a wonderful day! 🌈", 'pink'))
                print(self.color_text("✨ Come back soon! 🎀", 'yellow'))
                break
            else:
                print(self.color_text("❌ Oops! Please enter a number between 1-6!", 'red'))
            
            # Pause before continuing
            input(self.color_text("\n👆 Press Enter to continue...", 'blue'))

def main():
    """Main function to run the application"""
    try:
        todo_app = CuteTodoList()
        todo_app.run()
    except KeyboardInterrupt:
        print(self.color_text("\n\n👋 Goodbye! Thanks for using Cute To-Do List! 🌈", 'pink'))
    except Exception as e:
        print(self.color_text(f"\n❌ Oops! Something went wrong: {e}", 'red'))

if __name__ == "__main__":
    main()