import time
import board
import digitalio
from reed_switch import ReedSwitch

REED_SWITCH_PIN = board.P0_17

reed_switch = ReedSwitch(
    pin=REED_SWITCH_PIN,
    pull=digitalio.Pull.UP,
    direction=digitalio.Direction.INPUT
)

led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT
led.value = False

prev_closed = None

while True:
    closed = reed_switch.is_closed
    led.value = closed
    if closed:
        print("Reed closed")
    else:
        print("Reed opened")
    prev_closed = closed

    time.sleep(0.03)