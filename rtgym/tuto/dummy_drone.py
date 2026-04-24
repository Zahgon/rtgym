import time
from threading import Thread, Lock
import random
import math


def clip(val, min_val, max_val):
    pass


class DummyRCDrone:
    def __init__(self,
                 mass=1.0,
                 friction=1.0,
                 communication_delay_min=0.02,
                 communication_delay_max=0.05,
                 max_vel=2.0,
                 world_size=1.0,
                 control_sleep=0.01):
        self.max_vel = max_vel
        self.mass = mass
        self.friction = friction
        self.communication_delay_min = communication_delay_min
        self.communication_delay_max = communication_delay_max
        self.world_size = world_size
        self.__lock_obs = Lock()
        self.__t_obs = time.time()
        self.__obs_pos_x = 0.0
        self.__obs_pos_y = 0.0
        self.__lock_act = Lock()
        self.__t_vel = time.time()
        self.__vel_x = 0.0
        self.__vel_y = 0.0
        self.control_sleep = control_sleep
        self.__run_th = Thread(target=self.__run, args=(), kwargs={}, daemon=True).start()

    def send_control(self, vel_x, vel_y):
        pass

    def get_observation(self):
        self.__lock_obs.acquire()
        o_pos_x = self.__obs_pos_x
        o_pos_y = self.__obs_pos_y
        self.__lock_obs.release()
        return o_pos_x, o_pos_y

    def _send_obs(self, pos_x, pos_y):
        pass

    def __send_act(self, vel_x, vel_y):
        pass

    def __send_obs(self, pos_x, pos_y):
        pass

    def __run(self):
        pass
