probleum statement:
Complete the solution so that it reverses the string passed into it.
'world'  =>  'dlrow'
'word'   =>  'drow'

solvn statment:
def solution(string):
    return string[::-1]

def solution(string):
    return "".join(reversed(string))
