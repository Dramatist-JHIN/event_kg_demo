"""
知识图谱Schema定义（简化版，基于DuEE通用事件分类体系）
定义实体类型、关系类型、事件类型
"""

# 1. 实体类型定义
ENTITY_TYPES = [
    "Event",        # 事件实体（核心）
    "Person",       # 人物实体
    "Company",      # 企业实体
    "Location",     # 地点实体
    "Product"       # 产品实体
]

# 2. 关系类型定义
RELATION_TYPES = [
    "INVOLVES",     # 事件涉及实体
    "OCCURRED_AT",  # 事件发生在地点
    "OCCURRED_ON",  # 事件发生在时间
    "CAUSED_BY",    # 事件由...导致
    "LEADS_TO",     # 事件导致...
    "WORKS_AT",     # 人物任职于企业
    "IS_TYPE_OF"    # 事件属于某类型（对应事件分类体系）
]

# 3. 简化版事件类型（基于DuEE，仅保留高频类型）
EVENT_TYPES = [
    "高管变动",
    "监管处罚",
    "产品召回",
    "安全生产事故",
    "企业并购"
]