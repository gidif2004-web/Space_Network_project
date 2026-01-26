from space_network_lib import Packet, SpaceNetwork, TemporalInterferenceError, DataCorruptedError
from satellite import Satellite
from time import sleep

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
            
             
my_network = SpaceNetwork(level=2)
sat1 = Satellite("sat1", 100)
sat2 = Satellite("sat2", 200)
level2_packet = Packet(data="the level 2 message", sender=sat1, receiver=sat2)
attempt_transmission(level2_packet)