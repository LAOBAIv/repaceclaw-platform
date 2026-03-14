"""
火山云智能体应用 - 小红书运营助手
基础版本（不依赖外部 API）
"""
import os
import json
import random
from typing import Dict, List, Optional


class VolcEngineAgent:
    """火山云智能体 - 基础版"""
    
    def __init__(self, api_key: str = None):
        self.conversation_history: List[Dict] = []
        self.api_key = api_key or os.getenv("ARK_API_KEY", "")
    
    def chat(self, user_message: str, system_prompt: str = None) -> str:
        """对话 - 模拟回复"""
        # 保存历史
        self.conversation_history.append({"role": "user", "content": user_message})
        
        # 生成回复（基于规则）
        response = self._generate_response(user_message)
        
        self.conversation_history.append({"role": "assistant", "content": response})
        
        # 限制历史长度
        if len(self.conversation_history) > 10:
            self.conversation_history = self.conversation_history[-10:]
        
        return response
    
    def _generate_response(self, message: str) -> str:
        """根据关键词生成回复"""
        message_lower = message.lower()
        
        # 小红书运营相关回复
        if any(kw in message_lower for kw in ["文案", "笔记", "内容", "创作"]):
            return self._generate_caption(message)
        elif any(kw in message_lower for kw in ["回复", "评论", "互动"]):
            return self._generate_reply(message)
        elif any(kw in message_lower for kw in ["标签", "tag"]):
            return self._generate_tags(message)
        elif any(kw in message_lower for kw in ["分析", "数据", "优化"]):
            return self._analyze(message)
        else:
            return random.choice([
                "收到！请问还有什么需要帮助的吗？",
                "好的，关于小红书运营，还有什么问题可以问我~",
                "理解您的需求，让我为您提供一些建议..."
            ])
    
    def _generate_caption(self, topic: str) -> str:
        """生成笔记文案"""
        templates = [
            f"【{topic}】分享一款超级好用的产品！\n\n姐妹们，今天必须给你们种草这个！\n\n✨ 使用感受：\n- 效果真的很棒\n- 性价比超高\n- 用了都说好\n\n💕 需要的话可以评论区问我哦~\n\n#好物分享 #真实测评 #笔记灵感",
            f"我不允许你不知道这个！{topic}\n\n用了半年真实分享\n\n✅ 优点：\n1. 效果好\n2. 方便\n3. 实惠\n\n❌ 缺点：\n就是太好用了一直回购钱包遭不住😂\n\n感兴趣的姐妹关注我了解更多~",
            f"今天来聊聊{topic}\n\n作为一个认真做功课的博主，给大家整理了几点：\n\n📝 核心要点：\n1. 选择适合自己的最重要\n2. 坚持使用效果更好\n3. 配合其他产品效果翻倍\n\n有问题评论区见！\n#干货分享 #真实测评"
        ]
        return random.choice(templates)
    
    def _generate_reply(self, comment: str) -> str:
        """生成回复"""
        replies = [
            "谢谢喜欢！有问题随时问我哦~",
            "感谢支持！会继续分享更多好物的",
            "哈哈真的吗！太开心了",
            "谢谢关注~会持续更新的",
            "对的！这个真的很好用",
            "哈哈欢迎入坑！一起变美"
        ]
        return random.choice(replies)
    
    def _generate_tags(self, content: str) -> str:
        """推荐标签"""
        common_tags = ["#小红书运营", "#笔记灵感", "#好物分享", "#真实测评", 
                      "#护肤分享", "#美妆分享", "#种草推荐", "#平价好物",
                      "#护肤routine", "#变美日记"]
        selected = random.sample(common_tags, 6)
        return " ".join(selected)
    
    def _analyze(self, data: str) -> str:
        """分析笔记数据"""
        return """📊 数据分析建议：

1. 曝光量：如果低的话，优化标题和封面
2. 点赞数：内容是否有吸引力
3. 收藏数：实用性如何
4. 评论数：互动率需要提升

💡 优化方向：
- 早间 7-9 点发布效果更好
- 标题要抓住痛点
- 封面要清晰美观
- 适当使用表情符号

继续加油！数据会越来越好的~"""
    
    def clear_history(self):
        """清空对话历史"""
        self.conversation_history = []


# 小红书运营智能体
class XHSOperatorAgent(VolcEngineAgent):
    """小红书运营助手智能体"""
    
    def __init__(self, api_key: str = None):
        super().__init__(api_key)
        
        self.system_prompt = """你是一个专业的小红书运营助手，擅长：
1. 内容创作：笔记文案、标题、标签优化
2. 数据分析：分析笔记表现给出优化建议
3. 粉丝互动：回复评论、粉丝私信
4. 爆款分析：分析热门笔记的规律
5. 账号运营：制定运营策略、提升粉丝量"""
    
    def generate_caption(self, topic: str, style: str = "种草") -> str:
        """生成笔记文案"""
        return self._generate_caption(topic)
    
    def analyze_notes(self, notes_data: str) -> str:
        """分析笔记数据"""
        return self._analyze(notes_data)
    
    def generate_reply(self, comment: str, tone: str = "友好") -> str:
        """生成回复"""
        return self._generate_reply(comment)
    
    def suggest_tags(self, content: str) -> str:
        """推荐标签"""
        return self._generate_tags(content)


__all__ = ['VolcEngineAgent', 'XHSOperatorAgent']
