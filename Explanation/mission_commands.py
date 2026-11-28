# Fll-BioGlow | SmegoBots | Explanation
# Public mission command wrappers
# STUDY ONLY: extracted from afentiko.py; not a standalone robot program.
# Keep using the original afentiko.py to run the real robot.
# These bindings replace operation names with recorders; the real functions are preserved inside closures.
# They belong after the original operation definitions and before building the mission plans.
# See command.py, build.py, play.py and pause.py (the original wait implementation).

# move=command(move)
# Expose the recording version of the turning command.
# turn=command(turn)
# Expose the recording version of the attachment command.
# tool=command(tool)
# Expose cooperative waiting as a mission command.
# wait=command(pause)
# Expose calibration as a recorded mission command.
# calibrate=command(calibrate_now)
#
