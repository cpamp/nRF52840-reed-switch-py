import digitalio

class ReedSwitch:
    _switch = None
    _pull = None

    def __init__(self, pin, pull, direction):
        reed_switch = digitalio.DigitalInOut(pin)
        reed_switch.direction = direction
        reed_switch.pull = pull
        self._pull = pull
        self._switch = reed_switch

    @property
    def is_closed(self) -> bool:
        return not self._switch.value if self._pull == digitalio.Pull.UP else self._switch.value
