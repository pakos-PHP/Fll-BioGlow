# Fll-BioGlow | SmegoBots | Explanation
# run_7()
# Mission 7: exact original sequence with notes for each command.
# Uses the public recording wrappers move(), turn(), tool(), wait() or calibrate(); see the corresponding explanation files.
# Commands separated by newlines run sequentially; comma-separated commands on one line can overlap when source-line tracing works.

def run_7():
    # Intended simultaneous commands (if source-line tracing works): Drive forward 420 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default). Rotate attachment A 35 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    move(420), tool("A", -35)
    # Rotate attachment A 120 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("A", -120)
    # Wait 50 ms without issuing a new motor stop.
    wait(50)
    # Drive backward 200 mm; speed 55% of the configured limit, acceleration 55% of the configured limit.
    move(-200, .1, .1)
    # Turn right 5 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(5)
    # Rotate attachment A 70 motor degrees clockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("A", 70)
    # Intended simultaneous commands (if source-line tracing works): Drive backward 300 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default). Rotate attachment A 100 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    move(-300), tool("A", -100)


# ===== WHAT THIS FUNCTION DOES =====
# run_7() records a forward approach grouped with an attachment A rotation, another A action and
# a short pause. It then reverses, makes a small heading adjustment and reverses again while
# operating A.
