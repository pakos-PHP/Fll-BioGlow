# Fll-BioGlow | SmegoBots | Explanation
# reset()
# Clear drive encoder/heading references and PID history before a run.
# Uses halt, hub IMU, both drive motors and shared state.
# The menu invokes reset() before executing a mission. It does not home attachments.

def reset():
    # Allow reset to clear the shared targets and PID state.
    global owed_mm,owed_deg,integ,prev
    # Stop/coast the drive and attachment motors.
    halt(False)
    # Set the current hub heading to zero.
    hub.imu.reset_heading(0)
    # Set both drive encoder references to zero.
    left.reset_angle(0);right.reset_angle(0)
    # Clear cumulative distance, heading and PID history; attachment positions are not homed.
    owed_mm=owed_deg=integ=prev=0


# ===== WHAT THIS FUNCTION DOES =====
# reset() stops the motors, zeros the gyro heading and drive encoders, and clears the cumulative
# distance and heading targets and PID history. It establishes a fresh drive reference for a
# mission.
