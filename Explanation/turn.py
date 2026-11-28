# Fll-BioGlow | SmegoBots | Explanation
# turn()
# Change the cumulative target heading and steer until tolerance checks pass or timeout expires.
# Uses frac, clamp, steer, halt, hub IMU, encoders and shared targets.
# turn(90) requests a right turn; turn(-90) requests a left turn with the intended mounting.

def turn(deg,rate=None,accel=None):
    # Update both cumulative targets so later moves use the correct references.
    global owed_deg,owed_mm
    # Add this turn to the cumulative desired heading.
    owed_deg+=deg
    # Resolve the maximum angular speed in degrees/s.
    top_w=frac(rate,max_rate,default_rate)
    # Resolve the angular acceleration in degrees/s squared.
    aw=frac(accel,max_turn_accel,default_turn_accel)
    # Use twice the default linear acceleration to brake any remaining forward motion.
    brake=2*frac(None,max_accel,default_accel)
    # Convert the minimum motor speed into a minimum robot angular speed.
    slow=min_dps/k
    # Start with any forward velocity left by the preceding command.
    fwd=vel
    # Initialize the angular speed limit, successful-check count, interval and turn timeout.
    lim=ok=0;dt=loop_ms/1000;t=StopWatch()
    # Continue until heading checks pass and forward speed is zero, or the time limit expires.
    while (ok<hold_checks or fwd) and t.time()<abs(deg)/top_w*2000+1500:
        # Measure the difference between the cumulative target and scaled gyro heading.
        err=owed_deg-hub.imu.heading()*gyro_scale
        # Count consecutive checks inside the angular tolerance; reset the count on an outside reading.
        ok=ok+1 if abs(err)<=tol else 0
        # Ramp the turn rate up while limiting it by maximum rate and remaining-angle braking distance.
        lim=min(lim+aw*dt,top_w,(2*aw*abs(err))**.5+slow)
        # Gradually remove any remaining forward or reverse velocity.
        fwd-=clamp(fwd,-brake*dt,brake*dt)
        # Apply turn PID with the rate cap and minimum correction only when outside tolerance.
        dt=steer(fwd,err,turn_pid,lim,slow if abs(err)>tol else 0)
        # Return control to the mission scheduler so other active commands and button checks can run.
        yield
    # Hold both drive motors when this operation finishes.
    halt()
    # Synchronize the distance target with the current encoder position after turning.
    owed_mm=(left.angle()+right.angle())/2*mm_per_deg


# ===== WHAT THIS FUNCTION DOES =====
# turn() adds the requested angle to the cumulative heading target and uses gyro feedback, PID
# correction and a controlled angular speed profile to turn the robot. It holds the drive wheels
# when the tolerance checks pass or the timeout expires, then updates the distance reference.
