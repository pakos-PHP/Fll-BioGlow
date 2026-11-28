# Fll-BioGlow | SmegoBots | Explanation
# run_0()
# Mission 0: exact original sequence with notes for each command.
# Uses the public recording wrappers move(), turn(), tool(), wait() or calibrate(); see the corresponding explanation files.
# Commands separated by newlines run sequentially; comma-separated commands on one line can overlap when source-line tracing works.

def run_0():
    # Measure gyro noise and motor speed limits; the robot will physically rotate.
    calibrate()


# ===== WHAT THIS FUNCTION DOES =====
# run_0() records the calibration command, which measures gyro variation and drive motor
# performance to update the runtime control settings.
