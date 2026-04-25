# 练习 1：类型注解
# 需求：写一个函数 parse_user
# 输入：一个 dict（任意 key-value）
# 输出：如果输入里有 "name" 和 "age" 两个 key，返回 {"name": str, "age": int}
#       否则返回 None
# 要求：用完整的类型注解
from typing import Optional, Dict, Union, Any

def parse_user(data: Dict[str, Any]) -> Optional[Dict[str, Union[str, int]]]:
    if data.keys() >= {"name", "age"}:
        return {"name": str(data["name"]), "age": int(data["age"])}
    return None

# 测试
print(parse_user({"name": "Tom", "age": 25, "extra": "ignore"}))  # 期望：{"name": "Tom", "age": 25}
print(parse_user({"name": "Tom"}))  # 期望：None





# 练习 2：TypedDict
# 定义一个 ResearchState，用于 Deep Research Agent
# 字段：
#   - query: str                    (用户的原始问题)
#   - sub_questions: List[str]      (拆解后的子问题)
#   - search_results: List[Dict]    (每次搜索的结果)
#   - final_report: Optional[str]   (最终报告，开始时为 None)
from typing import TypedDict, List, Dict, Optional

class ResearchState(TypedDict):
    query: str
    sub_question: List[str]
    search_results: List[Dict]
    final_report: Optional[str]

# 创建一个初始状态
initial_state: ResearchState = {
    "query": "特斯拉和比亚迪的最新财报",
    "sub_questions": [],
    "search_results": [],
    "final_report": None,
}

print(initial_state)




# 练习 3：Pydantic
# 定义一个 ResearchTask model（以后 Deep Research Agent 会用）
# 要求至少 4 个字段，覆盖：
#   - 必填字段
#   - 带默认值的字段
#   - Optional 字段
#   - 有校验规则的字段（比如 ge/le、min_length）
#   - 每个字段都要有 description

from pydantic import BaseModel, Field
from typing import Optional, List

class ResearchTask(BaseModel):
    query: str = Field(..., description="用户的原始问题")
    sub_questions: List[str] = Field(default_factory=list, description="拆解后的子问题列表")
    search_results: List[Dict] = Field(default_factory=list, description="每次搜索的结果列表")
    final_report: Optional[str] = Field(default=None, description="最终报告，开始时为 None")
    max_sub_questions: int = Field(5, ge=1, le=10, description="最大拆解子问题数量，必须在 1 到 10 之间")

# 测试：创建一个合法的 和 一个非法的，看报错
task = ResearchTask(
    query="比比亚迪的财报和特斯拉的财报",
    sub_questions=[],
    search_results=[],
    final_report=None,
    max_sub_questions=19,
)
print(task.model_dump())