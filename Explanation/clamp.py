# Fll-BioGlow | SmegoBots | Explanation
# clamp()
# STUDY ONLY: extracted from afentiko.py; not a standalone robot program.
# Keep using the original afentiko.py to run the real robot.
# Math helper: restrict a value to a minimum and maximum.
# No robot hardware required.
# clamp(15, 0, 10) returns 10.

def clamp(x,lo,hi):
    # Return the nearest boundary for an out-of-range value, otherwise return x.
    return lo if x<lo else hi if x>hi else x
