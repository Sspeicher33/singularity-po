import numpy as np
import time
import sys

print("\033[95m--- 11D Pulse Monitor: Initialized ---\033[0m")
try:
    while True:
        pulse = np.random.standard_normal(3)
        sys.stdout.write(f"\rENTROPY FLUX: X:{pulse[0]:>6.2f} Y:{pulse[1]:>6.2f} Z:{pulse[2]:>6.2f} | STATUS: MONITORING")
        sys.stdout.flush()
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\n\033[91mField Grounded.\033[0m")
