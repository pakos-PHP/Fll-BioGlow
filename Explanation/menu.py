# Fll-BioGlow | SmegoBots | Explanation
# menu()
# Show selected run, navigate with buttons, run the selected mission and handle cancellation.
# Uses hub, Button, Color, programs, first_run, pwait, reset, play, halt, ready and Aborted.
# Left/right choose a run; center starts it; center during cooperative execution requests an abort.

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


# ===== WHAT THIS FUNCTION DOES =====
# menu() displays the selected run, handles left/right selection and starts the selected mission
# with the center button. It resets the robot before each run, handles aborts and updates the
# light and run selection.
