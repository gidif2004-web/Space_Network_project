from space_network_lib import Packet, SpaceNetwork, TemporalInterferenceError, DataCorruptedError, LinkTerminatedError, OutOfRangeError
from satellite import Satellite
from time import sleep
from custom_exception import BrokenConnectionError

def attempt_transmission(packet):
    flag = True
    while flag:
        try:
            my_network.send(packet)
            flag = False
        except TemporalInterferenceError :
            print("Interference, waiting...")
            sleep(2)
        except  DataCorruptedError :
            print("Data corrupted, retrying...")
        except (LinkTerminatedError):
            print ("link lost")
            raise BrokenConnectionError()
        except OutOfRangeError:
            print ("Target out of range")
            raise BrokenConnectionError()
             
my_network = SpaceNetwork(level=3)
sat1 = Satellite("sat1", 100)
sat2 = Satellite("sat2", 200)
level3_packet = Packet(data="the level 3 message", sender=sat1, receiver=sat2)
try:
    attempt_transmission(level3_packet)
except BrokenConnectionError:
    print("Transmission failed")