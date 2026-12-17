# Build a CrewAI Travel Planner Agent

A first CrewAI agent. You type in a city, and a **Travel Planner** agent suggests 3 places to visit there.

The script creates one `Agent` (with a role, goal and backstory), gives it one `Task`, puts both into a `Crew`, runs it with `crew.kickoff()` and prints the result.

## Sample outputs

Real runs with `openai/gpt-4o-mini`. The model picks its own wording each time, so your results may differ slightly.

**Jaipur**
```
Which city? Jaipur
1. Hawa Mahal - iconic palace with stunning windows, visit at sunrise for fewer crowds.
2. City Palace - beautiful complex showcasing royal history, plan at least two hours to explore.
3. Jantar Mantar - impressive astronomical observatory, best visited in the morning for cooler temperatures.
```

**Tokyo**
```
Which city? Tokyo
1. Shibuya Crossing - iconic busy intersection, visit at night for vibrant atmosphere.
2. Senso-ji Temple - historic temple with stunning architecture, go early to avoid crowds.
3. Tokyo Tower - symbol of Tokyo with great views, visit before sunset for the best photos.
```

**Paris**
```
Which city? Paris
1. Eiffel Tower - iconic iron lattice structure, visit at sunset for stunning views.
2. Louvre Museum - world-famous art museum, buy tickets online to skip the line.
3. Notre-Dame Cathedral - historic gothic cathedral, best appreciated in the morning light.
```

**Bangalore**
```
Which city? Bangalore
1. Bangalore Palace - stunning architecture and royal history, visit on a weekday for fewer crowds.
2. Lalbagh Botanical Garden - beautiful gardens and diverse flora, best visited early morning for tranquility.
3. Vidhana Soudha - impressive legislative building, capture great photos in the late afternoon light.
```

### What `verbose=True` shows

Before the final list, the agent logs its run to the terminal:

```
┌───────────────────────────── 🤖 Agent Started ──────────────────────────────┐
│  Agent: Local Travel Planner                                                │
│  Task: Suggest exactly 3 places to visit in Bangalore. Choose well-known,   │
│  distinct places that a first-time visitor to Bangalore should see. For     │
│  each place, give a short description and one practical tip.                │
└─────────────────────────────────────────────────────────────────────────────┘
┌─────────────────────────── ✅ Agent Final Answer ───────────────────────────┐
│  Agent: Local Travel Planner                                                │
│  Final Answer:                                                              │
│  1. Lalbagh Botanical Garden - stunning gardens and glass house, ...        │
└─────────────────────────────────────────────────────────────────────────────┘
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

Set your API key and model. The easiest way is a `.env` file in the project folder, which CrewAI loads automatically (it is gitignored):

```
OPENAI_API_KEY=your-key
MODEL=openai/gpt-4o-mini
```

Or set them as environment variables in your terminal:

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
