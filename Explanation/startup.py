# Fll-BioGlow | SmegoBots | Explanation
# Build missions, configure startup and clean up
# Startup builds mission plans and configures the hub.
# The programs dictionary builds runs 0-7; the menu is entered only after startup checks.
# Startup uses robot setup, command wrappers, the mission builder and the menu.

# programs={0:build(run_0),1:build(run_1),2:build(run_2),3:build(run_3),4:build(run_4),5:build(run_5),6:build(run_6),7:build(run_7)}
#
# ===== STARTUP AND CLEANUP =====
# Set the initial competition run again, as in the original source.
# first_run = 1 
#
# Try to reserve the Bluetooth button for firmware-level program stopping.
# try:hub.system.set_stop_button(Button.BLUETOOTH)
# Ignore unsupported configuration or traceback operations here, leaving the existing behavior unchanged.
# except Exception:pass
# Set hub speaker volume to 90%.
# hub.speaker.volume(90)
# Show red during hardware startup.
# hub.light.on(Color.RED)
# Configure each mandatory drive motor.
# for m in (left,right):
    # Raise the firmware drive motor acceleration limit to 6000 motor degrees/s squared if supported.
#     try:m.control.limits(acceleration=6000)
    # Ignore unsupported configuration or traceback operations here, leaving the existing behavior unchanged.
#     except Exception:pass
# Give the hardware 500 ms to settle before checking IMU readiness.
# pwait(500)
# Restart the shared stopwatch for the startup readiness timeout.
# clock.reset()
# Wait up to eight seconds for the IMU; the original proceeds even if it is not ready.
# while not hub.imu.ready() and clock.time()<8000:pwait(20)
# Choose green or red based on the battery voltage measured once at startup.
# ready=Color.GREEN if hub.battery.voltage()>=low_voltage_mv else Color.RED
# Restore the startup battery-dependent menu light.
# hub.light.on(ready)
# Enter the main menu; unexpected errors or program exit lead to the cleanup below.
# try:menu()
# Always execute this cleanup, even when an exception interrupts the operation.
# finally:
    # Stop/coast the drive and attachment motors.
#     halt(False)
    # Turn the hub status light off when the program exits.
#     hub.light.off()
#


# ===== WHAT THIS FILE DOES =====
# This section builds all mission plans, configures the hub and drive motors, waits for IMU
# readiness, selects the battery status light and starts the menu. Its final cleanup stops the
# motors and switches off the light.
