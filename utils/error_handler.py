def safe_execute(func, *args, **kwargs):
    try:
        return {
            "success": True,
            "data": func(*args, **kwargs)
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }