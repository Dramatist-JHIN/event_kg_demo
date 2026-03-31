from src.knowledge_extractor import KnowledgeExtractor
from src.kg_storer import KGStorer

def main():
    # 1. 读取测试新闻文本
    with open("data/sample_news.txt", "r", encoding="utf-8") as f:
        news_texts = f.read().split("\n---\n")  # 用---分隔多篇新闻

    # 2. 初始化模块
    extractor = KnowledgeExtractor()
    storer = KGStorer()

    # 3. 逐篇处理新闻
    for idx, text in enumerate(news_texts):
        if not text.strip():
            continue
        print(f"\n📄 处理第 {idx+1} 篇新闻...")
        print(f"新闻内容: {text[:100]}...")

        # 抽取事件
        events = extractor.extract_events(text)
        if not events:
            print("❌ 未抽取到事件")
            continue

        # 存入Neo4j
        storer.store_events(events)

    print("\n🎉 所有新闻处理完成！")
    print("请打开浏览器访问 http://localhost:7474 查看知识图谱")
    print("在Neo4j Browser中输入查询语句: MATCH (n) RETURN n 即可看到所有节点和关系")

if __name__ == "__main__":
    main()