"""
Question (Problem Statement):
LRU Cache Engine
Write a Python program that simulates a fixed-capacity Least Recently Used
(LRU) Cache using OrderedDict:
- Set a positive integer capacity at startup.
- Commands:
  - put <key> <value> : Insert or update a key-value pair; evict the least
                        recently used item if capacity is exceeded.
  - get <key>         : Retrieve a value and mark it as most recently used.
  - view              : Show cache from least recently used to most recent.
  - exit              : Exit the program.
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: str):
        if key not in self.cache:
            return None
        # Mark key as most recently used
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: str, value: str):
        evicted = None
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value

        if len(self.cache) > self.capacity:
            evicted = self.cache.popitem(last=False)  # Remove oldest (LRU) item
        return evicted

    def display(self):
        if not self.cache:
            return "[Empty]"
        return " -> ".join(f"{k}:{v}" for k, v in self.cache.items())


def main():
    print("=== LRU Cache Engine ===")
    while True:
        cap_input = input("Enter cache capacity (positive integer): ").strip()
        if cap_input.lower() == "exit":
            print("Exiting LRU Cache Engine. Goodbye!")
            return
        try:
            capacity = int(cap_input)
            if capacity <= 0:
                print("Capacity must be greater than 0.\n")
                continue
            break
        except ValueError:
            print("Please enter a valid positive integer.\n")

    lru = LRUCache(capacity)
    print(f"\nCache initialized with capacity {capacity}.")
    print("Commands: 'put <key> <value>', 'get <key>', 'view', 'exit'\n")

    while True:
        user_input = input("Cache > ").strip()
        if not user_input:
            continue

        parts = user_input.split()
        cmd = parts[0].lower()

        if cmd == "exit":
            print("Exiting LRU Cache Engine. Goodbye!")
            break

        elif cmd == "put":
            if len(parts) < 3:
                print("Usage: put <key> <value>\n")
                continue
            key = parts[1]
            value = " ".join(parts[2:])
            evicted = lru.put(key, value)
            if evicted:
                print(f"Evicted LRU item: ({evicted[0]}: {evicted[1]})")
            print(f"Stored: ({key}: {value})\n")

        elif cmd == "get":
            if len(parts) != 2:
                print("Usage: get <key>\n")
                continue
            key = parts[1]
            result = lru.get(key)
            if result is None:
                print(f"Cache MISS: '{key}' not found.\n")
            else:
                print(f"Cache HIT: {key} = {result}\n")

        elif cmd == "view":
            print(f"Cache (LRU -> MRU): {lru.display()}\n")

        else:
            print("Unknown command! Use 'put', 'get', 'view', or 'exit'.\n")


if __name__ == "__main__":
    main()
