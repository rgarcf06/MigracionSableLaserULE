import os
Import("env")

def fix_bmi160(source, target, env):
    path = ".pio/libdeps/esp32-c3-devkitm-1/DFRobot_BMI160/DFRobot_BMI160.h"
    if os.path.exists(path):
        with open(path, "r") as f:
            content = f.read()
        content = content.replace("#include<arduino.h>", "#include<Arduino.h>")
        with open(path, "w") as f:
            f.write(content)

env.AddPreAction("buildprog", fix_bmi160)
