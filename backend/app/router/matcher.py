import json
import random
from typing import List, Tuple
from openai import AsyncOpenAI

from app.config import settings
from app.schemas import AIAppResponse

# 本地关键词应答规则（无 API Key 时的智能回复）
KEYWORD_RESPONSES = [
    (["你好", "嗨", "hello", "hi", "在吗", "早上好", "下午好", "晚上好"], "你好！我是 AI 智能助手，有什么我可以帮你的吗？你可以问我任何问题，比如写作、翻译、编程、创意等。"),
    (["你是谁", "你叫什么"], "我是 AI 应用枢纽的智能助手，可以帮你回答问题、提供建议、处理文本等。请问有什么需要帮助的？"),
    (["谢谢", "感谢", "多谢"], "不客气！如果还有其他问题，随时问我哦 😊"),
    (["再见", "拜拜", "bye"], "再见！很高兴能帮到你，随时欢迎回来 😊"),
    (["翻译", "英译中", "中译英"], "我可以帮你翻译！请直接发送你要翻译的内容，并注明源语言和目标语言，比如：\n\n> 把 'Hello world' 翻译成中文"),
    (["代码", "编程", "python", "javascript", "写代码"], "请告诉我你想用哪种编程语言实现什么功能？比如：\n\n> 用 Python 写一个快速排序算法\n> 写一个 JavaScript 的图片轮播组件"),
    (["写作", "文章", "文案", "报告", "方案", "策划"], "我可以帮你写文章、文案、报告或方案。请描述一下你的需求，比如：\n\n> 帮我写一篇关于 AI 技术的科普文章\n> 写一个产品推广文案"),
    (["PPT", "演示", "幻灯片"], "关于 PPT 制作，请告诉我你的主题和要求，比如：\n\n> 我要做一个 AI 行业趋势的 PPT 大纲\n> 帮我设计一个产品介绍的演示结构"),
    (["创意", "灵感", "头脑风暴"], "好呀！请告诉我你想在哪个领域找灵感，比如：\n\n> 帮我 brainstorm 一些 App 推广的创意\n> 给我一些文案创作的点子"),
    (["总结", "摘要", "总结一下"], "请发送需要总结的文本内容，我会帮你提取核心要点。"),
    (["推荐", "有什么好用的"], "抱歉，我目前主要提供文本对话服务。你可以告诉我具体想做什么，我来帮你出主意！"),
]

def get_keyword_response(message: str) -> str:
    msg_lower = message.lower()
    best_match = None
    best_len = 0
    for keywords, response in KEYWORD_RESPONSES:
        for kw in keywords:
            if kw in msg_lower and len(kw) > best_len:
                best_match = response
                best_len = len(kw)
    return best_match


async def generate_llm_reply(message: str, history: list) -> str:
    if not settings.openai_api_key:
        return ""

    client = AsyncOpenAI(api_key=settings.openai_api_key, base_url=settings.openai_base_url)

    messages = [
        {"role": "system", "content": "你是一个智能 AI 助手，名叫「AI应用枢纽」。请用中文回答用户的问题。回答要简洁、准确、有帮助。如果用户让你写代码、翻译、写作等，直接给出结果。不需要提及你不能做什么，直接尽力帮助用户。"},
    ]

    for msg in history[-10:]:
        messages.append({"role": msg.get("role", "user"), "content": msg.get("content", "")})

    messages.append({"role": "user", "content": message})

    try:
        resp = await client.chat.completions.create(
            model=settings.openai_model,
            messages=messages,
            temperature=0.7,
            max_tokens=1500,
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"（AI 服务暂时不可用：{str(e)[:100]}）"


FALLBACK_REPLIES = [
    "这是个好问题！让我想想……根据我的理解，{topic} 是一个很有意思的领域。建议你可以从基础概念入手，逐步深入。",
    "关于 {topic}，这是一个涉及面很广的话题。简单来说，它主要关注如何更好地解决实际问题。你有具体的方向吗？",
    "你问到的 {topic} 非常好！这里给你一些思路：首先明确你的目标，然后选择合适的工具和方法。需要更具体的建议吗？",
    "我理解你想了解 {topic}。这里有几个关键点：1) 明确需求 2) 寻找合适方案 3) 实践验证。需要我详细展开哪一点？",
    "{topic} 这个话题很值得探讨！一般来说，可以从这几个方面考虑：理论基础、实际应用、最佳实践。你对哪个方面更感兴趣？",
]

def generate_fallback_reply(message: str) -> str:
    words = message.strip().split()
    topic = message[:30] + ("..." if len(message) > 30 else "")
    template = random.choice(FALLBACK_REPLIES)
    return template.format(topic=topic)


async def generate_reply(message: str, history: list, apps: List[AIAppResponse]) -> Tuple[str, list]:
    # 1. 尝试用 LLM 生成回答（有 API Key 时）
    if settings.openai_api_key and settings.openai_api_key != "your-api-key-here":
        reply = await generate_llm_reply(message, history)
        if reply:
            return reply, []
    elif "初始化数据" in message:
        return "请点击上方「AI应用库」选项卡，查看已收录的 AI 应用。", []

    # 2. 本地关键词匹配
    local_reply = get_keyword_response(message)
    if local_reply:
        return local_reply, []

    # 3. 通用智能回复
    return generate_fallback_reply(message), []
