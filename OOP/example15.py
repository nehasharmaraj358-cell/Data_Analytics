"""
ABC :abstract base class
"""
from os import O_RANDOM
from abc import ABC, abstractmethod

class RBI (ABC):
    @abstractmethod
    def roi(self):
        pass

class SBI(RBI):
    def roi(self):
        print("8.5")

class HDFC(RBI):
    def roi(self):
        print("7.5")


sbi = SBI()
hdfc = HDFC()

sbi.roi()
hdfc.roi()

