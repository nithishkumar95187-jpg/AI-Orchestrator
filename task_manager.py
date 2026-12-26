
# AI Task Management System

tasks = [
    "research AI careers",
    "write a professional email",
    "plan daily schedule",
    "research Python courses",
    "create a project"
]

for task in tasks:

    print("\nProcessing:", task)

    if "research" in task:
        print("Assigned to Research Agent")

    elif "write" in task or "create" in task:
        print("Assigned to Writing Agent")

    elif "plan" in task:
        print("Assigned to Planning Agent")

    else:
        print("No suitable agent found")

print("\nAll tasks processed!")
