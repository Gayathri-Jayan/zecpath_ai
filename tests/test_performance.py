from performance.cache_manager import (
    cache_result,
    get_cached_result
)

from performance.load_balancer import next_server

def test_performance():

    cache_result("resume1", 85)

    assert get_cached_result("resume1") == 85

    assert next_server() is not None

if __name__ == "__main__":

    test_performance()

    print("Performance tests passed")