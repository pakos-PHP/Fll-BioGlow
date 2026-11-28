# Fll-BioGlow | SmegoBots | Explanation
# build()
# Replay a mission definition to discover one new command per pass, then group by source line.
# Uses script, seen, Probe and line_of().
# build(run_1) returns a list of execution groups without executing recorded motor actions.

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


# ===== WHAT THIS FUNCTION DOES =====
# build(fn) converts a mission definition into ordered groups of recorded commands. It
# repeatedly discovers commands using Probe, and groups adjacent commands with the same known
# source line so they can run together.
