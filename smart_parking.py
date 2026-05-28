# =========================================================
# SMART PARKING ALLOCATION SYSTEM
# =========================================================
# TOTAL SLOTS = 48
# RESERVED SLOTS = 5
# NORMAL PARKING = Rs.50
# RESERVED PARKING = Rs.60
# =========================================================

# =========================================================
# CO1 USED HERE:
# Agent Model
# State Space Representation
# Graph Representation
# Python Data Structures
# =========================================================

from queue import PriorityQueue
from collections import deque
import time


# =========================================================
# PARKING SLOT CLASS
# =========================================================

class ParkingSlot:

    def __init__(self, slot_id, floor):

        self.slot_id = slot_id
        self.floor = floor

        self.is_occupied = False
        self.vehicle_number = None

        # =========================================================
        # RESERVED SLOT
        # =========================================================

        self.is_reserved = False

        # =========================================================
        # PARKING TIMER
        # =========================================================

        self.entry_time = None

    def __str__(self):

        if self.is_reserved:
            status = "Reserved"

        elif self.is_occupied:
            status = "Occupied"

        else:
            status = "Free"

        return (
            f"Slot {self.slot_id} | "
            f"Floor {self.floor} | "
            f"Status: {status}"
        )


# =========================================================
# SMART PARKING SYSTEM
# =========================================================

class SmartParkingSystem:

    def __init__(self):

        self.slots = {}
        self.graph = {}

        self.initialize_slots()
        self.create_graph()

    # =========================================================
    # INITIALIZE 48 SLOTS
    # =========================================================

    def initialize_slots(self):

        # =========================================================
        # RESERVED SLOT NUMBERS
        # =========================================================

        reserved_slots = [5, 11, 18, 27, 35]

        for i in range(1, 49):

            floor = 1 if i <= 24 else 2

            self.slots[i] = ParkingSlot(i, floor)

            # =========================================================
            # RESERVED SLOT ASSIGNMENT
            # =========================================================

            if i in reserved_slots:
                self.slots[i].is_reserved = True

    # =========================================================
    # CO1 USED HERE:
    # GRAPH REPRESENTATION
    # =========================================================

    def create_graph(self):

        for i in range(1, 49):

            neighbors = []

            if i - 1 >= 1:
                neighbors.append(i - 1)

            if i + 1 <= 48:
                neighbors.append(i + 1)

            self.graph[i] = neighbors

    # =========================================================
    # DISPLAY PARKING SLOTS
    # =========================================================

    def display_slots(self):

        print("\n========= PARKING STATUS =========")

        for slot in self.slots.values():
            print(slot)

    # =========================================================
    # CO2 USED HERE:
    # BFS SEARCH ALGORITHM
    # =========================================================

    def bfs_search(self, start=1):

        visited = set()

        queue = deque([start])

        while queue:

            node = queue.popleft()

            if node not in visited:

                visited.add(node)

                if not self.slots[node].is_occupied:
                    return node

                for neighbor in self.graph[node]:
                    queue.append(neighbor)

        return None

    # =========================================================
    # CO2 USED HERE:
    # DFS SEARCH ALGORITHM
    # =========================================================

    def dfs_search(self, start=1):

        visited = set()

        stack = [start]

        while stack:

            node = stack.pop()

            if node not in visited:

                visited.add(node)

                if not self.slots[node].is_occupied:
                    return node

                for neighbor in self.graph[node]:
                    stack.append(neighbor)

        return None

    # =========================================================
    # CO2 USED HERE:
    # A* SEARCH ALGORITHM
    # HEURISTIC FUNCTION
    # PRIORITY QUEUE
    # =========================================================

    def heuristic(self, slot_id):

        return self.slots[slot_id].floor

    def a_star_search(self):

        pq = PriorityQueue()

        pq.put((0, 1))

        visited = set()

        while not pq.empty():

            cost, node = pq.get()

            if node not in visited:

                visited.add(node)

                if not self.slots[node].is_occupied:
                    return node

                for neighbor in self.graph[node]:

                    priority = cost + self.heuristic(neighbor)

                    pq.put((priority, neighbor))

        return None

    # =========================================================
    # CO3 USED HERE:
    # CONSTRAINT SATISFACTION PROBLEM (CSP)
    # =========================================================

    def constraint_check(self, slot_id, parking_type):

        slot = self.slots[slot_id]

        # RESERVED VEHICLE
        if parking_type == "RESERVED":

            if not slot.is_reserved:
                return False

        # NORMAL VEHICLE
        else:

            if slot.is_reserved:
                return False

        # OCCUPIED SLOT CHECK
        if slot.is_occupied:
            return False

        return True

    # =========================================================
    # CO4 USED HERE:
    # UTILITY FUNCTION
    # DECISION MAKING
    # =========================================================

    def utility_function(self, slot_id):

        slot = self.slots[slot_id]

        score = 100

        # LOWER FLOOR PREFERRED
        score -= slot.floor * 10

        return score

    # =========================================================
    # CO6 USED HERE:
    # HYBRID AI REASONING
    # SEARCH + CSP + UTILITY
    # =========================================================

    def allocate_slot(self, vehicle_number, parking_type):

        print("\nSearching for best parking slot...")

        # =========================================================
        # A* SEARCH
        # =========================================================

        slot_id = self.a_star_search()

        if slot_id is None:

            print("Parking Full")
            return

        # =========================================================
        # CSP CONSTRAINT CHECK
        # =========================================================

        if not self.constraint_check(slot_id, parking_type):

            found = False

            for sid in self.slots:

                if self.constraint_check(sid, parking_type):

                    slot_id = sid
                    found = True
                    break

            if not found:

                print("No suitable slot available")
                return

        slot = self.slots[slot_id]

        slot.is_occupied = True
        slot.vehicle_number = vehicle_number

        # =========================================================
        # TIMER START
        # =========================================================

        slot.entry_time = time.time()

        utility = self.utility_function(slot_id)

        print("\n========= SLOT ALLOCATED =========")
        print(f"Vehicle Number : {vehicle_number}")
        print(f"Parking Type   : {parking_type}")
        print(f"Allocated Slot : {slot_id}")
        print(f"Utility Score  : {utility}")

    # =========================================================
    # VEHICLE EXIT
    # =========================================================

    def vehicle_exit(self, vehicle_number):

        for slot in self.slots.values():

            if slot.vehicle_number == vehicle_number:

                # =========================================================
                # TIMER END
                # =========================================================

                exit_time = time.time()

                total_seconds = exit_time - slot.entry_time

                total_minutes = total_seconds / 60

                total_hours = total_minutes / 60

                if total_hours < 1:
                    total_hours = 1

                total_hours = round(total_hours)

                # =========================================================
                # RESERVED = 60
                # NORMAL = 50
                # =========================================================

                if slot.is_reserved:
                    total_cost = total_hours * 60

                else:
                    total_cost = total_hours * 50

                slot.is_occupied = False
                slot.vehicle_number = None
                slot.entry_time = None

                print("\n========= VEHICLE EXIT =========")
                print(f"Vehicle Number : {vehicle_number}")
                print(f"Parking Time   : {total_minutes:.2f} minutes")
                print(f"Parking Cost   : Rs.{total_cost}")

                return

        print("\nVehicle not found")

    # =========================================================
    # CO5 USED HERE:
    # PROBABILITY BASED PREDICTION
    # =========================================================

    def predict_availability(self):

        free_slots = 0

        for slot in self.slots.values():

            if not slot.is_occupied:
                free_slots += 1

        probability = free_slots / 48

        print("\n========= AVAILABILITY PREDICTION =========")
        print(f"Probability of free slot: {probability:.2f}")

        if probability > 0.7:
            print("High Availability")

        elif probability > 0.4:
            print("Medium Availability")

        else:
            print("Low Availability")


# =========================================================
# MAIN PROGRAM
# =========================================================

parking = SmartParkingSystem()

while True:

    print("\n")
    print("========= SMART PARKING MENU =========")
    print("1. Display Parking Slots")
    print("2. Allocate Parking Slot")
    print("3. Vehicle Exit")
    print("4. Predict Availability")
    print("5. BFS Search")
    print("6. DFS Search")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    # =========================================================
    # DISPLAY SLOTS
    # =========================================================

    if choice == '1':

        parking.display_slots()

    # =========================================================
    # ALLOCATE SLOT
    # =========================================================

    elif choice == '2':

        vehicle_number = input("Enter Vehicle Number: ")

        parking_type = input(
            "Enter Parking Type (NORMAL / RESERVED): "
        ).upper()

        parking.allocate_slot(
            vehicle_number,
            parking_type
        )

    # =========================================================
    # VEHICLE EXIT
    # =========================================================

    elif choice == '3':

        vehicle_number = input("Enter Vehicle Number: ")

        parking.vehicle_exit(vehicle_number)

    # =========================================================
    # PREDICT AVAILABILITY
    # =========================================================

    elif choice == '4':

        parking.predict_availability()

    # =========================================================
    # BFS SEARCH
    # =========================================================

    elif choice == '5':

        slot = parking.bfs_search()

        print(f"\nBFS Found Free Slot: {slot}")

    # =========================================================
    # DFS SEARCH
    # =========================================================

    elif choice == '6':

        slot = parking.dfs_search()

        print(f"\nDFS Found Free Slot: {slot}")

    # =========================================================
    # EXIT
    # =========================================================

    elif choice == '7':

        print("\nExiting Smart Parking Allocation System")
        break

    # =========================================================
    # INVALID CHOICE
    # =========================================================

    else:

        print("\nInvalid Choice")               
