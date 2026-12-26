
import json

# Agent information

agent = {
    "name": "Research Agent",
    "role": "Information Research",
    "skills": ["Python", "AI", "Research"],
    "status": "Available",
    "active": True
}

# Convert Python dictionary into JSON

json_data = json.dumps(agent, indent=4)

print("AGENT JSON DATA:")
print(json_data)

# Convert JSON back into Python

new_agent = json.loads(json_data)

print("\nAGENT DETAILS:")
print("Name:", new_agent["name"])
print("Role:", new_agent["role"])
print("Status:", new_agent["status"])
