# Fll-BioGlow | SmegoBots | Explanation
# halt()
# Stop/hold the drive motors or coast all motors, and clear the recorded velocity.
# Uses left, right, tools and shared vel.
# halt() holds drive wheels; halt(False) stops all motors.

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


# ===== WHAT THIS FUNCTION DOES =====
# halt(hold) clears the stored driving velocity. With hold=True it actively holds both drive
# wheels; with hold=False it stops/coasts all connected drive and attachment motors.
