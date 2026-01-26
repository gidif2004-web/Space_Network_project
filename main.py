from space_network_lib import  *
from custom_exception import BrokenConnectionError
from time import sleep


class Satellite(SpaceEntity):
    
    def __init__(self, name, distance_from_earth):
        super().__init__(name, distance_from_earth)

    def receive_signal(self, packet):
        if isinstance(packet, RelayPacket):
            inner_packet = packet.data
            print(f"Unwrapping and forwarding to {inner_packet.receiver}")
            attempt_transmission(inner_packet)
        else:
            print(f"Final destination reached: {packet.data}")


class RelayPacket(Packet):
    def __init__(self, packet_to_relay, sender, proxy):
        super().__init__(packet_to_relay, sender, proxy)
 
    def __repr__(self):
        return (f"RelayPacket (Relaying [{self.data}] to  {self.receiver} from {self.sender})")
    

class EarthStation(SpaceEntity):    
    def __init__(self, name):
        super().__init__(name, 0)

    def receive_signal(self, packet):
        pass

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
             




my_network = SpaceNetwork(level=4)
sat1 = Satellite("sat1", 100)
sat2 = Satellite("sat2", 200)
sat3 = Satellite("sat3", 300)
sat4 = Satellite("sat4", 400)
earth1 = EarthStation("earth1")
p_final = Packet("hello from earth!!", sat3, sat4)
p_sat2_to_sat4 = RelayPacket(p_final, sat2, sat3)
p_sat1_to_sat4 = RelayPacket(p_sat2_to_sat4, sat1, sat2)
p_earth_to_sat4 = RelayPacket(p_sat1_to_sat4, earth1, sat1)
try:
    attempt_transmission(p_earth_to_sat4)
except BrokenConnectionError:
    print("Transmission failed")