import time

def optimized_inference(model_func, *args, **kwargs):
    start = time.time()

    result = model_func(*args, **kwargs)

    end = time.time()

    return {
        "result": result,
        "inference_time": round(end - start, 4)
    }