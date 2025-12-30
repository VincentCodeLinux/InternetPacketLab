import time
import random
from collections import deque


# Define a Packet class to represent each packet sent by Alice
class Packet:
    def __init__(self, packet):
        #Representation for packets that Alice will send
        self.packet = packet


# Define Alice's computer that periodically generates packets
class Alice:
    def __init__(self):
        #Packet queue
        self.packets = deque()
    # A queue for storing packets

    def create_packet(self):
        #Randomaly assignes a packet a number between 1-10
        packet = random.randint(1,10)
        each_packet = Packet(packet)
        #Creates a packet
        self.packets.append(each_packet)
        print("Alice created a packet", packet)

    # Generate a random packet ID
    # Packet content

    def has_packets(self):
        return len(self.packets) > 0

    def get_next_packet(self):
        if self.has_packets():
            #Deletes/sets the packets back
            return self.packets.popleft()
        return None


# Get the next packet in queue


# Define Bob's computer that receives and reads packets
class Bob:
    def __init__(self):
        #Packet Queue
        self.packets = deque()

    # A queue for packets received by Bob

    def receive_packet(self, packet):
        #Creates packet for bob to receive
        self.packets.append(packet)
        print("Bob has checked/received a packet", packet.packet)

    def check_for_packets(self):
        #Checkes for packet value
        return len(self.packets) > 0

    def read_packet(self):
        if self.check_for_packets():
            packet = self.packets.popleft()
            print("Bob read the packet", packet.packet)


# Read and remove the packet


# Define an InternetProcess that delivers Alice's packets to Bob
class InternetProcess:
    def __init__(self, Alice, Bob):
        #Alice instance
        self.Alice = Alice
        #Bob instance
        self.Bob = Bob

    def deliver_packets(self):
        #Delevery of packet code
        if self.Alice.has_packets():
            packet = self.Alice.get_next_packet()
            self.Bob.receive_packet(packet)


# Main Simulation Function
if __name__ == "__main__":
# Create Alice's instance
# Create Bob's instance
    Alice = Alice()
    Bob = Bob()
    internet = InternetProcess(Alice, Bob)



# Simulate the process 10 times
    #  Creates a loops that goes through the process 10 times
    for i in range(10):
        print("\nStep", i + 1)

# Alice may create a new packet randomly
        #I wasnt sure on this one but I made it so it randomly sends a packet or not
        if random.choice([True, False]):
            Alice.create_packet()

# Internet delivers any packets from Alice to Bob
        internet.deliver_packets()

# Bob checks for and reads any received packets
        if Bob.check_for_packets():
            Bob.read_packet()

# Pause to simulate time passing
        #Repeats every 1 second
        time.sleep(1)