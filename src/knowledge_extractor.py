import os
import json
from dotenv import load_dotenv
from openai import OpenAI
# 若用文心一言，取消下面注释
# import erniebot

# 加载环境变量
load_dotenv(dotenv_path="config/.env")

class KnowledgeExtractor:
    def __init__(self):
        # 初始化大模型客户端（二选一）
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        # 文心一言初始化
        # erniebot.api_type = "aistudio"
        # erniebot.access_token = os.getenv("EB_API_KEY")

    def extract_events(self, text: str) -> list:
        """
        从新闻文本中抽取事件三元组，返回结构化JSON
        """
        # 设计Prompt，让大模型按指定格式输出
        prompt = f"""
你是一个专业的事件抽取助手，请从以下新闻文本中抽取事件信息，严格按JSON格式输出，不要有其他文字。

要求：
1. 事件类型只能从以下列表中选择：{json.dumps(EVENT_TYPES, ensure_ascii=False)}
2. 抽取实体类型：人物(Person)、企业(Company)、地点(Location)、时间(Time)
3. 输出格式示例：
[
  {{
    "event_type": "高管变动",
    "trigger": "辞去",
    "entities": [
      {{"name": "张三", "type": "Person"}},
      {{"name": "百度", "type": "Company"}}
    ],
    "relations": [
      {{"source": "张三", "target": "百度", "type": "WORKS_AT"}},
      {{"source": "事件1", "target": "张三", "type": "INVOLVES"}}
    ],
    "time": "2026-03-31",
    "location": "北京"
  }}
]

新闻文本：
{text}
        """

        # 调用大模型（OpenAI示例）
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1  # 低温保证输出稳定
        )
        result_text = response.choices[0].message.content.strip()

        # 文心一言调用示例
        # response = erniebot.ChatCompletion.create(
        #     model="ernie-3.5",
        #     messages=[{"role": "user", "content": prompt}],
        #     temperature=0.1
        # )
        # result_text = response.result.strip()

        # 解析JSON输出
        try:
            # 清理可能的Markdown格式
            if result_text.startswith("```json"):
                result_text = result_text[7:]
            if result_text.endswith("```"):
                result_text = result_text[:-3]
            events = json.loads(result_text)
            return events
        except Exception as e:
            print(f"JSON解析失败: {e}")
            print(f"大模型输出: {result_text}")
            return []

# 导入Schema中的事件类型
from src.schema import EVENT_TYPES