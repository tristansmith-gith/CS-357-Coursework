# run_c.py: one single call, then the consensus pipeline, on the same question
from lab4 import load_config, sample_drafts, run_consensus

QUESTION = "What factors should a college club consider when deciding whether to host events in person, online, or in a hybrid format, and how should it balance accessibility, engagement, cost, and participation?"

config = load_config()
one_call = {**config, "consensus": {**config["consensus"], "num_samples": 1}}
single = sample_drafts(QUESTION, one_call)[0]
print(f"=== SINGLE CALL (1 model call) ===\n{single}")

synthesis, drafts, labels, reps, calls = run_consensus(QUESTION, config)
for i, (label, draft) in enumerate(zip(labels, drafts)):
    print(f"Draft {i + 1} -> cluster {label}: {draft[:80]}...")
print(f"\n=== SYNTHESIZED ANSWER ({calls} model calls) ===\n{synthesis}")
