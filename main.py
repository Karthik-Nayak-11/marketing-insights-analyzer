import pandas as pd
from baseline.rule_based import analyze_feedback
from azure_openai.llm_analyzer import analyze_feedback_llm
from evaluation.compare import compare_outputs
from pprint import pprint

df = pd.read_csv("data/feedback_samples.csv")

for feedback in df["feedback"]:
    result = compare_outputs(
        analyze_feedback_llm,
        analyze_feedback,
        feedback
    )
    pprint(result)
