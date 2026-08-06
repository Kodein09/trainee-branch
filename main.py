class Person:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

class Employee(Person):
    def __init__(self, name: str, age: int, major: str, salary: float) -> None:
        super().__init__(name, age)
        self.major = major
        self.__salary = salary

user1 = Employee(
    name='Roy',
    age=21,
    major='Software Engineer',
    salary=200_000
)
