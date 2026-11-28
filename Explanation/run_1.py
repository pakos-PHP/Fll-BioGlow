# Fll-BioGlow | SmegoBots | Explanation
# run_1()
# Mission 1: exact original sequence with notes for each command.
# Uses the public recording wrappers move(), turn(), tool(), wait() or calibrate(); see the corresponding explanation files.
# Commands separated by newlines run sequentially; comma-separated commands on one line can overlap when source-line tracing works.

def run_1():
    # Drive forward 420 mm; speed 55.045% of the configured limit, acceleration 30% of the configured limit (default).
    move(420,.1009)
    # Drive backward 200 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-200,1)
    # Original marker separating mission sections; it has no effect on execution.
    ## end of first mission
    # Turn right 90 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(90,-.3923,-.5)
    # Drive forward 200 mm; speed 73.395% of the configured limit, acceleration 30% of the configured limit (default).
    move(200,.4679)
    # Turn left 92 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(-92,-.3923,-.5)
    # Intended simultaneous commands (if source-line tracing works): Drive forward 440 mm; speed 91.745% of the configured limit, acceleration 30% of the configured limit (default). Rotate attachment F 400 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    move(440,.8349), tool("F",-400,0,-.2)
    # Turn left 33 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(-33,-.3923,-.5)
    # Drive forward 200 mm; speed 18.35% of the configured limit, acceleration 30% of the configured limit (default).
    move(200,-.633)
    # Rotate attachment F 270 motor degrees clockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("F",270,0,-.2)
    # Drive backward 190 mm; speed 91.745% of the configured limit, acceleration 30% of the configured limit (default).
    move(-190,.8349)
    # Turn right 37 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(37,-.3923,-.5)
    # Original marker separating mission sections; it has no effect on execution.
    ## end of second mission
    # Rotate attachment A 220 motor degrees counterclockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-220,-.8,-.2)
    # Drive forward 117 mm; speed 18.35% of the configured limit, acceleration 30% of the configured limit (default).
    move(117,-.633)
    # Rotate attachment A 90 motor degrees clockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",90,-.8,-.2)
    # Drive forward 170 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(170,1)
    # Rotate attachment A 15 motor degrees counterclockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-15,-.8,-.2)
    # Drive backward 200 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-200,1)
    # The original has this turn commented out; it is not executed.
    ##turn(3,-.3923,-.5)
    # Rotate attachment A 50 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-50,0,-.2)
    # Drive forward 90 mm; speed 18.35% of the configured limit, acceleration 30% of the configured limit (default).
    move(90,-.633)
    # Rotate attachment A 90 motor degrees clockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",90,-.8,-.2)
    # Drive forward 120 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(120,1)
    # Rotate attachment A 20 motor degrees counterclockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-20,-.8,-.2)
    # Wait 500 ms without issuing a new motor stop.
    wait(500)
    # Drive forward 10 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(10,1)
    # Original marker separating mission sections; it has no effect on execution.
    ## end of third mission
    # Drive backward 100 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-100,1,1)
    # Rotate attachment A 90 motor degrees clockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    tool("A",90,1,1)
    # Drive backward 835 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-835,1,1)


# ===== WHAT THIS FUNCTION DOES =====
# run_1() records the first competition route. It combines forward and reverse travel, turns,
# attachment A and F actions and a short pause across three marked mission sections, then
# reverses toward the starting area.
