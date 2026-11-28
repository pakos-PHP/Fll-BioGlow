# Fll-BioGlow | SmegoBots | Explanation
# run_2()
# Mission 2: exact original sequence with notes for each command.
# Uses the public recording wrappers move(), turn(), tool(), wait() or calibrate(); see the corresponding explanation files.
# Commands separated by newlines run sequentially; comma-separated commands on one line can overlap when source-line tracing works.

def run_2():
    # Drive forward 710 mm; speed 75% of the configured limit, acceleration 30% of the configured limit (default).
    move(710,.5)
    # Rotate attachment F 170 motor degrees clockwise; speed 20% of the configured limit, acceleration 40% of the configured limit.
    tool("F",170,-.6,-.2)
    # Rotate attachment F 100 motor degrees counterclockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    tool("F",-100, 1, 1)
    # Rotate attachment F 100 motor degrees clockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    tool("F",100, 1, 1)
    # Rotate attachment F 90 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("F",-90)
    # Drive backward 100 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-100,1, 1)
    # Intended simultaneous commands (if source-line tracing works): Drive backward 600 mm; speed 100% of the configured limit, acceleration 100% of the configured limit. Rotate attachment F 250 motor degrees clockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-600,1, 1), tool("F",250,1,1)


# ===== WHAT THIS FUNCTION DOES =====
# run_2() records a forward approach of 710 mm, several rotations of attachment F, and two
# reverse moves. Its final reverse move is grouped with another attachment F rotation.
