# Fll-BioGlow | SmegoBots | Explanation
# run_4()
# Mission 4: exact original sequence with notes for each command.
# Uses the public recording wrappers move(), turn(), tool(), wait() or calibrate(); see the corresponding explanation files.
# Commands separated by newlines run sequentially; comma-separated commands on one line can overlap when source-line tracing works.

def run_4():
    # Drive forward 620 mm; speed 36.695% of the configured limit, acceleration 30% of the configured limit (default).
    move(620,-.2661)
    # Turn right 90 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(90,-.3923,-.5)
    # Drive forward 275 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(275,1)
    # Rotate attachment A 290 motor degrees clockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",290,0,-.2)
    # Turn left 94 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(-94,-.3923,-.5)
    # Drive forward 130 mm; speed 55.045% of the configured limit, acceleration 30% of the configured limit (default).
    move(130,.1009)
    # Wait 30 ms without issuing a new motor stop.
    wait(30)
    # Rotate attachment A 60 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-60,0,-.2)
    # Drive forward 120 mm; speed 55.045% of the configured limit, acceleration 30% of the configured limit (default).
    move(120,.1009)
    # Drive backward 80 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-80,1)
    # Drive forward 100 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(100,1)
    # Drive backward 20 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-20,1)
    # Rotate attachment A 80 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-80,0,-.2)
    # Drive backward 80 mm; speed 18.35% of the configured limit, acceleration 30% of the configured limit (default).
    move(-80,-.633)
    # Turn right 10 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(10,-.3923,-.5)
    # Rotate attachment A 70 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-70,0,-.2)
    # Wait 30 ms without issuing a new motor stop.
    wait(30)
    # Drive backward 25 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-25,1)
    # Wait 30 ms without issuing a new motor stop.
    wait(30)
    # Drive backward 120 mm; speed 55.045% of the configured limit, acceleration 30% of the configured limit (default).
    move(-120,.1009)
    # Rotate attachment A 90 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-90,0,-.2)
    # Drive backward 23 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-23,1)
    # Drive forward 120 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(120,1)


# ===== WHAT THIS FUNCTION DOES =====
# run_4() records a multi-step route with forward and reverse movements, heading adjustments,
# attachment A rotations and short pauses. The sequence ends with a forward movement.
