def create_phone_number(lst: list) -> str:
 return f"({lst[0]}{lst[1]}{lst[2]}) {lst[3]}{lst[4]}{lst[5]}-{lst[6]}{lst[7]}{lst[8]}{lst[9]}"

def duplicate_encode(text: str) -> str:
    text_lower = text.lower()
    result = ""
    for char in text_lower:
        if text_lower.count(char) > 1:
            result = result + ")"
        else:
            result = result + "("
    return result

def is_valid_walk(walk: list) -> bool:
    if len(walk) != 10:
        return False
    if walk.count('n') == walk.count('s') and walk.count('w') == walk.count('e'):
        return True
    return False

def move_zeros(lst: list) -> list:
    result = []
    zeros = 0
    for num in lst:
        if num != 0:
            result.append(num)
        else:
            zeros = zeros + 1
    for i in range(zeros):
        result.append(0)
    return result

def find_uniq(lst: list):
    if lst[0] != lst[1] and lst[0] != lst[2]:
        return lst[0]
    if lst[1] != lst[0] and lst[1] != lst[2]:
        return lst[1]
    common = lst[0]
    for num in lst:
        if num != common:
            return num
    return common