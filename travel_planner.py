"""CrewAI Travel Planner: ask for a city, get 3 places worth visiting.

Needs two environment variables (never hard-code them):
    OPENAI_API_KEY  your OpenAI key
    MODEL           e.g. openai/gpt-4o-mini
"""

import os
import sys

from crewai import Agent, Crew, Task

if not os.environ.get("OPENAI_API_KEY"):
    sys.exit("OPENAI_API_KEY is not set. Set it in your environment and try again.")

city = input("Which city? ").strip()
if not city:
    sys.exit("Please enter a city name.")

planner = Agent(
    role="Local Travel Planner",
    goal=(
        "Recommend the three places in a city that a first-time visitor "
        "would regret missing, each with one practical tip."
    ),
    backstory=(
        "You have spent twenty years guiding first-time visitors around the "
        "world's cities, and you know that people on a short trip want a "
        "short, confident list rather than a long brochure. You pick the "
        "landmarks that best capture a city's character, and you always add "
        "one useful tip, such as the best time of day to go. You write in "
        "plain, friendly language and never pad your answers."
    ),
    verbose=True,
)

task = Task(
    description=(
        "Suggest exactly 3 places to visit in {city}. Choose well-known, "
        "distinct places that a first-time visitor to {city} should see. "
        "For each place, give a short description and one practical tip."
    ),
    expected_output=(
        "Exactly 3 lines and nothing else: no heading, introduction or "
        "closing remarks. Each line has the form "
        "'<number>. <Place name> - <short description, tip>', under 15 words "
        "after the dash. Example: '1. Amber Fort - hilltop fort with "
        "mirrored halls, go early'"
    ),
    agent=planner,
)

crew = Crew(agents=[planner], tasks=[task])

result = crew.kickoff(inputs={"city": city})
print()
print(result)
