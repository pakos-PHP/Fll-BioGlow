# Fll-BioGlow | SmegoBots | Explanation
# clamp()
# Math helper: restrict a value to a minimum and maximum.
# No robot hardware required.
# clamp(15, 0, 10) returns 10.

def clamp(x,lo,hi):
    # Return the nearest boundary for an out-of-range value, otherwise return x.
    return lo if x<lo else hi if x>hi else x


# ===== WHAT THIS FUNCTION DOES =====
# clamp(x, lo, hi) returns x if it is within the specified bounds, lo if it is below them, or hi
# if it is above them.
