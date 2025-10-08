from drone_commands import Drone
from drone_multipleDrones import MultipleDroneController

controller = MultipleDroneController("172.30.32.1", ["Drone1"])

controller.takeoffAll()

controller.up(20, "Drone1")

controller.moveAll(10, controller.forward)

controller.landAll()
controller.resetAll()
