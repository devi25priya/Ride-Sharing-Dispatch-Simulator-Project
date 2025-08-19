# 🚖 Ride-Sharing Dispatch Simulator


## 📌 Overview

The Ride-Sharing Dispatch Simulator is a simplified system that assigns drivers to riders based on distance and driver ratings.
The project demonstrates the use of queues and priority queues in managing real-world ride-sharing scenarios, similar to applications like Uber or Ola.

## Key features:

- Assigns drivers to riders dynamically.

- Ensures nearest drivers are matched first.

- Takes driver ratings into account when resolving conflicts.

- Maintains a ride history for tracking past trips.



---

## ✅ Advantages

- Efficient Dispatching: Matches the most suitable driver quickly.

- Fair Assignment: Considers both distance and ratings.

- Scalable Model: Can be extended for surge pricing, cancellation handling, etc.

- Educational Value: Helps students understand how queues and priority queues work in real-world applications.



---

## 🗂️ Data Structures Used

~ Queue → To manage incoming rider requests.

~ Priority Queue (Heap) → To assign drivers by priority (nearest distance, then highest rating).

~ List / Vector → To store ride history and maintain driver/rider records.



---

## 🎯 Usefulness

- Provides a real-world analogy to understand advanced data structures.

- Can be expanded into a more complex simulation (payment, surge pricing, wait times).

- Useful for Data Structures & Algorithms (DSA) practice.

- Demonstrates simulation of real-life systems using C++/Java/Python.



---

## 🛠️ Why We Use This Project

Ride-sharing is a common real-world problem where optimal assignment is critical.
This simulator shows how data structures can be applied to solve it efficiently.
It bridges the gap between theory (queues, heaps) and practical use cases (dispatch systems).


---

## 🔹Sample Output (when you run it)

###### 📥 Rider Alice added to queue
###### 📥 Rider Bob added to queue
###### ✅ Assigned Driver John to Rider Alice
###### ✅ Assigned Driver Raj to Rider Bob


---

## 📜 Ride History:
Driver John -> Rider Alice at Tue Aug 19 14:15:22 2025
Driver Raj -> Rider Bob at Tue Aug 19 14:15:22 2025

---
