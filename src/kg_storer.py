import os
from dotenv import load_dotenv
from py2neo import Graph, Node, Relationship

# 加载环境变量
load_dotenv(dotenv_path="config/.env")

class KGStorer:
    def __init__(self):
        # 连接Neo4j数据库
        self.graph = Graph(
            os.getenv("NEO4J_URI"),
            auth=(os.getenv("NEO4J_USER"), os.getenv("NEO4J_PASSWORD"))
        )
        # 清空现有数据（仅测试用）
        self.graph.delete_all()
        print("✅ Neo4j连接成功，已清空测试数据")

    def store_events(self, events: list):
        """
        将抽取的事件列表存入Neo4j
        """
        for idx, event in enumerate(events):
            event_id = f"event_{idx+1}"
            
            # 1. 创建事件节点
            event_node = Node(
                "Event",
                name=event_id,
                event_type=event.get("event_type"),
                trigger=event.get("trigger"),
                time=event.get("time"),
                location=event.get("location")
            )
            self.graph.merge(event_node, "Event", "name")

            # 2. 创建事件类型节点并关联（对应事件分类体系）
            type_node = Node("EventType", name=event.get("event_type"))
            self.graph.merge(type_node, "EventType", "name")
            self.graph.merge(Relationship(event_node, "IS_TYPE_OF", type_node))

            # 3. 创建实体节点并关联
            for entity in event.get("entities", []):
                entity_node = Node(
                    entity["type"],
                    name=entity["name"]
                )
                self.graph.merge(entity_node, entity["type"], "name")
                # 事件涉及实体
                self.graph.merge(Relationship(event_node, "INVOLVES", entity_node))

            # 4. 创建其他关系
            for rel in event.get("relations", []):
                # 查找源节点和目标节点（简化处理，仅按名称匹配）
                source_node = self.graph.nodes.match(name=rel["source"]).first()
                target_node = self.graph.nodes.match(name=rel["target"]).first()
                if source_node and target_node:
                    self.graph.merge(Relationship(source_node, rel["type"], target_node))

            print(f"✅ 已存储事件 {idx+1}: {event.get('event_type')}")