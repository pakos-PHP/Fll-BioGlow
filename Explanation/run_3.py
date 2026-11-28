# Fll-BioGlow | SmegoBots | Explanation
# run_3()
# Mission 3: exact original sequence with notes for each command.
# Uses the public recording wrappers move(), turn(), tool(), wait() or calibrate(); see the corresponding explanation files.
# Commands separated by newlines run sequentially; comma-separated commands on one line can overlap when source-line tracing works.

def run_3():
    # Drive forward 110 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(110,1)
    # Intended simultaneous commands (if source-line tracing works): Turn right 50 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit. Rotate attachment A 310 motor degrees clockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    turn(50,-.3923,-.5), tool("A",310,0,-.2)
    # Drive forward 315 mm; speed 36.695% of the configured limit, acceleration 30% of the configured limit (default).
    move(315,-.2661)
    # Rotate attachment A 80 motor degrees counterclockwise; speed 60% of the configured limit, acceleration 40% of the configured limit (default).
    tool("A",-80, 0.2)
    # Drive backward 10 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-10,1)
    # Rotate attachment A 60 motor degrees counterclockwise; speed 100% of the configured limit, acceleration 40% of the configured limit (default).
    tool("A",-60, 1)
    # Wait 20 ms without issuing a new motor stop.
    wait(20)
    # Drive backward 400 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-400,1)


# ===== WHAT THIS FUNCTION DOES =====
# run_3() records a short approach followed by a turn grouped with attachment A rotation. It
# then advances, operates A, makes a small reverse adjustment and returns backward.
