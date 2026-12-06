Problem statement:
Remove First and Last Character
Task
Your goal is to write a function that removes the first and last characters of a string. You're given one parameter, the original string.
Important: Your function should handle strings of any length ≥ 2 characters. For strings with exactly 2 characters, return an empty string.
Solution statement:
def remove_char(s):
    return s[1 : -1]

def remove_char(s):
    return s[1:len(s)-1]

def remove_char(s):
    return '' if len(s) <= 2 else s[1:-1]

remove_char=lambda s: s[1:-1]

def remove_char(s):
    s = list(s)
    s.pop()
    s.pop(0)
    return ''.join(s)
