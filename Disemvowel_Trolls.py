Problem statement:
Trolls are attacking your comment section!
A common way to deal with this situation is to remove all of the vowels from the trolls' comments, neutralizing the threat.
Your task is to write a function that takes a string and return a new string with all vowels removed.
For example, the string "This website is for losers LOL!" would become "Ths wbst s fr lsrs LL!".
Solution statement:
def disemvowel(s):
    for i in "aeiouAEIOU":
        s = s.replace(i,'')
    return s

def disemvowel(string):
    return "".join(c for c in string if c.lower() not in "aeiou")

def disemvowel(string):
    return re.sub(r"[aeiouAEIOU]", "", string)

def disemvowel(string):
    vowels = 'aeiouAEIOU'
    new_string = ''
    for i in string:
    	if i not in vowels:
        	new_string+= i 
    return new_string
