Task
You get an array of numbers, return the sum of all of the positives ones.

Example
[1, -4, 7, 12] => 
1
+
7
+
12
=
20
1+7+12=20

Solution statement:
def positive_sum(arr):
    return sum(x for x in arr if x > 0)
