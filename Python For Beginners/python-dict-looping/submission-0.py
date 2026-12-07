from typing import Dict, List # this adds type hints for List and Dict

def get_dict_keys(age_dict: Dict[str, int]) -> List[str]:
    count = 0
    name = []
    for key in age_dict:
        name.append(key)
        count += 1

    return name

def get_dict_values(age_dict: Dict[str, int]) -> List[int]:
    count = 0
    age = []
    for key in age_dict:
        age.append(age_dict[key])
        count += 1

    return age   

# do not modify below this line
dict_1 = {"John": 25, "Doe": 30, "Jane": 22}
dict_2 = {"NeetCode": 24, "NeetCode2": 25, "NeetCode3": 26}

print(get_dict_keys(dict_1))
print(get_dict_keys(dict_2))

print(get_dict_values(dict_1))
print(get_dict_values(dict_2))
