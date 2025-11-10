"""
Lab11_rosey-1
Author:Rosemond Fordjour
Pirpose: This program defines a function that takes an angle in degrees
and reduces it so that it falls within the standard 0-359 range, also it removes
extraneous full rotationss, amd also handles invalid inputs.
Date: November 9, 2025
"""

def normalize_rotation(angle):
    """
    Takes an angle valuse and normalizes it to a 0-359 range.
    Returns:
    Normalized integer angle if numeric.
    Raises TyperError if input is not numeric.
    """
#check for non-numeric input
    if not isinstance(angle,(int, float)):
        raise TypeError("Inout must be a numeric value.")
    
    #normalize using modulo
    normalized = angle % 360
    return normalized 

#demonsstration of the function
if __name__ == "__main__":
    user_input = input("Enter a rotation in degrees: ")

    try:
        value = float(user_input)
        result = normalize_rotation(value)
        print(f"Normalized rotation: {result}")
    except TypeError as e:
        print(e)
    except ValueError:
        print("Invalid input: please enter a numeric value.")