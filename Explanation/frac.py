# Fll-BioGlow | SmegoBots | Explanation
# frac()
# STUDY ONLY: extracted from afentiko.py; not a standalone robot program.
# Keep using the original afentiko.py to run the real robot.
# Translate a normalized -1..1 slider or absolute magnitude into physical units.
# Uses min_frac and the built-in abs/min/max functions.
# With min_frac=.03, frac(-.6, 545, 1) requests 109 mm/s.

def frac(x,limit,default):
    # Substitute the configured default when no argument was supplied.
    x=float(default if x is None else x)
    # Values whose magnitude exceeds 1 are absolute units, capped at the limit.
    if abs(x)>1:return min(abs(x),limit)
    # Map -1..1 to 0..100%, with a minimum of 3%; the sign does not set direction.
    return limit*max(min_frac,(x+1)/2)
