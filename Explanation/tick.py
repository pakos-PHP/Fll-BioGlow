# Fll-BioGlow | SmegoBots | Explanation
# tick()
# STUDY ONLY: extracted from afentiko.py; not a standalone robot program.
# Keep using the original afentiko.py to run the real robot.
# Provide the scheduler's cooperative wait and emergency mission-abort check.
# Uses hub, Button, Aborted, pwait and loop_ms from robot setup.
# tick(10) checks the center button, then waits 10 ms.

# Original default needed when defining tick() in this isolated file.
loop_ms=5

def tick(ms=loop_ms):
    # Stop the current mission when the center button is detected at a cooperative check.
    if Button.CENTER in hub.buttons.pressed():raise Aborted()
    # Wait using the underlying Pybricks function.
    pwait(ms)
