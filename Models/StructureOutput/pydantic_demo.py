from pydantic import BaseModel, Field
from typing import Optional


class Student(BaseModel):
    # name: str
    # -> that's how we can set default value
    name: str = "alfa"
    age: Optional[int] = None
    cgpa: float = Field(
        gt=0, lt=10, default=5, description="CGPA must be between 0 and 10"
    )


new_student = {"age": 25, "cgpa": 8.5}
# new_student = {"name": 32} -> will give error because name should be a string but we are passing an integer
student = Student(**new_student)

student_dict = dict(student)
# print(student)
print(student_dict)
