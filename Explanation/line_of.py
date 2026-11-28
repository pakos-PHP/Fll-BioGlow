# Fll-BioGlow | SmegoBots | Explanation
# line_of()
# Recover the mission caller's line from a captured exception traceback.
# Uses trace, StringIO and print_exception. May return None on unsupported firmware.
# Matching line numbers let build() group commands written on one line.
# If traceback parsing fails, the mission still works but commands are recorded as separate groups.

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


# ===== WHAT THIS FUNCTION DOES =====
# line_of(e) extracts the caller's source line from a recorded exception traceback when
# supported. It returns None if extraction fails, which lets the builder fall back to separate
# command groups.
