from typing import Dict, List

class Horse:
    def __init__(self, name: str, age: int, type: str):
        self.name = name
        self.age = age
        self.type = type

    def get_characteristics(self) -> Dict[str, any]:
        return {'name': self.name, 'age': self.age, 'type': self.type}