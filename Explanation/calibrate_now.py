# Fll-BioGlow | SmegoBots | Explanation
# calibrate_now()
# Physically test stationary heading noise, minimum motor speed and observed speed ceiling.
# Uses halt, tick, clamp, reset, StopWatch, hub IMU and drive motors.
# Run 0 invokes this routine. Results are volatile and do not change wheel geometry.

def calibrate_now():
    # Allow calibration to change these three runtime settings.
    global tol,min_dps,top
    # Hold the robot still for 300 ms before sampling gyro noise.
    halt();pwait(300)
    # Initialize the measured minimum and maximum heading and the sampling timer.
    lo=hi=hub.imu.heading();t=StopWatch()
    # Sample stationary gyro heading for 1.5 seconds.
    while t.time()<1500:
        # Update the observed heading range.
        h=hub.imu.heading();lo=min(lo,h);hi=max(hi,h)
        # Wait 10 ms and check for a center-button abort.
        tick(10)
    # Set turn tolerance from measured heading variation, bounded to 0.3-1.5 degrees.
    tol=clamp((hi-lo)*1.5,.3,1.5)
    # Start the wheel-speed friction test from zero.
    c=0
    # Increase the test speed up to 200 motor degrees/s.
    while c<200:
        # Raise the test speed by 5 motor degrees/s.
        c+=5
        # Save both encoder readings before the test interval.
        a0=left.angle();b0=right.angle()
        # Command opposite wheel speeds so the robot rotates in place.
        left.run(c);right.run(-c)
        # Allow 150 ms for wheel movement while still checking for an abort.
        tick(150)
        # Stop increasing test speed once both motors show sufficient encoder movement.
        if min(abs(left.angle()-a0),abs(right.angle()-b0))>=max(2,c*.075):break
    # Add 20% margin to the detected speed, bounded to 10-60 degrees/s.
    min_dps=clamp(c*1.2,10,60)
    # Rotate the robot at a high requested speed to measure available motor speed.
    left.run(1000);right.run(-1000)
    # Clear the maximum observed speed and restart the test timer.
    best=0;t.reset()
    # Run the high-speed test for 600 ms.
    while t.time()<600:
        # During the last 300 ms, record the highest observed slower-wheel speed.
        if t.time()>300:best=max(best,min(abs(left.speed()),abs(right.speed())))
        # Wait 10 ms and check for a center-button abort.
        tick(10)
    # Adopt the measured speed ceiling only if it is at least 300 degrees/s.
    if best>=300:top=best
    # Print calibration results to the Pybricks console; they are not saved across restarts.
    print("tol",tol,"min_dps",min_dps,"top",top)
    # Reset drive references before continuing.
    reset()


# ===== WHAT THIS FUNCTION DOES =====
# calibrate_now() measures gyro noise and tests the drive motors to adjust turn tolerance,
# minimum motor speed and the maximum speed ceiling. It prints those settings and resets the
# drive references.
