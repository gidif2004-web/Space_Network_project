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
earth1 = EarthStation("earth1")
p_final = Packet(data = "hello from earth!!", sender=sat1, receiver=sat2)
p_earth_to_sat1 = RelayPacket(p_final, earth1, sat1)
try:
    attempt_transmission(p_earth_to_sat1)
except BrokenConnectionError:
    print("Transmission failed")