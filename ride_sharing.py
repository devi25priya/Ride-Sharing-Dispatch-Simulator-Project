import heapq
from collections import deque
import random
import time

# Driver Class

class Driver:
    def __init__(self, driver_id, name, location, rating):
        self.driver_id = driver_id
        self.name = name
        self.location = location  # (x, y)
        self.rating = rating

    def __repr__(self):
        return f"Driver({self.name}, Loc={self.location}, Rating={self.rating})"

# Rider Class

class Rider:
    def __init__(self, rider_id, name, location):
        self.rider_id = rider_id
        self.name = name
        self.location = location

    def __repr__(self):
        return f"Rider({self.name}, Loc={self.location})"

# Ride-Sharing Dispatch System

class RideSharingSystem:
    def __init__(self):
        self.rider_queue = deque()       # Queue for riders
        self.available_drivers = []      # Min-Heap (priority queue)
        self.ride_history = []           # List to store ride history

    # Add rider request
    def add_rider(self, rider):
        self.rider_queue.append(rider)
        print(f"📥 Rider {rider.name} added to queue")

    # Add available driver
    def add_driver(self, driver, rider_location):
        distance = self.calculate_distance(driver.location, rider_location)
        # Priority: nearest first, then highest rating (negative because heapq is min-heap)
        priority = (distance, -driver.rating, driver.driver_id)
        heapq.heappush(self.available_drivers, (priority, driver))

    # Assign driver to rider
    def assign_driver(self):
        if not self.rider_queue:
            print("⚠️ No riders in queue")
            return

        rider = self.rider_queue.popleft()
        if not self.available_drivers:
            print(f"⚠️ No drivers available for {rider.name}")
            return

        # Get best driver from priority queue
        _, driver = heapq.heappop(self.available_drivers)
        print(f"✅ Assigned Driver {driver.name} to Rider {rider.name}")

        # Save ride history
        self.ride_history.append((driver, rider, time.ctime()))

    # Show ride history
    def show_history(self):
        if not self.ride_history:
            print("📭 No rides completed yet.")
            return

        print("\n📜 Ride History:")
        for trip in self.ride_history:
            driver, rider, t = trip
            print(f"Driver {driver.name} -> Rider {rider.name} at {t}")

    # Utility: distance calculation
    @staticmethod
    def calculate_distance(loc1, loc2):
        return abs(loc1[0] - loc2[0]) + abs(loc1[1] - loc2[1])


# Simulation Example

if __name__ == "__main__":
    system = RideSharingSystem()

    # Create riders
    r1 = Rider(1, "Alice", (2, 3))
    r2 = Rider(2, "Bob", (5, 6))
    system.add_rider(r1)
    system.add_rider(r2)

    # Create drivers
    d1 = Driver(1, "John", (1, 2), 4.9)
    d2 = Driver(2, "Emma", (6, 5), 4.7)
    d3 = Driver(3, "Raj", (3, 3), 4.8)

    # Add drivers into system (priority queue based on rider1's location first)
    system.add_driver(d1, r1.location)
    system.add_driver(d2, r1.location)
    system.add_driver(d3, r1.location)

    # Assign drivers to riders
    system.assign_driver()
    system.assign_driver()

    # Show history
    system.show_history()
