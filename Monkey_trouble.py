Problem statement:
We have two monkeys, a and b, and the parameters a_smile and b_smile indicate if each is smiling. We are in trouble if they are both smiling or if neither of them is smiling. Return True if we are in trouble.
Solution statement:
def monkey_trouble(a_smile, b_smile):
  return ((a_smile and  b_smile) or(not a_smile and not b_smile))
  
# other method

def monkey_trouble(a_smile, b_smile):
  if a_smile and b_smile:
    return True
  if not a_smile and not b_smile:
    return True
  return False
  
# other method

def monkey_trouble(a_smile, b_smile):
  return (a_smile == b_smile)
