# run_a.py: one single call, then the critique-and-refine loop, on the same task
from critique_refine import load_config, load_rubric, generate_draft, critique_refine_loop

TASK = """
Create a character who controls a community by manipulating information.

Briefly describe their personality, motivations, strengths, weaknesses, and one major conflict.
"""
RUBRIC_FILE = "rubric_mytask.json"

config = load_config()
rubric = load_rubric({**config, "rubric_file": RUBRIC_FILE})

single = generate_draft(TASK, config=config)
print(f"=== SINGLE CALL (1 model call) ===\n{single}")

draft, critique, rounds, reason = critique_refine_loop(TASK, config, rubric)
print(f"\n=== LOOP: {reason} after {rounds} rounds ({2 * rounds} model calls) ===\n{draft}")
