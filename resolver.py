# resolver.py

import math
from catalog import FIXED_LEGS_SLE

def find_leg(height_m):
    """
    Returns the SLE leg height that exactly matches
    the requested height. Returns None if not available.
    """
    if height_m in FIXED_LEGS_SLE:
        return height_m
    return None

def calculate_modules(width_m, length_m):
    """
    Fills a rectangular stage with 2x1m modules (fixed orientation).
    Returns number of modules and remaining area.
    """
    modules_width = math.floor(width_m / 2.0)
    modules_length = math.floor(length_m / 1.0)

    total_modules = modules_width * modules_length

    covered_area = modules_width * 2.0 * modules_length * 1.0
    total_area = width_m * length_m
    remaining_area = total_area - covered_area

    return total_modules, remaining_area

def calculate_legs(num_modules, height_m):
    """
    Calculates the legs needed for a given number of modules.
    Returns a dict with leg height and total count,
    or None if the height is not available.
    """
    leg_height = find_leg(height_m)
    if leg_height is None:
        return None

    return {
        "height_m": leg_height,
        "count": num_modules * 4
    }

def fill_strip(strip_width_m, strip_length_m):
    """
    Fills a rectangular strip with the largest modules that fit.
    Returns a dict with the count of each module type used.
    """
    modules_used = {}
    remaining_length = strip_length_m

    # Try 2x1 rotated (1x2) if strip width fits
    if strip_width_m >=1.0:
        count = math.floor(remaining_length / 2.0)
        if count > 0:
            modules_used["2x1_rotated"] = count
            remaining_length -= count * 2.0

    # Fill what´s left with 1x1
    if remaining_length >=1.0:
        count = math.floor(remaining_length / 1.0)
        if count > 0:
            modules_used["1x1"] = count
            remaining_length -= count * 1.0

    return modules_used

def resolve_stage(width_m, length_m, height_m):
    """
    Resolves the full "Unterkonstruktion" for a rectangular stage.
    Returns a dict with all modules and legs needed.
    """
    # Main fill
    main_modules, remaining_area = calculate_modules(width_m, length_m)

    # Strip fill
    strip_width = width_m % 2.0
    strip_modules = {}
    if remaining_area > 0:
        strip_modules = fill_strip(strip_width, length_m)

    # Legs
    total_modules = main_modules + sum(strip_modules.values())
    legs = calculate_legs(total_modules, height_m)

    return {
        "stage": {"width_m": width_m, "length_m": length_m, "height_m": height_m},
        "modules": {"2x1": main_modules, **strip_modules},
        "legs": legs
    }
