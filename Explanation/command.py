# Fll-BioGlow | SmegoBots | Explanation
# command()
# Wrap operations so a mission can be recorded without executing motors during startup.
# Uses script, seen and Probe. The nested call() is part of this function.
# move=command(move) replaces the public name with a recorder while preserving the original function in a closure.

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


# ===== WHAT THIS FUNCTION DOES =====
# command(fn) creates a wrapper that records the function and its arguments instead of executing
# it immediately. Its nested call() skips previously recorded commands and raises Probe when
# discovering a new command.
