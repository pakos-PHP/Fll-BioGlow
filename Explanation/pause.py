# Fll-BioGlow | SmegoBots | Explanation
# pause()
# STUDY ONLY: extracted from afentiko.py; not a standalone robot program.
# Keep using the original afentiko.py to run the real robot.
# Yield repeatedly until the requested time has passed.
# Uses StopWatch; the play() scheduler supplies the actual delays.
# The public wait(500) records a half-second pause for the scheduler.

def pause(ms):
    # Start a fresh timer for this operation.
    t=StopWatch()
    # Yield to the scheduler until the requested wait has elapsed.
    while t.time()<ms:yield
