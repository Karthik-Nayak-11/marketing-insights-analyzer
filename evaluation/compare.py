import time

def compare_outputs(llm_func, baseline_func, feedback):
    start = time.time()
    baseline_result = baseline_func(feedback)
    baseline_time = time.time() - start

    start = time.time()
    llm_result = llm_func(feedback)
    llm_time = time.time() - start

    return {
        "baseline_time": baseline_time,
        "llm_time": llm_time,
        "baseline_output": baseline_result,
        "llm_output": llm_result
    }
