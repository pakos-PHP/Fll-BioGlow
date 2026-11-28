# Fll-BioGlow | SmegoBots | Explanation
# tick()
# Provide the scheduler's cooperative wait and emergency mission-abort check.
# Uses hub, Button, Aborted, pwait and loop_ms from robot setup.
# tick(10) checks the center button, then waits 10 ms.

# Default scheduler delay in milliseconds.
loop_ms=5

def tick(ms=loop_ms):
    # Stop the current mission when the center button is detected at a cooperative check.
    if Button.CENTER in hub.buttons.pressed():raise Aborted()
    # Wait using the underlying Pybricks function.
    pwait(ms)


# ===== WHAT THIS FUNCTION DOES =====
# tick(ms) checks whether the center button is pressed and raises Aborted if it is. Otherwise it
# waits for the requested number of milliseconds before returning control to the caller.
