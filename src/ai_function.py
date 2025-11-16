# src/ai_function.py

from src.llm import call_llm_model, model

def generate_ai_content(keyword: str) -> str:
    """
    根据关键词生成AI内容，调用大模型
    """
    messages = [
        {"role": "system", "content": "你是一个高效的AI助手，帮助用户根据关键词生成有用的内容。"},
        {"role": "user", "content": f"请根据以下关键词生成一段有用的内容：{keyword}"}
    ]
    try:
        result = call_llm_model(model, messages)
        return result
    except Exception as e:
        return f"[AI生成失败] {str(e)}"

def rewrite_ai_content(content: str, style: str = None, custom_requirement: str = None) -> str:
    """
    根据指定风格或自定义要求改写内容
    """
    # 风格映射
    style_prompts = {
        "formal": "请将以下内容改写得更加正式、书面化，使用专业的措辞和结构。",
        "humorous": "请将以下内容改写得更加幽默风趣，加入一些轻松有趣的表达。",
        "concise": "请将以下内容改写得更加简洁明了，去除冗余信息，保留核心要点。",
        "detailed": "请将以下内容改写得更加详细充实，添加更多解释和例子。"
    }
    
    # 构建提示词
    if custom_requirement:
        prompt = f"请根据以下要求改写内容：{custom_requirement}\n\n原内容：{content}"
    elif style and style in style_prompts:
        prompt = f"{style_prompts[style]}\n\n原内容：{content}"
    else:
        prompt = f"请改写以下内容，使其更加清晰易懂：{content}"
    
    messages = [
        {"role": "system", "content": "你是一个专业的文本改写助手，能够根据不同要求优化和改写文本内容，保持原意的同时提升表达质量。"},
        {"role": "user", "content": prompt}
    ]
    
    try:
        result = call_llm_model(model, messages)
        return result
    except Exception as e:
        return f"[AI改写失败] {str(e)}"
