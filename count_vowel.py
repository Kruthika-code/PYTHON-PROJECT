Problem statement:
Return the number (count) of vowels in the given string.
We will consider a, e, i, o, u as vowels for this Kata (but not y).
The input string will only consist of lower case letters and/or spaces.
Solution statement:
def get_count(sentence):
    count = 0
    for char in sentence:
        if char in "aeiou":
            count += 1
    return count
# or 
def get_count(sentence):
    return sum(sentence.count(vowel) for vowel in "aeiou")
#or
def get_count(sentence):
    return sum(1 for char in sentence if char in "aeiou")
