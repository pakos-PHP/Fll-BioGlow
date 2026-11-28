# Fll-BioGlow | SmegoBots | Explanation
# run_0()
# STUDY ONLY: extracted from afentiko.py; not a standalone robot program.
# Keep using the original afentiko.py to run the real robot.
# Mission 0: exact original sequence with notes for each command.
# Uses the public recording wrappers move(), turn(), tool(), wait() or calibrate(); see the corresponding explanation files.
# Commands separated by newlines run sequentially; comma-separated commands on one line can overlap when source-line tracing works.
# The physical field-model names are not specified in the original.

def run_0():
    # Measure gyro noise and motor speed limits; the robot will physically rotate.
    calibrate()
