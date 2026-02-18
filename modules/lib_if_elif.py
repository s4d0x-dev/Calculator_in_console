def sum(a, b, c):
    """
    Docstring for sum
    
    :param a: First operand
    :param b: Second operand
    :param c: Operation symbol (+, -, *, /)
    """
    try:
        a = int(a)
        b = int(b)
        print(f"{a} {c} {b} = {a + b}")
    except ValueError:
        print("Please enter valid integers.")
    except Exception as e:
        print(f"An error occurred: {e}")

def sub(a, b, c):
    """
    Docstring for sum
    
    :param a: First operand
    :param b: Second operand
    :param c: Operation symbol (+, -, *, /)
    """
    try:
        a = int(a)
        b = int(b)
        print(f"{a} {c} {b} = {a - b}")
    except ValueError:
        print("Please enter valid integers.")
    except Exception as e:
        print(f"An error occurred: {e}")

def mul(a, b, c):
    """
    Docstring for mul
    
    :param a: First operand
    :param b: Second operand
    :param c: Operation symbol (+, -, *, /)
    """
    try:
        a = int(a)
        b = int(b)
        print(f"{a} {c} {b} = {a * b}")
    except ValueError:
        print("Please enter valid integers.")
    except Exception as e:
        print(f"An error occurred: {e}")


def div(a, b, c):
    """Docstring for div
    :param a: First operand
    :param b: Second operand
    :param c: Operation symbol (+, -, *, /)
    """
    try:
        a = int(a)
        b = int(b)
        if b == 0:
            print("Cannot divide by zero.")
            return
        print(f"{a} {c} {b} = {a / b}")
    except ValueError:
        print("Please enter valid integers.")
    except Exception as e:
        print(f"An error occurred: {e}")
