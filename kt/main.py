#task1

def get_sum(count1, count2) :
    return count1 + count2 
print(get_sum(1, 16))

#task2

def  count_capital_letters(letter: str) -> int :
    count = 0
    for char in letter:
        if char.isupper():
            count += 1 
    return count
print(count_capital_letters("Hello WorlD"))

#task3

def decode_string(text: str)-> str :   
    text_low = text.lower()
    answer = []
    for i in range(len(text_low)):
        char = text_low[i]

#task4

def  get_odd_count(text: str) -> int :
    count = 0
    for char in text:
        even = int(char)
        if even % 2 == 1 or even == 0:
            count += 0
        else:
            count += 1
    return count

print(get_odd_count("1357902"))

#task5 

def check_access( has_keycard: bool, has_fingerprint: bool, is_alarm: bool, is_daylight: bool )-> bool:
   return not is_alarm and (has_fingerprint or(has_keycard and is_daylight))
print(check_access(True, False, False, False))
    
