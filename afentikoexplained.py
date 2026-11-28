# Fll-BioGlow | SmegoBots
# Explained copy of afentiko.py. Only comments have been added.
# All commands, settings and mission arguments are intentionally preserved.
# Distances: mm; heading and motor angles: degrees; waits: milliseconds.
# Slider values -1..1 select a magnitude; values with abs(value)>1 use absolute units.
# Physical mission model names are not specified in the original source.

# ===== IMPORTS AND OPTIONAL TRACEBACK SUPPORT =====
# Import the SPIKE Prime hub interface (buttons, display, IMU, battery and speaker).
from pybricks.hubs import PrimeHub
# Import the Powered Up motor class for the drive wheels and attachments.
from pybricks.pupdevices import Motor
# Import named hardware options for mounting orientation, buttons, lights, ports and motor stopping.
from pybricks.parameters import Axis,Button,Color,Direction,Port,Stop
# Use a stopwatch for elapsed time and rename the real firmware wait to avoid colliding with the mission wait command.
from pybricks.tools import StopWatch,wait as pwait
 
# Attempt the following operation; the matching exception handler deals with failure.
try:
    # Try the MicroPython in-memory text stream for capturing a traceback.
    from uio import StringIO
    # Import the MicroPython traceback printer so commands can be grouped by source line.
    from usys import print_exception
    # Enable source-line detection when both traceback helpers are available.
    trace=True
# Try the alternate import or disable traceback support if these modules are unavailable.
except ImportError:
    # Attempt the following operation; the matching exception handler deals with failure.
    try:
        # Try the alternate standard module name for an in-memory text stream.
        from io import StringIO
        # Try the alternate module name for the exception printer.
        from sys import print_exception
        # Enable source-line detection when both traceback helpers are available.
        trace=True
    # Try the alternate import or disable traceback support if these modules are unavailable.
    except ImportError:
        # Without these helpers, commands still work, but same-line grouping falls back to sequential execution.
        trace=False
 
# ===== ROBOT GEOMETRY AND CONFIGURATION =====
# Wheel diameter in millimeters; used to convert motor degrees to travel distance.
wheel_diameter=62.4
# Distance between the drive wheels in millimeters; determines steering geometry.
axle_track=120.0
# Multiplier applied to IMU heading; 1.0 leaves measured angles unchanged.
gyro_scale=1.0
 
# Maximum requested linear driving speed in mm/s.
max_speed=545.0
# Maximum requested driving acceleration in mm/s squared.
max_accel=2000.0
# Maximum requested turn rate in degrees/s.
max_rate=520.0
# Maximum requested angular acceleration in degrees/s squared.
max_turn_accel=2000.0
# Maximum attachment motor acceleration in motor degrees/s squared.
max_tool_accel=5000.0
# Hold a blocking attachment if it shows insufficient movement for this many milliseconds.
tool_stuck_ms=2000
# Initial motor speed ceiling in motor degrees/s; calibration can update it.
top=1000.0
 
# ===== COMMAND SLIDER DEFAULTS =====
# Minimum normalized setting (3% of its limit), even at slider value -1.
min_frac=.03
# Default drive speed slider: 1 requests 100% of the drive speed limit.
default_speed=1
# Default drive acceleration slider: -0.4 requests 30% of its limit.
default_accel=-.4
# Default turn rate slider: about 30.385% of the angular speed limit.
default_rate=-.3923
# Default angular acceleration slider: -0.5 requests 25% of its limit.
default_turn_accel=-.5
# Default attachment speed slider: 0 requests 50% of the motor speed ceiling.
tool_speed=0
# Default attachment acceleration slider: -0.2 requests 40% of its limit.
tool_accel=-.2
 
# ===== PID AND COMPLETION SETTINGS =====
# Proportional, integral and derivative gains for heading correction during travel.
drive_pid=(5.0,6.0,.15)
# Separate PID gains for turning toward a heading target.
turn_pid=(8.0,3.0,.3)
# Accumulate integral error only when heading error is smaller than 5 degrees.
i_zone=5.0
# Clamp the accumulated integral term to +/-10 to limit windup.
i_limit=10.0
# Initial turn completion tolerance in degrees; calibration may change it.
tol= .4
# Initial minimum motor speed in degrees/s used to overcome low-speed friction.
min_dps=14.0
# Finish a move when the remaining signed distance is at most 1.2 mm.
dist_tol=1.2
# Require three consecutive in-tolerance turn checks before finishing, unless a timeout occurs.
hold_checks=3
# Drive watchdog time in milliseconds without sufficient encoder movement.
stall_ms=600
# Requested delay between scheduler passes; actual loop time also includes computation.
loop_ms=5
# Battery threshold in millivolts for the startup menu light.
low_voltage_mv=7200
# Initial mission selection and the run selected after the last mission.
first_run=1
 
# ===== HARDWARE INITIALIZATION =====
# Initialize the hub using the robot's physical top and front mounting axes.
hub=PrimeHub(top_side=Axis.Z,front_side=Axis.X)
# Configure port B as the left drive motor with counterclockwise positive rotation.
left=Motor(Port.B,Direction.COUNTERCLOCKWISE)
# Configure port D as the right drive motor with clockwise positive rotation.
right=Motor(Port.D,Direction.CLOCKWISE)
# Store optional attachment motors by their port names.
tools={}
# Attempt to connect attachment motors on ports A and F.
for name,port in (("A",Port.A),("F",Port.F)):
    # Create each attachment with clockwise positive rotation.
    try:tools[name]=Motor(port,Direction.CLOCKWISE)
    # Allow the program to start even if an optional attachment is missing.
    except Exception:tools[name]=None
 
# ===== SHARED CONTROL STATE =====
# Compute millimeters traveled per motor degree assuming direct wheel drive.
mm_per_deg=3.14159265*wheel_diameter/360
# Convert robot angular velocity into the differential wheel motor speed component.
k=axle_track/wheel_diameter
# Initialize cumulative distance and heading targets, commanded velocity and PID history.
owed_mm=owed_deg=vel=integ=prev=0
# Track whether several commands are currently being executed as a group.
together=False
# Create the shared PID timing stopwatch.
clock=StopWatch()
 
# Signal that the center button requested cancellation of the current mission.
class Aborted(Exception):pass
# Internal exception used to discover mission commands without running their motors.
class Probe(Exception):pass
 
# Initialize or clear the temporary list of recorded mission commands.
script=[]
# Start counting commands from the beginning of the mission definition.
seen=0
 
# ===== GENERAL HELPERS =====
# Keep a number inside the inclusive interval [lo, hi].
def clamp(x,lo,hi):
    # Return the nearest boundary for an out-of-range value, otherwise return x.
    return lo if x<lo else hi if x>hi else x
 
# Convert a slider setting or absolute magnitude into the command's physical units.
def frac(x,limit,default):
    # Substitute the configured default when no argument was supplied.
    x=float(default if x is None else x)
    # Values whose magnitude exceeds 1 are absolute units, capped at the limit.
    if abs(x)>1:return min(abs(x),limit)
    # Map -1..1 to 0..100%, with a minimum of 3%; the sign does not set direction.
    return limit*max(min_frac,(x+1)/2)
 
# Check for a user abort, then yield real time to the firmware.
def tick(ms=loop_ms):
    # Stop the current mission when the center button is detected at a cooperative check.
    if Button.CENTER in hub.buttons.pressed():raise Aborted()
    # Wait using the underlying Pybricks function.
    pwait(ms)
 
# Stop the drive wheels, optionally also releasing all attachments.
def halt(hold=True):
    # Allow this function to update the shared commanded velocity.
    global vel
    # Clear the recorded driving velocity.
    vel=0
    # Actively hold both drive wheels when requested.
    if hold:left.hold();right.hold()
    # Handle the alternative condition.
    else:
        # Visit the drive motors and both optional attachment motors.
        for m in (left,right,tools["A"],tools["F"]):
            # Stop/coast any motor that exists.
            if m:m.stop()
 
# ===== DIFFERENTIAL DRIVE PID CONTROLLER =====
# Compute PID heading correction and apply differential motor speeds for one control step.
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
 
# Create a cooperative timer that can run alongside other mission commands.
def pause(ms):
    # Start a fresh timer for this operation.
    t=StopWatch()
    # Yield to the scheduler until the requested wait has elapsed.
    while t.time()<ms:yield
 
# ===== LINEAR AND CURVED MOVEMENT =====
# Drive a signed distance while tracking the gyro heading, optionally adding a curve or continuing without stopping.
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
 
# ===== GYRO-BASED TURNING =====
# Turn by a signed relative heading change using gyro feedback and a rate/acceleration profile.
def turn(deg,rate=None,accel=None):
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
 
# ===== ATTACHMENT CONTROL =====
# Rotate an attachment by relative motor degrees, optionally waiting for completion.
def tool(name,angle,speed=None,accel=None,hold=True,block=True):
    # Look up the requested attachment name without case sensitivity.
    m=tools.get(str(name).upper())
    # Silently skip an unknown or disconnected attachment.
    if not m:return
    # Hold the drive wheels before a standalone blocking tool action if the robot was still driving.
    if block and vel and not together:halt()
    # Resolve tool speed and clamp it to the motor's supported configured range.
    spd=clamp(frac(speed,top,tool_speed),10,top)
    # Attempt to apply the selected attachment acceleration limit.
    try:m.control.limits(acceleration=frac(accel,max_tool_accel,tool_accel))
    # Ignore unsupported configuration or traceback operations here, leaving the existing behavior unchanged.
    except Exception:pass
    # Start asynchronous relative motor rotation with hold or coast at the end.
    m.run_angle(spd,angle,Stop.HOLD if hold else Stop.COAST,wait=False)
    # Record the initial attachment angle and start its jam watchdog.
    mark=m.angle();t=StopWatch()
    # For a blocking command, keep yielding until the attachment reports completion.
    while block and not m.done():
        # Reset the jam timer each time the attachment moves more than 2 degrees.
        if abs(m.angle()-mark)>2:mark=m.angle();t.reset()
        # Hold a jammed attachment after the timeout and allow the mission to continue.
        elif t.time()>tool_stuck_ms:m.hold();break
        # Return control to the mission scheduler so other active commands and button checks can run.
        yield
 
# ===== RESET AND CALIBRATION =====
# Stop the robot and reset drive encoders, gyro heading, distance targets and PID history.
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
 
# Measure heading noise, minimum useful wheel speed and maximum observed motor speed.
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
 
# ===== MISSION RECORDING AND GROUPING =====
# Wrap a real operation so a mission definition records it instead of moving hardware immediately.
def command(fn):
    # Accept the original operation's positional and keyword arguments.
    def call(*a,**kw):
        # Allow the wrapper to track how many recorded commands have been replayed.
        global seen
        # Skip commands already captured during earlier passes through the mission function.
        if seen<len(script):
            # Advance the recording cursor for a previously discovered command.
            seen+=1
            # Return to the mission builder without executing hardware.
            return
        # Record the new function, its arguments and a placeholder for its source line.
        script.append([fn,a,kw,None])
        # Interrupt this recording pass so the builder can identify the command's source line.
        raise Probe()
    # Return the recording wrapper.
    return call
 
# Try to recover the source line of the mission command from its traceback.
def line_of(e):
    # Fall back to sequential commands when traceback helpers are unavailable.
    if not trace:return None
    # Attempt the following operation; the matching exception handler deals with failure.
    try:
        # Capture the exception traceback in memory.
        s=StringIO();print_exception(e,s)
        # Keep only traceback lines that identify source frames.
        frames=[x for x in s.getvalue().split("\n") if "File " in x and "line " in x]
        # Scan frames starting at the second entry so a preceding caller frame exists.
        for i in range(1,len(frames)):
            # Find the recording wrapper's frame.
            if frames[i].strip().endswith("in call"):
                # Extract the mission caller's line number.
                return int(frames[i-1].split("line ")[1].split(",")[0])
    # Ignore unsupported configuration or traceback operations here, leaving the existing behavior unchanged.
    except Exception:pass
    # Return no line number if traceback extraction fails.
    return None
 
# Record a mission's commands, then group neighboring commands that share a source line.
def build(fn):
    # Allow the builder to reset the recording buffer and cursor.
    global script,seen
    # Initialize or clear the temporary list of recorded mission commands.
    script=[]
    # Repeat until the operation's explicit break or exception ends this loop.
    while True:
        # Start counting commands from the beginning of the mission definition.
        seen=0
        # Attempt the following operation; the matching exception handler deals with failure.
        try:
            # Replay the mission definition; recording wrappers prevent its commands from moving hardware.
            fn()
            # Finish this loop when its stopping condition has been reached.
            break
        # Catch the expected exception raised when a new mission command is found.
        except Probe as e:
            # Attach the recovered source line to the newest recorded command.
            script[-1][3]=line_of(e)
    # Create the list of execution groups and initialize the previous source-line marker.
    groups=[];last=None
    # Process recorded functions, positional arguments, keyword arguments and source lines in order.
    for f,a,kw,ln in script:
        # Join a command to the previous group when both come from the same known source line.
        if groups and ln is not None and ln==last:groups[-1].append((f,a,kw))
        # Otherwise start a new sequential execution group.
        else:groups.append([(f,a,kw)])
        # Remember this command's source line for the next comparison.
        last=ln
    # Initialize or clear the temporary list of recorded mission commands.
    script=[]
    # Return the completed mission plan.
    return groups
 
# ===== COOPERATIVE MISSION SCHEDULER =====
# Advance one cooperative operation by one iteration.
def step(c):
    # Attempt the following operation; the matching exception handler deals with failure.
    try:
        # Run the generator until it yields or finishes.
        next(c)
        # Tell the scheduler this generator is still active.
        return True
    # Catch normal completion of the generator.
    except StopIteration:
        # Tell the scheduler to remove the completed operation.
        return False
 
# Execute recorded groups sequentially, advancing each group's active generators cooperatively.
def play(groups):
    # Expose whether the current group contains multiple commands.
    global together
    # Process mission groups in their original order.
    for line in groups:
        # Suppress standalone tool drive stopping when several commands are grouped.
        together=len(line)>1
        # Attempt the following operation; the matching exception handler deals with failure.
        try:
            # Collect active generator operations for this group.
            live=[]
            # Instantiate each recorded operation using its saved arguments.
            for f,a,kw in line:
                # Call the actual operation; ordinary functions execute immediately and generators are advanced later.
                c=f(*a,**kw)
                # Keep generator operations; omit commands that completed immediately.
                if c is not None:live.append(c)
            # Continue advancing operations until all generators in the group finish.
            while live:
                # Advance each active generator once and retain only unfinished ones.
                live=[c for c in live if step(c)]
                # Check abort and wait briefly before the next scheduler pass.
                if live:tick()
        # Always execute this cleanup, even when an exception interrupts the operation.
        finally:
            # Track whether several commands are currently being executed as a group.
            together=False
 
# ===== PUBLIC MISSION COMMANDS =====
# Expose the recording version of the driving command.
move=command(move)
# Expose the recording version of the turning command.
turn=command(turn)
# Expose the recording version of the attachment command.
tool=command(tool)
# Expose cooperative waiting as a mission command.
wait=command(pause)
# Expose calibration as a recorded mission command.
calibrate=command(calibrate_now)
 
# ===== HUB MENU AND BUTTONS =====
# Display the run number, navigate with hub buttons and execute the selected mission.
def menu():
    # Initialize the current selection and available run-number range.
    sel=first_run;lo=min(programs);hi=max(programs)
    # Repeat until the operation's explicit break or exception ends this loop.
    while True:
        # Show the selected run number on the hub display.
        hub.display.number(sel)
        # Wait for button release to avoid triggering multiple selections from one press.
        while hub.buttons.pressed():pwait(20)
        # Initialize an empty button press collection.
        p=()
        # Poll the buttons every 20 ms until one is pressed.
        while not p:p=hub.buttons.pressed();pwait(20)
        # Wait for button release to avoid triggering multiple selections from one press.
        while hub.buttons.pressed():pwait(20)
        # Select the previous run, wrapping from the lowest to the highest.
        if Button.LEFT in p:sel=hi if sel==lo else sel-1
        # Select the next run, wrapping from the highest to the lowest.
        elif Button.RIGHT in p:sel=lo if sel==hi else sel+1
        # Start the selected run on a center-button press.
        elif Button.CENTER in p:
            # Show orange while the mission is executing.
            hub.light.on(Color.ORANGE)
            # Reset drive references before continuing.
            reset()
            # Attempt the following operation; the matching exception handler deals with failure.
            try:
                # Execute the recorded command groups for the selected run.
                play(programs[sel])
                # Stop/coast the drive and attachment motors.
                halt(False)
                # Play a 1000 Hz completion beep lasting 300 ms.
                hub.speaker.beep(1000,300)
                # Advance after successful completion, returning to the first competition run after the last one.
                sel=first_run if sel>=hi else sel+1
            # Stop all motors after a center-button abort and retain the current run selection.
            except Aborted:halt(False)
            # Restore the startup battery-dependent menu light.
            hub.light.on(ready)
 
# ===== COMPETITION RUN DEFINITIONS =====
# Run 0: perform optional physical calibration in a clear area.
def run_0():
    # Measure gyro noise and motor speed limits; the robot will physically rotate.
    calibrate()
 
# Run 1: three marked mission sections using both attachments, followed by reverse return.
def run_1():
    # Drive forward 420 mm; speed 55.045% of the configured limit, acceleration 30% of the configured limit (default).
    move(420,.1009)
    # Drive backward 200 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-200,1)
    # Original marker separating mission sections; it has no effect on execution.
    ## end of first mission
    # Turn right 90 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(90,-.3923,-.5)
    # Drive forward 200 mm; speed 73.395% of the configured limit, acceleration 30% of the configured limit (default).
    move(200,.4679)
    # Turn left 92 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(-92,-.3923,-.5)
    # Intended simultaneous commands (if source-line tracing works): Drive forward 440 mm; speed 91.745% of the configured limit, acceleration 30% of the configured limit (default). Rotate attachment F 400 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    move(440,.8349), tool("F",-400,0,-.2)
    # Turn left 33 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(-33,-.3923,-.5)
    # Drive forward 200 mm; speed 18.35% of the configured limit, acceleration 30% of the configured limit (default).
    move(200,-.633)
    # Rotate attachment F 270 motor degrees clockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("F",270,0,-.2)
    # Drive backward 190 mm; speed 91.745% of the configured limit, acceleration 30% of the configured limit (default).
    move(-190,.8349)
    # Turn right 37 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(37,-.3923,-.5)
    # Original marker separating mission sections; it has no effect on execution.
    ## end of second mission
    # Rotate attachment A 220 motor degrees counterclockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-220,-.8,-.2)
    # Drive forward 117 mm; speed 18.35% of the configured limit, acceleration 30% of the configured limit (default).
    move(117,-.633)
    # Rotate attachment A 90 motor degrees clockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",90,-.8,-.2)
    # Drive forward 170 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(170,1)
    # Rotate attachment A 15 motor degrees counterclockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-15,-.8,-.2)
    # Drive backward 200 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-200,1)
    # The original has this turn commented out; it is not executed.
    ##turn(3,-.3923,-.5)
    # Rotate attachment A 50 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-50,0,-.2)
    # Drive forward 90 mm; speed 18.35% of the configured limit, acceleration 30% of the configured limit (default).
    move(90,-.633)
    # Rotate attachment A 90 motor degrees clockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",90,-.8,-.2)
    # Drive forward 120 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(120,1)
    # Rotate attachment A 20 motor degrees counterclockwise; speed 10% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-20,-.8,-.2)
    # Wait 500 ms without issuing a new motor stop.
    wait(500)
    # Drive forward 10 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(10,1)
    # Original marker separating mission sections; it has no effect on execution.
    ## end of third mission
    # Drive backward 100 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-100,1,1)
    # Rotate attachment A 90 motor degrees clockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    tool("A",90,1,1)
    # Drive backward 835 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-835,1,1)
 
# Run 2: drive forward, operate attachment F repeatedly, then reverse back.
def run_2():
    # Drive forward 710 mm; speed 75% of the configured limit, acceleration 30% of the configured limit (default).
    move(710,.5)
    # Rotate attachment F 170 motor degrees clockwise; speed 20% of the configured limit, acceleration 40% of the configured limit.
    tool("F",170,-.6,-.2)
    # Rotate attachment F 100 motor degrees counterclockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    tool("F",-100, 1, 1)
    # Rotate attachment F 100 motor degrees clockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    tool("F",100, 1, 1)
    # Rotate attachment F 90 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("F",-90)
    # Drive backward 100 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-100,1, 1)
    # Intended simultaneous commands (if source-line tracing works): Drive backward 600 mm; speed 100% of the configured limit, acceleration 100% of the configured limit. Rotate attachment F 250 motor degrees clockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-600,1, 1), tool("F",250,1,1)
 
# Run 3: turn and approach, operate attachment A, then reverse.
def run_3():
    # Drive forward 110 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(110,1)
    # Intended simultaneous commands (if source-line tracing works): Turn right 50 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit. Rotate attachment A 310 motor degrees clockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    turn(50,-.3923,-.5), tool("A",310,0,-.2)
    # Drive forward 315 mm; speed 36.695% of the configured limit, acceleration 30% of the configured limit (default).
    move(315,-.2661)
    # Rotate attachment A 80 motor degrees counterclockwise; speed 60% of the configured limit, acceleration 40% of the configured limit (default).
    tool("A",-80, 0.2)
    # Drive backward 10 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-10,1)
    # Rotate attachment A 60 motor degrees counterclockwise; speed 100% of the configured limit, acceleration 40% of the configured limit (default).
    tool("A",-60, 1)
    # Wait 20 ms without issuing a new motor stop.
    wait(20)
    # Drive backward 400 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-400,1)
 
# Run 4: multi-step driving and turning route with attachment A actions.
def run_4():
    # Drive forward 620 mm; speed 36.695% of the configured limit, acceleration 30% of the configured limit (default).
    move(620,-.2661)
    # Turn right 90 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(90,-.3923,-.5)
    # Drive forward 275 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(275,1)
    # Rotate attachment A 290 motor degrees clockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",290,0,-.2)
    # Turn left 94 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(-94,-.3923,-.5)
    # Drive forward 130 mm; speed 55.045% of the configured limit, acceleration 30% of the configured limit (default).
    move(130,.1009)
    # Wait 30 ms without issuing a new motor stop.
    wait(30)
    # Rotate attachment A 60 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-60,0,-.2)
    # Drive forward 120 mm; speed 55.045% of the configured limit, acceleration 30% of the configured limit (default).
    move(120,.1009)
    # Drive backward 80 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-80,1)
    # Drive forward 100 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(100,1)
    # Drive backward 20 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-20,1)
    # Rotate attachment A 80 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-80,0,-.2)
    # Drive backward 80 mm; speed 18.35% of the configured limit, acceleration 30% of the configured limit (default).
    move(-80,-.633)
    # Turn right 10 degrees; rate 30.385% of the configured limit, acceleration 25% of the configured limit.
    turn(10,-.3923,-.5)
    # Rotate attachment A 70 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-70,0,-.2)
    # Wait 30 ms without issuing a new motor stop.
    wait(30)
    # Drive backward 25 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-25,1)
    # Wait 30 ms without issuing a new motor stop.
    wait(30)
    # Drive backward 120 mm; speed 55.045% of the configured limit, acceleration 30% of the configured limit (default).
    move(-120,.1009)
    # Rotate attachment A 90 motor degrees counterclockwise; speed 50% of the configured limit, acceleration 40% of the configured limit.
    tool("A",-90,0,-.2)
    # Drive backward 23 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(-23,1)
    # Drive forward 120 mm; speed 100% of the configured limit, acceleration 30% of the configured limit (default).
    move(120,1)
 
# Run 5: long route using both attachments, multiple turns and reverse return.
def run_5():
    # Drive forward 260 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(260)
    # Turn right 90 degrees; rate 45% of the configured limit, acceleration 45% of the configured limit.
    turn(90,-.1,-.1)
    # Drive forward 450 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(450)
    # Turn left 20 degrees; rate 45% of the configured limit, acceleration 45% of the configured limit.
    turn(-20,-.1,-.1)
    # Drive forward 100 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(100)
    # Turn right 20 degrees; rate 45% of the configured limit, acceleration 45% of the configured limit.
    turn(20,-.1,-.1)
    # Drive forward 235 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(235)
    # Rotate attachment F 400 motor degrees clockwise; speed 95% of the configured limit, acceleration 95% of the configured limit.
    tool("F", 400, 0.9, 0.9)
    # Rotate attachment F 380 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("F", -380)
    # Drive forward 95 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(95)
    # Turn left 70 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(-70)
    # Drive forward 400 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(400)
    # Turn right 20 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(20)
    # Intended simultaneous commands (if source-line tracing works): Drive forward 175 mm; speed 20% of the configured limit, acceleration 50% of the configured limit; curve 2 degrees. Rotate attachment A 200 motor degrees clockwise; speed 50% of the configured limit, acceleration 50% of the configured limit. NOTE: preserved original -0,2 is two arguments (acceleration slider 0 and curve +2), not -0.2..
    move(175, -0.6, -0,2), tool("A",200, 0, 0)
    # Rotate attachment A 200 motor degrees counterclockwise; speed 100% of the configured limit, acceleration 100% of the configured limit.
    tool("A",-200, 1, 1)
    # Drive forward 110 mm; speed 20% of the configured limit, acceleration 40% of the configured limit.
    move(110, -0.6, -0.2)
    # Drive backward 90 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(-90)
    # Intended simultaneous commands (if source-line tracing works): Turn left 96 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default). Rotate attachment F 280 motor degrees clockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    turn(-96), tool("F",280)
    # Drive backward 400 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-400, 1, 1)
    # Turn right 45 degrees; rate 100% of the configured limit, acceleration 100% of the configured limit.
    turn(45, 1, 1)
    # Drive backward 500 mm; speed 100% of the configured limit, acceleration 100% of the configured limit.
    move(-500, 1, 1)
 
# Run 6: forward approach with attachment A, heading adjustments and reverse return.
def run_6():
    # Intended simultaneous commands (if source-line tracing works): Drive forward 610 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default). Rotate attachment A 400 motor degrees clockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    move(610), tool("A", 400)
    # Turn right 31 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(31)
    # Rotate attachment A 90 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("A",-90)
    # Drive forward 10 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default).
    move(10)
    # Turn right 3 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(3)
    # Rotate attachment A 160 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("A", -160)
    # Turn left 30 degrees; rate 100 deg/s requested, acceleration 25% of the configured limit (default).
    turn(-30, 100)
    # Intended simultaneous commands (if source-line tracing works): Drive backward 500 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default). Rotate attachment A 300 motor degrees clockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    move(-500), tool("A", 300)
 
# Run 7: forward approach and attachment A movements, followed by reverse travel.
def run_7():
    # Intended simultaneous commands (if source-line tracing works): Drive forward 420 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default). Rotate attachment A 35 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    move(420), tool("A", -35)
    # Rotate attachment A 120 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("A", -120)
    # Wait 50 ms without issuing a new motor stop.
    wait(50)
    # Drive backward 200 mm; speed 55% of the configured limit, acceleration 55% of the configured limit.
    move(-200, .1, .1)
    # Turn right 5 degrees; rate 30.385% of the configured limit (default), acceleration 25% of the configured limit (default).
    turn(5)
    # Rotate attachment A 70 motor degrees clockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    tool("A", 70)
    # Intended simultaneous commands (if source-line tracing works): Drive backward 300 mm; speed 100% of the configured limit (default), acceleration 30% of the configured limit (default). Rotate attachment A 100 motor degrees counterclockwise; speed 50% of the configured limit (default), acceleration 40% of the configured limit (default).
    move(-300), tool("A", -100)
 
# Build all eight mission plans at startup: 0 is calibration and 1-7 are competition runs.
programs={0:build(run_0),1:build(run_1),2:build(run_2),3:build(run_3),4:build(run_4),5:build(run_5),6:build(run_6),7:build(run_7)}
 
# ===== STARTUP AND CLEANUP =====
# Set the initial competition run again, as in the original source.
first_run = 1 
 
# Try to reserve the Bluetooth button for firmware-level program stopping.
try:hub.system.set_stop_button(Button.BLUETOOTH)
# Ignore unsupported configuration or traceback operations here, leaving the existing behavior unchanged.
except Exception:pass
# Set hub speaker volume to 90%.
hub.speaker.volume(90)
# Show red during hardware startup.
hub.light.on(Color.RED)
# Configure each mandatory drive motor.
for m in (left,right):
    # Raise the firmware drive motor acceleration limit to 6000 motor degrees/s squared if supported.
    try:m.control.limits(acceleration=6000)
    # Ignore unsupported configuration or traceback operations here, leaving the existing behavior unchanged.
    except Exception:pass
# Give the hardware 500 ms to settle before checking IMU readiness.
pwait(500)
# Restart the shared stopwatch for the startup readiness timeout.
clock.reset()
# Wait up to eight seconds for the IMU; the original proceeds even if it is not ready.
while not hub.imu.ready() and clock.time()<8000:pwait(20)
# Choose green or red based on the battery voltage measured once at startup.
ready=Color.GREEN if hub.battery.voltage()>=low_voltage_mv else Color.RED
# Restore the startup battery-dependent menu light.
hub.light.on(ready)
# Enter the main menu; unexpected errors or program exit lead to the cleanup below.
try:menu()
# Always execute this cleanup, even when an exception interrupts the operation.
finally:
    # Stop/coast the drive and attachment motors.
    halt(False)
    # Turn the hub status light off when the program exits.
    hub.light.off()
