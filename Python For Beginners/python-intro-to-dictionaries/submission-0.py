from typing import List, Dict

def create_dict(name: str, age: int) -> Dict[str, int]:
    dictt = {}
    dictt[name] = age

    return dictt

    
    


def list_to_dict(words: List[str]) -> Dict[str, int]:
    dictt = {}
    for i in range(len(words)):
        dictt[words[i]] = i

    return dictt




# don't modify code below this line
print(create_dict("Alice", 25))
print(create_dict("Jane", 35))
print(create_dict("Joe", 45))

print(list_to_dict(["Alice", "Jane", "Joe"]))
print(list_to_dict(["Apple", "Banana", "Watermelon", "Pineapple"]))
