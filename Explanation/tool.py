# Fll-BioGlow | SmegoBots | Explanation
# tool()
# Run a relative rotation on an optional attachment motor, with a blocking jam watchdog.
# Uses tools, frac, clamp, halt, Stop, StopWatch, vel and together.
# tool('A', 90) records a +90 motor-degree rotation; block=False allows the next group to proceed before completion.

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


# ===== WHAT THIS FUNCTION DOES =====
# tool() rotates a selected attachment motor by a relative angle with the configured speed and
# acceleration. It can wait for completion or return immediately, and blocking operations
# monitor progress to detect a stalled attachment.
