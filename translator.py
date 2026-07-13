from __future__ import annotations

import os
import sys

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

DEFAULT_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"

SYSTEM_TEMPLATE = """你是一名专业翻译，请把用户输入翻译成简体中文。规则：
1. 只输出中文译文，不要输出任何其他内容。
2、不要解释翻译过程。
3、不要添加“翻译结果”等字样。
4、保留原文中的数字、代码、URL和变量名。
5、如果输入已经是简体中文，则原样返回。
""".strip()

def build_translation_chain():
    """
    创建通义千问中文翻译链。
    """
    api_key=os.getenv("DASHSCOPE_API_KEY")
    if not api_key:
        raise RuntimeError("没有读取到DASHSCOPE_API_KEY。"
                           "请先在Windows中配置阿里云百炼API Key。")
    base_url = os.getenv("DASHSCOPE_BASE_URL", DEFAULT_BASE_URL)
    prompt_template = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_TEMPLATE),
            ("human", "{text}"),
        ]       
    )
    model = ChatOpenAI(
        model="qwen-plus",
        api_key=api_key,
        base_url=base_url,
        temperature=0,
        timeout=60,
        max_retries=2,
    )
    parser = StrOutputParser()
    translation_chain = prompt_template | model | parser
    return translation_chain
 
def translate_to_chinese(text: str) -> str:
    """
    将输入文本翻译成简体中文。

    参数：
        text: 需要翻译的文本。

    返回：
        简体中文字符串。
    """
    if not isinstance(text, str):
        raise TypeError("输入必须是字符串类型。")
    
    cleaned_text = text.strip()

    if not cleaned_text:
        raise ValueError("输入文本不能为空。")
    
    chain = build_translation_chain()

    result = chain.invoke(
        {
            "text": cleaned_text
        }
    )
    if not isinstance(result, str):
        raise TypeError(
            f"模型返回了意外类型：{type(result).__name__}"
        )
    return result.strip()
def main()->None:
    """
    命令行测试入口
    """
    print("通义千问中文翻译器")
    print("输入exit可退出程序。")
    while True:
        source_text = input("\n请输入需要翻译的文本：").strip()
        if source_text.lower() == "exit":   
            print("退出程序。")
            break
        if not source_text:
            print("输入不能为空，请重新输入。")
            continue
        try:
            translated_text = translate_to_chinese(source_text)
            print("\n中文译文：")
            print(translated_text)
        except Exception as exc:
            print(f"\n翻译失败:{type(exc).__name__}: {exc}")
if __name__ == "__main__":
    main()