import datetime

def log_event(event_type, module, message, level="INFO"):

    return {
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "level": level,
        "module": module,
        "event_type": event_type,
        "message": message
    }


def log_api(endpoint, response_time):

    return log_event(
        "API",
        endpoint,
        f"Response Time: {response_time} ms"
    )


def log_error(module, error):

    return log_event(
        "ERROR",
        module,
        str(error),
        level="ERROR"
    )

import datetime

def log_event(service, event_type, data, level="INFO"):
    return {
        "service": service,
        "event_type": event_type,
        "level": level,
        "data": data,
        "timestamp": datetime.datetime.utcnow().isoformat()
    }