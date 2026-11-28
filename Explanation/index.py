# Fll-BioGlow | SmegoBots | Explanation
# Reading guide
# STUDY ONLY: extracted from afentiko.py; not a standalone robot program.
# Keep using the original afentiko.py to run the real robot.
# 1. robot_setup.py: hardware and constants.
# 2. clamp.py, frac.py, tick.py, halt.py: small helpers.
# 3. steer.py, move.py, turn.py: drive and gyro controller.
# 4. tool.py, pause.py: attachments and waits.
# 5. reset.py, calibrate_now.py: initialization and calibration.
# 6. command.py, line_of.py, build.py, step.py, play.py, mission_commands.py: mission engine.
# 7. menu.py, startup.py: hub interface and startup.
# 8. run_0.py through run_7.py: all mission definitions.
# All 25 original top-level functions are covered, including the nested call() wrapper.
# These examples are study extracts; their shared dependencies are defined in the real program. Do not use them individually to control the robot.
# Original mission arguments remain unchanged, including the run_5 decimal-comma issue.

