#!/usr/bin/env python
import sys
import warnings
from pathlib import Path
import json
from datetime import datetime
from budgeter.crew import Budgeter

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# -----------------------------------
# Default sample input for local runs
# -----------------------------------
# DEFAULT_INPUTS = {
#     "transactions": [
#         {"merchant": "Starbucks", "amount": 6.45},
#         {"merchant": "Uber", "amount": 18.20},
#         {"merchant": "Walmart", "amount": 54.10},
#         {"merchant": "Lyft", "amount": 5.10},
#         {"merchant": "McDonalds", "amount": 20.00},
#         {"merchant": "Apple", "amount": 504.10},
#     ],
#     "budget": {
#         "Food": 200,
#         "Transport": 150,
#         "Shopping": 300
#     }
# }

def load_json(filename):
    data_path = Path(__file__).parent / "data" / filename
    print(data_path)
    if not data_path.exists():
        raise FileNotFoundError(f"Missing data file: {data_path}")
    with open(data_path, "r") as f:
        return json.load(f)

def get_user_prompt():
    return input("\nEnter your request: ")

def run():
    """
    Run the crew normally.
    """
    try:
        user_prompt = get_user_prompt()
        inputs = {
            "user_prompt": user_prompt,
            "transactions": load_json("transactions.json"),
            "budget": load_json("budget.json"),
            "current_year": str(datetime.now().year),
        }
        print(inputs)
        result = Budgeter().crew().kickoff(inputs=inputs)
        print("\n=== RESULT ===\n")
        print(result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

def train():
    """
    Train the crew for a given number of iterations.
    """
    try:
        n_iterations = int(sys.argv[1])
        filename = sys.argv[2]
        Budgeter().crew().train(n_iterations=n_iterations, filename=filename, inputs=DEFAULT_INPUTS)
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        task_id = sys.argv[1]
        Budgeter().crew().replay(task_id=task_id)
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")


def test():
    """
    Test the crew execution and return results.
    """
    try:
        n_iterations = int(sys.argv[1])
        eval_llm = sys.argv[2]
        Budgeter().crew().test(
            n_iterations=n_iterations,
            eval_llm=eval_llm,
            inputs=DEFAULT_INPUTS
        )
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")


def run_with_trigger():
    """
    Run the crew with a trigger payload (for webhooks, integrations, etc.)
    """
    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    # Inject trigger payload into inputs
    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "transactions": trigger_payload.get("transactions", []),
        "budget": trigger_payload.get("budget", {})
    }

    try:
        return Budgeter().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")