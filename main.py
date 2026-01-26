from space_network_lib import SpaceEntity, Packet, SpaceNetwork
from satellite import Satellite

my_network = SpaceNetwork(level=1)
sat1 = Satellite("sat1", 100)
sat2 = Satellite("sat2", 200)
level1_packet = Packet(data="the level 1 message", sender=sat1, receiver=sat2)
my_network.send(level1_packet)