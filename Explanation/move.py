# Fll-BioGlow | SmegoBots | Explanation
# move()
# Drive a signed distance with gyro correction, acceleration and braking.
# Uses frac, clamp, steer, halt, hub IMU, encoders, StopWatch and shared distance/heading state.
# move(300) records a 300 mm forward drive; move(-100, -.6) records a 100 mm reverse drive at 20% speed.

def move(mm,speed=None,accel=None,curve=0,stop=True):
    # Update the cumulative distance and heading targets.
    global owed_mm,owed_deg
    # Add this move to the distance target rather than resetting encoders after each command.
    owed_mm+=mm
    # Use the distance sign to choose forward or reverse.
    d=1 if mm>=0 else -1
    # Use a positive travel length and avoid division by zero in curve calculations.
    length=abs(mm) or 1
    # Limit linear speed by both the drive setting and available motor speed.
    top_v=min(frac(speed,max_speed,default_speed),top*mm_per_deg)
    # Convert the acceleration setting into mm/s squared.
    a=frac(accel,max_accel,default_accel)
    # Express the previous commanded velocity in this move's direction.
    s=vel*d
    # Initialize the control interval, progress reference and stall watchdog.
    dt=loop_ms/1000;mark=1e9;t=StopWatch()
    # Repeat until the operation's explicit break or exception ends this loop.
    while True:
        # Estimate traveled distance from the average of both wheel encoders.
        pos=(left.angle()+right.angle())/2*mm_per_deg
        # Calculate remaining distance in the intended direction of travel.
        rem=(owed_mm-pos)*d
        # Finish once the remaining distance is within tolerance or the target is passed.
        if rem<=dist_tol:break
        # Reset the stall watchdog whenever encoder progress exceeds 2 mm.
        if abs(pos-mark)>2:mark=pos;t.reset()
        # On insufficient progress, replace the target with the measured position and finish with a hold.
        elif t.time()>stall_ms:owed_mm=pos;stop=True;break
        # Use a distance-based braking speed when stopping; otherwise keep the requested cruise speed.
        want=min(top_v,(2*a*rem)**.5) if stop else top_v
        # Ramp toward the desired speed, with a low-speed floor and up to twice the acceleration for braking.
        s+=clamp(max(want,min_dps*mm_per_deg)-s,-2*a*dt,a*dt)
        # Interpolate the heading target over the distance traveled for a curved move.
        goal=owed_deg+curve*clamp(1-rem/length,0,1)
        # Correct the gyro heading error and add curve feedforward while commanding signed travel speed.
        dt=steer(s*d,goal-hub.imu.heading()*gyro_scale,drive_pid,ff=curve*s/length)
        # Return control to the mission scheduler so other active commands and button checks can run.
        yield
    # Carry the requested final curve angle into the next heading target.
    owed_deg+=curve
    # Hold the drive wheels if the command requests a stop.
    if stop:halt()


# ===== WHAT THIS FUNCTION DOES =====
# move() drives the robot a signed distance in millimeters using wheel encoders, gyro heading
# correction and speed ramping. It can follow a curved heading profile, hold the wheels at the
# end, or continue into the next movement.
