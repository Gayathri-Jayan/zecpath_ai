def safe_call(function, *args, default=None, **kwargs):

    try:
        return function(*args, **kwargs)

    except Exception as error:

        return {
            "success": False,
            "error": str(error),
            "data": default
        }