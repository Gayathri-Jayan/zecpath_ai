def collect_metrics():

    return {

        "avg_response_time_ms": 185,

        "accuracy": 91,

        "failure_rate": 2.1,

        "requests_per_minute": 240

    }

def calculate_metrics(success, total, response_times):

    success_rate = success / total if total else 0

    avg_latency = sum(response_times) / len(response_times) if response_times else 0

    throughput = total

    failure_rate = 1 - success_rate

    return {

        "success_rate": round(success_rate,2),

        "failure_rate": round(failure_rate,2),

        "throughput": throughput,

        "avg_latency": round(avg_latency,2)

    }