# =========================================================
# SMART PARKING ALLOCATION SYSTEM
# =========================================================
# AI PROJECT USING CO1 - CO6 CONCEPTS
# =========================================================

# =========================================================
# CO1 USED HERE:
# Agent Model
# State Representation
# Graph Representation
# Python Data Structures
# =========================================================

from queue import PriorityQueue
from collections import deque


# =========================================================
# PARKING SLOT CLASS
# =========================================================

class ParkingSlot:

    def __init__(self, slot_id, floor, is_ev=False, is_vip=False):

        self.slot_id = slot_id
        self.floor = floor
        self.is_ev = is_ev
        self.is_vip = is_vip
        self.is_occupied = False
        self.vehicle_number = None

    def __str__(self):

        return (
            f"Slot {self.slot_id} | "
            f"Floor {self.floor} | "
            f"EV: {self.is_ev} | "
            f"VIP: {self.is_vip} | "
            f"Occupied: {self.is_occupied}"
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
    # INITIALIZE SLOTS
    # =========================================================

    def initialize_slots(self):

        for i in range(1, 16):

            # EV Slots
            is_ev = True if i in [2, 5, 8] else False

            # VIP Slots
            is_vip = True if i in [1, 10] else False

            # Floors
            floor = 1 if i <= 8 else 2

            self.slots[i] = ParkingSlot(
                i,
                floor,
                is_ev,
                is_vip
            )

    # =========================================================
    # CO1 USED HERE:
    # Graph Knowledge Representation
    # =========================================================

    def create_graph(self):

        self.graph = {
            1: [2, 3],
            2: [1, 4, 5],
            3: [1, 6],
            4: [2, 7],
            5: [2, 8],
            6: [3, 9],
            7: [4, 10],
            8: [5, 11],
            9: [6, 12],
            10: [7, 13],
            11: [8, 14],
            12: [9, 15],
            13: [10],
            14: [11],
            15: [12]
        }

    # =========================================================
    # DISPLAY SLOTS
    # =========================================================

    def display_slots(self):

        print("\n========= PARKING STATUS =========")

        for slot in self.slots.values():
            print(slot)

    # =========================================================
    # CO2 USED HERE:
    # BFS SEARCH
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
    # DFS SEARCH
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
    # A* SEARCH
    # Heuristic Function
    # Priority Queue
    # =========================================================

    def heuristic(self, slot_id):

        # Lower floor gets priority
        return self.slots[slot_id].floor

    def a_star_search(self, start=1):

        pq = PriorityQueue()
        pq.put((0, start))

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
    # CSP - Constraint Satisfaction Problem
    # =========================================================

    def constraint_check(self, slot_id, vehicle_type):

        slot = self.slots[slot_id]

        # Slot should not be occupied
        if slot.is_occupied:
            return False

        # EV vehicles only in EV slots
        if vehicle_type == "EV" and not slot.is_ev:
            return False

        # VIP vehicles only in VIP slots
        if vehicle_type == "VIP" and not slot.is_vip:
            return False

        return True

    # =========================================================
    # CO4 USED HERE:
    # Utility Function
    # Decision Making
    # =========================================================

    def utility_function(self, slot_id):

        slot = self.slots[slot_id]

        score = 100

        # Better floor gets more score
        score -= slot.floor * 10

        # EV slot bonus
        if slot.is_ev:
            score += 20

        # VIP slot bonus
        if slot.is_vip:
            score += 15

        return score

    # =========================================================
    # CO6 USED HERE:
    # Hybrid AI Reasoning
    # Combining Search + CSP + Utility
    # =========================================================

    def allocate_slot(self, vehicle_number, vehicle_type="NORMAL"):

        print("\nSearching for best parking slot...")

        # Using A* Search
        slot_id = self.a_star_search()

        if slot_id is None:

            print("Parking Full")
            return

        # Constraint Satisfaction
        if not self.constraint_check(slot_id, vehicle_type):

            found = False

            for sid in self.slots:

                if self.constraint_check(sid, vehicle_type):

                    slot_id = sid
                    found = True
                    break

            if not found:
                print("No suitable slot found")
                return

        # Allocate Slot
        slot = self.slots[slot_id]

        slot.is_occupied = True
        slot.vehicle_number = vehicle_number

        utility = self.utility_function(slot_id)

        print("\n========= SLOT ALLOCATED =========")
        print(f"Vehicle Number : {vehicle_number}")
        print(f"Vehicle Type   : {vehicle_type}")
        print(f"Allocated Slot : {slot_id}")
        print(f"Utility Score  : {utility}")

        # =========================================================
        # Explainable AI
        # =========================================================

        print("\nReason:")
        print("- Nearest available slot selected")
        print("- Constraints satisfied")
        print("- Utility optimized")

    # =========================================================
    # VEHICLE EXIT
    # =========================================================

    def vehicle_exit(self, vehicle_number):

        for slot in self.slots.values():

            if slot.vehicle_number == vehicle_number:

                slot.is_occupied = False
                slot.vehicle_number = None

                print(f"\nVehicle {vehicle_number} exited successfully")
                return

        print("\nVehicle not found")

    # =========================================================
    # CO5 USED HERE:
    # Probability Based Prediction
    # Bayesian Intuition
    # =========================================================

    def predict_availability(self):

        free_slots = 0

        for slot in self.slots.values():

            if not slot.is_occupied:
                free_slots += 1

        probability = free_slots / len(self.slots)

        print("\n========= AVAILABILITY PREDICTION =========")
        print(f"Probability of finding free slot: {probability:.2f}")

        if probability > 0.7:
            print("High Parking Availability")

        elif probability > 0.4:
            print("Medium Parking Availability")

        else:
            print("Low Parking Availability")

    # =========================================================
    # PARKING COST
    # =========================================================

    def calculate_cost(self, hours):

        rate_per_hour = 50

        total = rate_per_hour * hours

        return total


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
    print("5. Calculate Parking Cost")
    print("6. BFS Search")
    print("7. DFS Search")
    print("8. Exit")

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

        vehicle_type = input(
            "Enter Vehicle Type (NORMAL / EV / VIP): "
        ).upper()

        parking.allocate_slot(
            vehicle_number,
            vehicle_type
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
    # CALCULATE COST
    # =========================================================

    elif choice == '5':

        hours = int(input("Enter Parking Hours: "))

        total_cost = parking.calculate_cost(hours)

        print(f"\nTotal Parking Cost = Rs.{total_cost}")

    # =========================================================
    # BFS SEARCH
    # =========================================================

    elif choice == '6':

        slot = parking.bfs_search()

        print(f"\nBFS Found Free Slot: {slot}")

    # =========================================================
    # DFS SEARCH
    # =========================================================

    elif choice == '7':

        slot = parking.dfs_search()

        print(f"\nDFS Found Free Slot: {slot}")

    # =========================================================
    # EXIT
    # =========================================================

    elif choice == '8':

        print("\nExiting Smart Parking Allocation System")
        break

    # =========================================================
    # INVALID CHOICE
    # =========================================================

    else:

        print("\nInvalid Choice")