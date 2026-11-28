# Fll-BioGlow | SmegoBots | Explanation
# run_5()
# Mission 5: exact original sequence with notes for each command.
# Uses the public recording wrappers move(), turn(), tool(), wait() or calibrate(); see the corresponding explanation files.
# Commands separated by newlines run sequentially; comma-separated commands on one line can overlap when source-line tracing works.

def run_5():
    # Drive forward 260 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(260)
    # Turn right 90 degrees; rate 45% of the configured limit, acceleration 45% of the configured limit.
    turn(90,-.1,-.1)
    # Drive forward 450 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(450)
    # Turn left 20 degrees; rate 45% of the configured limit, acceleration 45% of the configured limit.
    turn(-20,-.1,-.1)
    # Drive forward 100 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(100)
    # Turn right 20 degrees; rate 45% of the configured limit, acceleration 45% of the configured limit.
    turn(20,-.1,-.1)
    # Drive forward 235 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(235)
    # Rotate attachment F 400 motor degrees clockwise; speed 95% of the configured limit, acceleration 95% of the configured limit.
    tool("F", 400, 0.9, 0.9)
    # Rotate attachment F 380 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("F", -380)
    # Drive forward 95 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(95)
    # Turn left 70 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(-70)
    # Drive forward 400 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(400)
    # Turn right 20 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(20)
    # Intended simultaneous commands (if source-line tracing works): Drive forward 175 mm; speed 20% of the configured limit, acceleration 50% of the configured limit; curve 2 degrees. Rotate attachment A 200 motor degrees clockwise; speed 50% of the configured limit, acceleration 50% of the configured limit. Python interprets -0,2 as acceleration slider 0 and curve +2 degrees, rather than the decimal -0.2..
    move(175, -0.6, -0,2), tool("A",200, 0, 0)
    # Rotate attachment A 200 motor degrees counterclockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    tool("A",-200, 1, 1)
    # Drive forward 110 mm; speed 20% of the configured limit, acceleration 40% of the configured limit.
    move(110, -0.6, -0.2)
    # Drive backward 90 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(-90)
    # Intended simultaneous commands (if source-line tracing works): Turn left 96 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default). Rotate attachment F 280 motor degrees clockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    turn(-96), tool("F",280)
    # Drive backward 400 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-400, 1, 1)
    # Turn right 45 degrees; rate 100% of the configured limit, acceleration 100% of the configured limit.
    turn(45, 1, 1)
    # Drive backward 500 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-500, 1, 1)


# ===== WHAT THIS FUNCTION DOES =====
# run_5() records a long competition route with multiple turns, forward and reverse travel, and
# actions on both attachments A and F. The final commands turn the robot and drive it backward.
