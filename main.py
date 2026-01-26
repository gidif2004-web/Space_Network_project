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
             

def smart_send_packet(packet, satellites):
    corrent = packet.receiver
    start = packet.sender
    middle_packet = None
    while corrent.distance_from_earth > start.distance_from_earth :
        best = None
        for sat in satellites:
            dist =  corrent.distance_from_earth - sat.distance_from_earth 
            if dist > 0 and dist <= 150:
                if best is None or dist > corrent.distance_from_earth - best.distance_from_earth:
                    best = sat
        if best is None:
            return
        if middle_packet is None:
            middle_packet = Packet(packet, best, corrent)
        else:
            middle_packet = RelayPacket(middle_packet, best, corrent)
        corrent = best
    attempt_transmission(middle_packet)




my_network = SpaceNetwork(level=6)
sat1 = Satellite("sat1", 100)
sat2 = Satellite("sat2", 150)
sat3 = Satellite("sat3", 200)
sat4 = Satellite("sat4", 250)
sat5 = Satellite("sat5", 400)
earth1 = EarthStation("earth1")
p_final = Packet("hello from earth!!", earth1, sat5)
try:
    smart_send_packet(p_final, [earth1,sat1, sat2, sat3, sat4, sat5])
except BrokenConnectionError:
    print("Transmission failed")
