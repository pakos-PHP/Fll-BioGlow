# Fll-BioGlow | SmegoBots | Explanation
# steer()
# One control-loop step: convert desired linear velocity and heading error into left/right motor speed setpoints.
# Uses clock, clamp, PID state, motor speed limits, wheel geometry and both drive motors.
# The move() and turn() generators call this repeatedly; it is not a complete movement on its own.

def steer(v,err,gains,lim=None,floor=0,ff=0):
    # Share the velocity, integral accumulator and previous error across control steps.
    global vel,integ,prev
    # Measure elapsed seconds, clamp to 1-20 ms for PID calculations, then restart the clock.
    dt=clamp(clock.time(),1,20)/1000;clock.reset()
    # Unpack proportional, integral and derivative coefficients.
    kp,ki,kd=gains
    # Integrate small errors with anti-windup; clear the integral for large errors.
    integ=clamp(integ+err*dt,-i_limit,i_limit) if abs(err)<i_zone else 0
    # Combine feedforward, current error, accumulated error and error rate into angular correction.
    w=ff+kp*err+ki*integ+kd*(err-prev)/dt
    # Save this error for the next derivative calculation.
    prev=err
    # Apply the current angular rate limit if supplied.
    if lim is not None:w=clamp(w,-lim,lim)
    # Enforce the requested minimum turning correction in the direction of the error.
    if abs(w)<floor:w=floor if err>0 else -floor
    # Calculate left motor degrees/s from linear speed plus angular correction.
    l=v/mm_per_deg+w*k
    # Calculate right motor degrees/s from linear speed minus angular correction.
    r=v/mm_per_deg-w*k
    # Scale both motor speeds together if either exceeds the ceiling, preserving their ratio.
    s=top/max(top,abs(l),abs(r))
    # Send the computed speed setpoints to the two drive motors.
    left.run(l*s);right.run(r*s)
    # Record the scaled linear speed command for transitions to later movements.
    vel=v*s
    # Return the measured control interval to the caller.
    return dt


# ===== WHAT THIS FUNCTION DOES =====
# steer() calculates a PID correction from the heading error and elapsed time, combines it with
# the requested linear speed, and sends bounded speed commands to the left and right motors. It
# saves the controller state and returns the time interval.
