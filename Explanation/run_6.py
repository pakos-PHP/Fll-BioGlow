# Fll-BioGlow | SmegoBots | Explanation
# run_6()
# Mission 6: exact original sequence with notes for each command.
# Uses the public recording wrappers move(), turn(), tool(), wait() or calibrate(); see the corresponding explanation files.
# Commands separated by newlines run sequentially; comma-separated commands on one line can overlap when source-line tracing works.

def run_6():
    # Intended simultaneous commands (if source-line tracing works): Drive forward 610 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default). Rotate attachment A 400 motor degrees clockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    move(610), tool("A", 400)
    # Turn right 31 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(31)
    # Rotate attachment A 90 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("A",-90)
    # Drive forward 10 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(10)
    # Turn right 3 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(3)
    # Rotate attachment A 160 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("A", -160)
    # Turn left 30 degrees; rate 100 deg/s requested, acceleration 25% of the configured limit (default).
    turn(-30, 100)
    # Intended simultaneous commands (if source-line tracing works): Drive backward 500 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default). Rotate attachment A 300 motor degrees clockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    move(-500), tool("A", 300)


# ===== WHAT THIS FUNCTION DOES =====
# run_6() records a forward approach while rotating attachment A, several short heading and
# position adjustments, additional A rotations, and a backward movement grouped with the final
# attachment action.
