Problem statement:
We want make a package of goal kilos of chocolate. We have small bars (1 kilo each) and big bars (5 kilos each). Return the number of small bars to use, assuming we always use big bars before small bars. Return -1 if it can't be done.


make_chocolate(4, 1, 9) → 4
make_chocolate(4, 1, 10) → -1
make_chocolate(4, 1, 7) → 2

def make_chocolate(small, big, goal):
# Find max big bars we can use
    max_big = goal // 5
    if big < max_big:
        max_big = big
        
# Calculate leftover weight to cover with small bars
    remainder = goal - (max_big * 5)
    
# Check if we have enough small bars
    if remainder <= small:
        return remainder
    else:
        return -1
        
#other method

def make_chocolate(small, big, goal):
    # Take the smaller value: either all needed big bars or all available big bars
    needed_big = min(goal // 5, big)
    remainder = goal - (needed_big * 5)
    
    return remainder if remainder <= small else -1
    
#other method

def make_chocolate(small, big, goal):
    while big > 0 and goal >= 5:
        goal -= 5
        big -= 1
        
    return goal if goal <= small else -1
    
#other method

def make_chocolate(small, big, goal):
    remainder = goal - min(big, goal // 5) * 5
    return remainder if remainder <= small else -1
