# Fll-BioGlow | SmegoBots | Explanation
# pause()
# Yield repeatedly until the requested time has passed.
# Uses StopWatch; the play() scheduler supplies the actual delays.
# The public wait(500) records a half-second pause for the scheduler.

def pause(ms):
    # Start a fresh timer for this operation.
    t=StopWatch()
    # Yield to the scheduler until the requested wait has elapsed.
    while t.time()<ms:yield


# ===== WHAT THIS FUNCTION DOES =====
# pause(ms) waits for the specified number of milliseconds by yielding to the mission scheduler.
# Other active commands can continue during the pause, and it does not issue a motor stop.
