CACHE = {}

def cache_result(key, value):
    CACHE[key] = value

def get_cached_result(key):
    return CACHE.get(key)

def clear_cache():
    CACHE.clear()