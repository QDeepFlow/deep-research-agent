1. 类型注解（typing）         —— 15 分钟
   └─ 为什么学：LangGraph 代码里到处都是

2. TypedDict                  —— 20 分钟
   └─ 为什么学：LangGraph 的 State 就是它

3. Pydantic                   —— 30 分钟
   └─ 为什么学：工具（tool）的参数定义都用它

4. 搭项目骨架 + 写笔记         —— 25 分钟
   └─ 为什么做：养成"学完就沉淀"的习惯

思考题 A：TypedDict vs Pydantic BaseModel vs @dataclass，三个都能"定义结构化数据"，你觉得它们各自的适用场景是什么？

TypedDict： 性能开销小，适合在代码中使用，主要是用在一些数据结构的定义，比如State的定义，提供了类型检查功能，但是没有复杂的验证功能
就是一个dict
Pydantic BaseModel : 一般是用在API的接口中的数据验证和序列化，提供给有丰富的检查功能，但是性能开销大，每次都要进行复杂的验证
是一个class, 并且具有很多的功能
@dataclass： 定义一个类，然后你不需要初始化init等魔法方法，然后主要是用在代码中的一些数据结构的定义，性能开销小，适合在代码中使用
是一个class, 但是没有pydantic的功能