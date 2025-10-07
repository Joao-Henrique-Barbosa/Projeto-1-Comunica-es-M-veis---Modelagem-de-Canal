def format_scientific(number, decimals=2):
    """
    Format a number in the style: mantissa * 10^exponent.
    If mantissa is 1, only shows 10^exponent.

    Args:
        number (float): the number to format
        decimals (int): number of decimal places for the mantissa
    Returns:
        str: formatted string
    """
    # Convert to scientific notation
    mantissa, exponent = f"{number:.{decimals}e}".split("e")
    mantissa = float(mantissa)
    exponent = int(exponent)

    # If mantissa is exactly 1, omit it
    if mantissa == 1:
        return f"10^{exponent}"
    else:
        return f"{mantissa:.{decimals}f}*10^{{{exponent}}}"
