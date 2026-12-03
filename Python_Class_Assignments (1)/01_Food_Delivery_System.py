# Assignment 1 - Scenario 4: Online Food Delivery System
import math
from collections import deque

restaurant = (6, 7)
# Status: 1 = Available, 0 = Busy. Idle time is in minutes.
partners = [
    {"id": "D101", "name": "Rahul", "location": (12, 11), "status": 1, "deliveries": 8, "rating": 5, "idle_time": 10},
    {"id": "D102", "name": "Anu", "location": (9, 8), "status": 1, "deliveries": 4, "rating": 4, "idle_time": 15},
    {"id": "D103", "name": "Kiran", "location": (9, 8), "status": 0, "deliveries": 4, "rating": 3, "idle_time": 0},
    {"id": "D104", "name": "John", "location": (11, 9), "status": 1, "deliveries": 2, "rating": 5, "idle_time": 20}
]
waiting_queue = deque()

# Calculate the straight-line distance between two locations.
def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)


def assign_order(order_id):
    best = None
    for partner in partners:
        # Ignore busy partners.
        if partner["status"] != 1:
            continue
        partner["distance"] = distance(partner["location"], restaurant)
        if best is None:
            best = partner
        # Priority 1: Fewest deliveries.
        elif partner["deliveries"] < best["deliveries"]:
            best = partner
        elif partner["deliveries"] == best["deliveries"]:
            # Priority 2: Highest rating.
            if partner["rating"] > best["rating"]:
                best = partner
            elif partner["rating"] == best["rating"]:
                # Priority 3: Nearest partner.
                if partner["distance"] < best["distance"]:
                    best = partner
                elif partner["distance"] == best["distance"]:
                    # Priority 4: Longest idle time.
                    if partner["idle_time"] > best["idle_time"]:
                        best = partner

    if best is None:
        waiting_queue.append(order_id)
        print("Order added to waiting queue:", order_id)
    else:
        best["status"] = 0
        best["deliveries"] += 1
        print("Delivery Assigned to", best["id"])


# When a partner becomes free, assign the oldest waiting order.
def partner_available(partner_id):
    for partner in partners:
        if partner["id"] == partner_id:
            partner["status"] = 1
            partner["idle_time"] = 0
            if waiting_queue:
                assign_order(waiting_queue.popleft())
            break


assign_order("ORD101")
# Expected output: Delivery Assigned to D104
# The question's D102 sample prioritizes distance, not the stated rules.
