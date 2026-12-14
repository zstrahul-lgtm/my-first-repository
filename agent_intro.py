
# LESSON 15: Python Variables, Data Types, input() & f-strings
# Building the Backend Engine for Rahul's Tech & AI Journey

# 1. Four Core Data Types (No const/let needed in Python!)
builder_name = "Rahul Kumar Shah"        # str (Text)
lessons_completed = 14                   # int (Whole number)
confidence_score = 98.5                  # float (Decimal number)
is_building_ai = True                    # bool (Capital T in True / False)

# 2. Check Data Types with type()
print("--- SYSTEM BOOT CHECK ---")
print("Name Type:", type(builder_name))
print("Lessons Type:", type(lessons_completed))
print("Score Type:", type(confidence_score))
print("AI Mode Type:", type(is_building_ai))

# 3. Clean Output with f-strings
print(f"\nWelcome back, {builder_name}!")
print(f"Progress: {lessons_completed} lessons mastered | Score: {confidence_score}%")

# 4. Interactive Terminal Input + Type Conversion
target_agents = int(input("\nHow many AI agents do you want to build this month? "))
hours_per_agent = 2.5
total_hours = target_agents * hours_per_agent

print(f"Plan locked: {target_agents} AI agents will take ~{total_hours} hours total.")
