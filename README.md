# Build a CrewAI Travel Planner Agent

A first CrewAI agent. You type in a city, and a **Travel Planner** agent suggests 3 places to visit there.

The script creates one `Agent` (with a role, goal and backstory), gives it one `Task`, puts both into a `Crew`, runs it with `crew.kickoff()` and prints the result.

## Example

```
Which city? Jaipur
1. Amber Fort - hilltop fort with mirrored halls, go early
2. Hawa Mahal - the pink facade, best in morning light
3. City Palace - royal courtyards and a textile museum
```

## How it works

| Piece | What it does |
|-------|--------------|
| **Agent** | A "Local Travel Planner" whose backstory says it writes for first-time visitors on short trips. This keeps the answers short and practical, with one tip per place. |
| **Task** | Asks for exactly 3 places in `{city}`. The `expected_output` asks for exactly three numbered lines in the form `N. Place - description, tip`, with no introduction, so you get a clean list instead of an essay. |
| **Crew** | Combines the agent and the task. `crew.kickoff(inputs={"city": city})` fills the `{city}` placeholder in the task description. |

All the code is in [`travel_planner.py`](travel_planner.py).

## Setup

You need Python 3.10 or later and an OpenAI API key.

```bash
git clone https://github.com/nexamind1939-coder/Build-a-CrewAI-Travel-Planner-Agent.git
cd Build-a-CrewAI-Travel-Planner-Agent
python -m venv venv
```

Activate the virtual environment and install the dependencies:

```bash
# macOS / Linux
source venv/bin/activate
# Windows (PowerShell)
venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Set your API key and model as environment variables:

```bash
# macOS / Linux
export OPENAI_API_KEY="your-key"
export MODEL="openai/gpt-4o-mini"

# Windows (PowerShell)
$env:OPENAI_API_KEY="your-key"
$env:MODEL="openai/gpt-4o-mini"
```

Any model your key can use will work. Change `MODEL` if you want a different one.

> The API key is read from the environment only. Never hard-code it or commit it. `.env` and `venv/` are already in `.gitignore`.

## Run

```bash
python travel_planner.py
```

Because `verbose=True` is set on the agent, you will see its reasoning in the terminal before the final list is printed. Try three different cities to check that the suggestions change.
