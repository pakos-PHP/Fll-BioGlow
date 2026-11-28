# Fll-BioGlow | SmegoBots | Explanation
# step()
# Advance a single generator and report whether it is still active.
# Uses next() and StopIteration.
# play() uses step(c) to discard generators that have finished.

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


# ===== WHAT THIS FUNCTION DOES =====
# step(c) advances a generator by one iteration. It returns True if the generator yields and
# False if it has finished, allowing the mission scheduler to remove completed operations.
