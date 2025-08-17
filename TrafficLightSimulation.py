from collections import deque
import time
class TrafficLight:
    def __init__(self):
        self.lights=deque(['Red','Green','Yellow'])
    def glow(self):
        while self.lights:
            light=self.lights.popleft()
            print(light)
            time.sleep(5)
            self.lights.append(light)
NewYorkTrafficLights=TrafficLight().glow()