
"""
虽然在这个方法中定义的是两个int类型的数据，但是a,b如果传入的字符串类型也是会被执行成功的
"""
from typing import Optional, Dict, List, TypedDict

from pydantic import BaseModel, Field


def add(a: int, b: int) -> int:
    return a + b

def find_user(uid: Optional[int]) -> None:
    pass

score: Dict[str, int] = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
score2: Dict[str, List[int]] = {'a': [1,2,3], 'b': [4,5,6], 'c': [7,8,9], 'd': [10,11,12]}

if __name__ == '__main__':
    result = add("hello", "world")
    print(result)



class User(TypedDict):
    name: str
    age: int

user = User(name="Tom", age=25)
print(user)
print(type(user))
print(user["name"])



## Pydantic，是运行时强类型教验证库，提供了更强大的数据验证和解析功能，适用于需要在运行时进行数据验证的场景。相当于Java中Bean + Jackson + Validator
class SearchInput(BaseModel):
    query: str = Field(..., description="搜索关键字")
    max_results: int = Field(10, le= 20, ge=1, description="最大返回结果数量")
    language: Optional[str] = Field(default="ZH", description="搜索结果的语言")




