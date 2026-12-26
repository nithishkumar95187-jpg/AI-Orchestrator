
def research_agent(task):
    return f"Research Agent received: {task}"


def writing_agent(task):
    return f"Writing Agent received: {task}"


def planning_agent(task):
    return f"Planning Agent received: {task}"


def orchestrator(user_request):

    request = user_request.lower()

    if "research" in request or "find" in request:
        result = research_agent(user_request)

    elif "write" in request or "create" in request:
        result = writing_agent(user_request)

    elif "plan" in request or "schedule" in request:
        result = planning_agent(user_request)

    else:
        result = "No suitable agent found."

    print("\nORCHESTRATOR RESULT:", result)


user_input = input("What would you like the AI to do? ")
orchestrator(user_input)
