def calculate(expression):
    """
    A simple calculator tool.
    The agent can call this when it needs math.
    """

    try:
        result = eval(expression)
        return result

    except Exception as e:
        return f"Error: {e}"
