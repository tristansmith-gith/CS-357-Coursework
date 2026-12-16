# run_b.py: one single call, then a full debate combined both ways, on the same question
from lab4 import load_config, agent_respond, extract_answer, run_debate, majority_vote, judge_aggregate

QUESTION = """A marketing team requests a product display containing:
- 4 boxes of Product A
- 3 boxes of Product B
- 5 boxes of Product C

The vendor submits a proposed display containing:
- 4 boxes of Product A
- 2 boxes of Product B
- 5 boxes of Product C

How many boxes were requested in total? How many boxes are in the proposed display? Is the display correct? If not, identify exactly what is missing."""

config = load_config()
single_response = agent_respond(QUESTION, 0, 1, [], config)
print("\n=== FULL SINGLE RESPONSE ===")
print(single_response)

single = extract_answer(single_response, "single", 1)
print(f"=== SINGLE CALL (1 model call) ===\nANSWER = {single}")

final_answers, transcripts, calls = run_debate(QUESTION, config)
judge_choice, judge_text = judge_aggregate(QUESTION, transcripts, config)
print(f"\nFinal answers: {final_answers}")
print(f"Majority vote: {majority_vote(final_answers)}")
print(f"Judge agent: {judge_choice}")
print(f"Debate model calls: {calls + 1}")
