// 永久保留 [KEEP]
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
全行业知识图谱测试脚本
用于测试知识图谱的基本功能，包括节点和边的创建、查询等
"""

import json
from neo4j import GraphDatabase

class KnowledgeGraphTest:
    def __init__(self, uri, user, password):
        """初始化Neo4j连接"""
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
    
    def close(self):
        """关闭Neo4j连接"""
        self.driver.close()
    
    def create_node(self, node_data):
        """创建节点"""
        with self.driver.session() as session:
            # 根据节点类型确定标签
            labels = {
                "industry_class": "IndustryClass",
                "industry_major": "IndustryMajor",
                "industry_medium": "IndustryMedium",
                "industry_minor": "IndustryMinor",
                "technology": "Technology",
                "enterprise": "Enterprise",
                "product": "Product",
                "policy": "Policy",
                "standard": "Standard"
            }
            node_label = labels.get(node_data["type"], "Node")
            
            # 构建属性字典
            properties = {
                "id": node_data["id"],
                "type": node_data["type"],
                "code": node_data.get("code", ""),
                "name": node_data.get("name", ""),
                "description": node_data.get("description", "")
            }
            
            # 添加特定类型的属性
            if node_data["type"] == "industry_class":
                properties["core_characteristics"] = node_data.get("core_characteristics", "")
            elif node_data["type"] in ["industry_major", "industry_medium", "industry_minor"]:
                properties["parent_class"] = node_data.get("parent_class", "")
                if node_data["type"] == "industry_medium":
                    properties["key_technologies"] = node_data.get("key_technologies", [])
                elif node_data["type"] == "industry_minor":
                    properties["typical_enterprises"] = node_data.get("typical_enterprises", [])
            elif node_data["type"] == "technology":
                properties["application_scope"] = node_data.get("application_scope", "")
            elif node_data["type"] in ["enterprise", "product"]:
                properties["industry_scope"] = node_data.get("industry_scope", "")
            elif node_data["type"] in ["policy", "standard"]:
                properties["applicable_industries"] = node_data.get("applicable_industries", [])
            
            # 添加附加属性
            if "attributes" in node_data:
                properties["attributes"] = node_data["attributes"]
            
            # 构建Cypher语句
            cypher = f"CREATE (n:{node_label} $properties) RETURN n"
            result = session.run(cypher, properties=properties)
            return result.single() is not None
    
    def create_relationship(self, rel_data):
        """创建关系"""
        with self.driver.session() as session:
            # 构建关系类型
            rel_types = {
                "contains": "CONTAINS",
                "upstream": "UPSTREAM",
                "downstream": "DOWNSTREAM",
                "applies_technology": "APPLIES_TECHNOLOGY",
                "related_technology": "RELATED_TECHNOLOGY",
                "affected_by_policy": "AFFECTED_BY_POLICY",
                "complies_with_standard": "COMPLIES_WITH_STANDARD",
                "associated_with_enterprise": "ASSOCIATED_WITH_ENTERPRISE",
                "typical_product": "TYPICAL_PRODUCT"
            }
            rel_type = rel_types.get(rel_data["type"], "RELATIONSHIP")
            
            # 构建属性字典
            properties = {
                "id": rel_data["id"],
                "type": rel_data["type"]
            }
            
            # 添加附加属性
            if "attributes" in rel_data:
                properties["attributes"] = rel_data["attributes"]
            
            # 构建Cypher语句
            cypher = f"MATCH (s), (t) WHERE s.id = $source_id AND t.id = $target_id CREATE (s)-[r:{rel_type} $properties]->(t) RETURN r"
            result = session.run(cypher, source_id=rel_data["source_id"], target_id=rel_data["target_id"], properties=properties)
            return result.single() is not None
    
    def query_industry_hierarchy(self, industry_code):
        """查询行业层级"""
        with self.driver.session() as session:
            cypher = """
            MATCH (c:IndustryClass)-[:CONTAINS]->(m:IndustryMajor)-[:CONTAINS]->(me:IndustryMedium)-[:CONTAINS]->(mi:IndustryMinor)
            WHERE c.code = $code
            RETURN c, m, me, mi
            """
            result = session.run(cypher, code=industry_code)
            return [record.data() for record in result]
    
    def query_industry_technologies(self, industry_code):
        """查询行业相关技术"""
        with self.driver.session() as session:
            cypher = """
            MATCH (t:Technology)-[:APPLIES_TECHNOLOGY]->(i)
            WHERE i.code = $industry_code
            RETURN t
            """
            result = session.run(cypher, industry_code=industry_code)
            return [record["t"] for record in result]
    
    def query_industry_enterprises(self, industry_code):
        """查询行业相关企业"""
        with self.driver.session() as session:
            cypher = """
            MATCH (e:Enterprise)-[:ASSOCIATED_WITH_ENTERPRISE]->(i)
            WHERE i.code = $industry_code
            RETURN e
            """
            result = session.run(cypher, industry_code=industry_code)
            return [record["e"] for record in result]
    
    def query_industry_products(self, industry_code):
        """查询行业典型产品"""
        with self.driver.session() as session:
            cypher = """
            MATCH (i)-[:TYPICAL_PRODUCT]->(p:Product)
            WHERE i.code = $industry_code
            RETURN p
            """
            result = session.run(cypher, industry_code=industry_code)
            return [record["p"] for record in result]
    
    def query_industry_policies(self, industry_code):
        """查询行业相关政策"""
        with self.driver.session() as session:
            cypher = """
            MATCH (p:Policy)-[:AFFECTED_BY_POLICY]->(i)
            WHERE i.code = $industry_code
            RETURN p
            """
            result = session.run(cypher, industry_code=industry_code)
            return [record["p"] for record in result]
    
    def query_industry_standards(self, industry_code):
        """查询行业相关标准"""
        with self.driver.session() as session:
            cypher = """
            MATCH (s:Standard)-[:COMPLIES_WITH_STANDARD]->(i)
            WHERE i.code = $industry_code
            RETURN s
            """
            result = session.run(cypher, industry_code=industry_code)
            return [record["s"] for record in result]

def main():
    """主函数"""
    # 连接Neo4j数据库
    print("连接Neo4j数据库...")
    try:
        kg_test = KnowledgeGraphTest("bolt://localhost:7687", "neo4j", "password")
        print("连接成功！")
    except Exception as e:
        print(f"连接失败: {e}")
        return
    
    # 加载示例数据
    print("加载示例数据...")
    try:
        # 加载节点数据
        with open("../01_数据源层/节点示例数据.json", "r", encoding="utf-8") as f:
            nodes_data = json.load(f)["nodes"]
        
        # 加载边数据
        with open("../01_数据源层/边示例数据.json", "r", encoding="utf-8") as f:
            rels_data = json.load(f)["relationships"]
        
        print(f"加载节点数据: {len(nodes_data)} 个节点")
        print(f"加载边数据: {len(rels_data)} 条边")
    except Exception as e:
        print(f"加载数据失败: {e}")
        kg_test.close()
        return
    
    # 创建节点
    print("创建节点...")
    node_count = 0
    for node in nodes_data:
        if kg_test.create_node(node):
            node_count += 1
    print(f"成功创建 {node_count} 个节点")
    
    # 创建边
    print("创建边...")
    rel_count = 0
    for rel in rels_data:
        if kg_test.create_relationship(rel):
            rel_count += 1
    print(f"成功创建 {rel_count} 条边")
    
    # 测试查询功能
    print("测试查询功能...")
    
    # 查询行业层级
    print("\n1. 查询行业层级 (行业门类A):")
    hierarchy = kg_test.query_industry_hierarchy("A")
    for item in hierarchy:
        print(f"  门类: {item['c']['name']} → 大类: {item['m']['name']} → 中类: {item['me']['name']} → 小类: {item['mi']['name']}")
    
    # 查询行业相关技术
    print("\n2. 查询行业相关技术 (稻谷种植 0111):")
    technologies = kg_test.query_industry_technologies("0111")
    for tech in technologies:
        print(f"  技术: {tech['name']} - {tech['description']}")
    
    # 查询行业相关企业
    print("\n3. 查询行业相关企业 (稻谷种植 0111):")
    enterprises = kg_test.query_industry_enterprises("0111")
    for enterprise in enterprises:
        print(f"  企业: {enterprise['name']} - {enterprise['description']}")
    
    # 查询行业典型产品
    print("\n4. 查询行业典型产品 (稻谷种植 0111):")
    products = kg_test.query_industry_products("0111")
    for product in products:
        print(f"  产品: {product['name']} - {product['description']}")
    
    # 查询行业相关政策
    print("\n5. 查询行业相关政策 (稻谷种植 0111):")
    policies = kg_test.query_industry_policies("0111")
    for policy in policies:
        print(f"  政策: {policy['name']} - {policy['description']}")
    
    # 查询行业相关标准
    print("\n6. 查询行业相关标准 (稻谷种植 0111):")
    standards = kg_test.query_industry_standards("0111")
    for standard in standards:
        print(f"  标准: {standard['name']} - {standard['description']}")
    
    # 关闭连接
    kg_test.close()
    print("\n测试完成！")

if __name__ == "__main__":
    main()