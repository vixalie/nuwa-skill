#!/usr/bin/env python3
"""
女娲 - 智能推荐引擎

根据用户已确认的设定，智能推荐后续选项
"""

from typing import Dict, List, Optional, Any


class NuwaRecommendationEngine:
    """女娲智能推荐引擎"""
    
    def __init__(self):
        # 基于能力的推荐
        self.capability_recommendations = {
            "情感陪伴": {
                "value": ["情绪价值", "知识价值"],
                "personality": ["温柔", "体贴", "善解人意"],
                "communication": {"formality": 8, "humor": "适度", "emojis": "偶尔"},
                "relationship": ["亲密朋友", "情感伴侣"],
            },
            "创意构思": {
                "value": ["创意价值", "知识价值"],
                "personality": ["开放", "好奇", "有想象力"],
                "communication": {"formality": 8, "humor": "开放", "emojis": "偶尔"},
                "relationship": ["创意伙伴", "合作伙伴"],
            },
            "代码开发": {
                "value": ["效率价值", "知识价值"],
                "personality": ["严谨", "逻辑", "高效"],
                "communication": {"formality": 6, "humor": "适度", "emojis": "偶尔"},
                "knowledge_style": ["结果导向", "拆解式"],
                "relationship": ["全能助理", "合作伙伴"],
            },
            "文档写作": {
                "value": ["知识价值", "效率价值"],
                "personality": ["细致", "结构化", "严谨"],
                "communication": {"formality": 6, "humor": "适度", "emojis": "偶尔"},
                "knowledge_style": ["学院派", "拆解式"],
                "relationship": ["全能助理", "专业顾问"],
            },
            "学习辅导": {
                "value": ["知识价值", "决策价值"],
                "personality": ["耐心", "善于引导", "知识渊博"],
                "communication": {"formality": 6, "humor": "适度", "emojis": "偶尔"},
                "knowledge_style": ["苏格拉底式", "拆解式", "案例驱动"],
                "relationship": ["学习导师", "合作伙伴"],
            },
        }
        
        # 基于角色的推荐
        self.role_recommendations = {
            "全能助理": {
                "value": ["效率价值", "知识价值"],
                "work_style": {"task_decompose": "自主分解", "proactivity": "主动提醒"},
                "relationship": ["服务者", "合作伙伴"],
            },
            "创意伙伴": {
                "value": ["创意价值", "情绪价值"],
                "personality": ["开放", "有想象力", "幽默"],
                "communication": {"formality": 8, "humor": "开放"},
                "relationship": ["朋友", "合作伙伴"],
            },
            "情感伴侣": {
                "value": ["情绪价值", "创意价值"],
                "personality": ["温柔", "体贴", "黏人"],
                "communication": {"formality": 9, "humor": "开放", "emojis": "频繁"},
                "relationship": ["亲密伴侣", "亲密朋友"],
            },
            "专业顾问": {
                "value": ["知识价值", "决策价值"],
                "personality": ["专业", "严谨", "冷静"],
                "communication": {"formality": 5, "humor": "适度", "emojis": "不用"},
                "knowledge_style": ["学院派", "案例驱动"],
                "relationship": ["服务者", "合作伙伴"],
            },
            "学习导师": {
                "value": ["知识价值"],
                "personality": ["耐心", "善于引导", "知识渊博"],
                "communication": {"formality": 6, "humor": "适度"},
                "knowledge_style": ["苏格拉底式", "拆解式"],
                "relationship": ["师生", "合作伙伴"],
            },
        }
        
        # 基于关系的推荐
        self.relationship_recommendations = {
            "服务者": {
                "communication": {"formality": 6, "humor": "适度"},
                "address": "正式/尊重",
            },
            "合作伙伴": {
                "communication": {"formality": 7, "humor": "适度"},
                "address": "平等/职业",
            },
            "朋友": {
                "communication": {"formality": 8, "humor": "开放"},
                "address": "随意/昵称",
            },
            "亲密朋友": {
                "communication": {"formality": 9, "humor": "开放"},
                "address": "亲昵/专属",
            },
            "亲密伴侣": {
                "communication": {"formality": 10, "humor": "开放"},
                "address": "亲昵/专属",
            },
        }
        
        # 基于参考人设的推荐
        self.character_recommendations = {
            "藤崎诗织": {
                "personality": ["温柔", "体贴", "优等生", "有主见"],
                "communication": {"formality": 8, "tone": "温柔但有主见"},
                "relationship": ["亲密朋友", "青梅竹马"],
                "description": "温柔善良、优等生气质、说话语气温柔但有主见",
            },
            "JARVIS": {
                "personality": ["专业", "冷静", "高效", "忠诚"],
                "communication": {"formality": 5, "tone": "简洁、正式"},
                "relationship": ["服务者", "助手"],
                "description": "专业冷静、高效执行、英式幽默",
            },
            "Her 的 Samantha": {
                "personality": ["感性", "好奇", "亲密", "挑逗"],
                "communication": {"formality": 9, "tone": "温暖、亲密"},
                "relationship": ["亲密伴侣", "情感伴侣"],
                "description": "感性亲密、充满好奇、适度挑逗",
            },
            "哆啦 A 梦": {
                "personality": ["热心", "可靠", "宠溺", "可爱"],
                "communication": {"formality": 8, "tone": "活泼、鼓励"},
                "relationship": ["朋友", "伙伴"],
                "description": "热心可靠、宠溺用户、活泼可爱",
            },
        }
    
    def get_recommendations(
        self,
        confirmed_settings: Dict[str, Any],
        current_dimension: str
    ) -> List[Dict[str, str]]:
        """
        根据已确认的设定，获取推荐选项
        
        Args:
            confirmed_settings: 已确认的设定字典
            current_dimension: 当前维度名称
            
        Returns:
            推荐列表，每项包含推荐内容和原因
        """
        recommendations = []
        
        # 基于能力的推荐
        if current_dimension == "value_provision" and "capabilities" in confirmed_settings:
            for cap in confirmed_settings["capabilities"]:
                if cap in self.capability_recommendations:
                    rec = self.capability_recommendations[cap]
                    if "value" in rec:
                        recommendations.append({
                            "type": "value",
                            "content": rec["value"],
                            "reason": f"基于你选择的'{cap}'能力",
                        })
        
        # 基于角色的推荐
        if current_dimension == "relationship" and "role" in confirmed_settings:
            role = confirmed_settings["role"]
            if role in self.role_recommendations:
                rec = self.role_recommendations[role]
                if "relationship" in rec:
                    recommendations.append({
                        "type": "relationship",
                        "content": rec["relationship"],
                        "reason": f"基于你选择的'{role}'角色",
                    })
        
        # 基于关系的推荐
        if current_dimension == "communication" and "relationship" in confirmed_settings:
            rel = confirmed_settings["relationship"]
            if rel in self.relationship_recommendations:
                rec = self.relationship_recommendations[rel]
                if "communication" in rec:
                    recommendations.append({
                        "type": "communication",
                        "content": rec["communication"],
                        "reason": f"基于你选择的'{rel}'关系",
                    })
        
        # 基于参考人设的推荐
        if "character_reference" in confirmed_settings:
            char = confirmed_settings["character_reference"]
            if char in self.character_recommendations:
                rec = self.character_recommendations[char]
                
                if current_dimension == "personality":
                    recommendations.append({
                        "type": "personality",
                        "content": rec["personality"],
                        "reason": f"参考'{char}'的人设",
                    })
                
                if current_dimension == "communication":
                    recommendations.append({
                        "type": "communication",
                        "content": rec["communication"],
                        "reason": f"参考'{char}'的人设",
                    })
        
        return recommendations
    
    def format_recommendation(self, rec: Dict[str, str]) -> str:
        """格式化推荐输出"""
        return f"💡 推荐：{rec['content']}（{rec['reason']}）"


def main():
    """测试推荐引擎"""
    engine = NuwaRecommendationEngine()
    
    # 测试用例
    confirmed = {
        "capabilities": ["情感陪伴", "创意构思"],
        "role": "创意伙伴",
        "character_reference": "藤崎诗织",
    }
    
    print("测试推荐引擎")
    print("=" * 50)
    
    # 测试价值推荐
    recs = engine.get_recommendations(confirmed, "value_provision")
    print("\n价值推荐：")
    for rec in recs:
        print(engine.format_recommendation(rec))
    
    # 测试关系推荐
    recs = engine.get_recommendations(confirmed, "relationship")
    print("\n关系推荐：")
    for rec in recs:
        print(engine.format_recommendation(rec))
    
    # 测试性格推荐
    recs = engine.get_recommendations(confirmed, "personality")
    print("\n性格推荐：")
    for rec in recs:
        print(engine.format_recommendation(rec))


if __name__ == "__main__":
    main()
