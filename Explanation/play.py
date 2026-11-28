# Fll-BioGlow | SmegoBots | Explanation
# play()
# STUDY ONLY: extracted from afentiko.py; not a standalone robot program.
# Keep using the original afentiko.py to run the real robot.
# Run command groups in order and advance active generators cooperatively.
# Uses step, tick and together; calls the recorded real functions.
# Commands on one source line can overlap if traceback grouping works; do not group two drive commands.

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
