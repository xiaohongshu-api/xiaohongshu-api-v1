# This code is a translation from Java to Python, utilizing standard libraries.

import random
import time

class XRayTraceID:
    atomic_integer = random.randint(0, 2**31 - 1)

    def generate_a(self, current_time):
        global atomic_integer
        value1 = (current_time << 23) | (self.atomic_integer & 8388607)
        self.atomic_integer += 1
        value2 = random.getrandbits(64)
        return [value1, value2]

    def get_xray(self):
        current_time = int(time.time() * 1000)
        values = self.generate_a(current_time)
        formatted_string = "{:016x}{:016x}".format(values[0], values[1])
        return formatted_string
xray = XRayTraceID()
if __name__ == "__main__":
    
    xray = xray.get_xray()
    print(xray)