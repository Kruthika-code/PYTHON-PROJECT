=== LRU Cache Engine ===
Enter cache capacity (positive integer): 2

Cache initialized with capacity 2.
Commands: 'put <key> <value>', 'get <key>', 'view', 'exit'

Cache > put a 10
Stored: (a: 10)

Cache > put b 20
Stored: (b: 20)

Cache > get a
Cache HIT: a = 10

Cache > put c 30
Evicted LRU item: (b: 20)
Stored: (c: 30)

Cache > view
Cache (LRU -> MRU): a:10 -> c:30

Cache > get b
Cache MISS: 'b' not found.

Cache > exit
Exiting LRU Cache Engine. Goodbye!
