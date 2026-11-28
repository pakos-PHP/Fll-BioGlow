# Fll-BioGlow | SmegoBots | Explanation
# Reading guide
# 1. robot_setup.py: hardware and constants.
# 2. clamp.py, frac.py, tick.py, halt.py: small helpers.
# 3. steer.py, move.py, turn.py: drive and gyro controller.
# 4. tool.py, pause.py: attachments and waits.
# 5. reset.py, calibrate_now.py: initialization and calibration.
# 6. command.py, line_of.py, build.py, step.py, play.py, mission_commands.py: mission engine.
# 7. menu.py, startup.py: hub interface and startup.
# 8. run_0.py through run_7.py: all mission definitions.
# All 25 original top-level functions are covered, including the nested call() wrapper.



# ===== WHAT THIS FILE DOES =====
# This file organizes the controller explanations into a reading sequence, from hardware setup
# and basic helpers to PID movement, mission scheduling and the competition runs.
