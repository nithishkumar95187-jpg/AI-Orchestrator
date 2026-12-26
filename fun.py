def research_agent(task):
    return "Researching: " + task


def writing_agent(task):
    return "Writing: " + task


def planning_agent(task):
    return "Planning: " + task


result1 = research_agent("AI technologies")
result2 = writing_agent("Professional email")
result3 = planning_agent("Daily schedule")

print(result1)
print(result2)
print(result3)