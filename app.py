import streamlit as st
from translator import translate_to_chinese

st.set_page_config(page_title="通义千问中文翻译器",layout="centered")
st.title("通义千问中文翻译器")
st.write("输入英文、日文、法文或其他语言的文本，"
         "应用会使用通义千问将其翻译成简体中文。")

with st.form("translation_form"):
    source_text = st.text_area(
        "请输入需要翻译的文本：", 
        height=200,
        placeholder="例如：Artificial intelligence is changing the world."                       
    )
    submitted = st.form_submit_button("翻译",type="primary")
if submitted:
    if not source_text.strip():
        st.warning("请输入需要翻译的文本。")    
    else:
        try:
            with st.spinner("正在翻译，请稍候..."):
                translated_text = translate_to_chinese(source_text)
            st.success("中文译文")
            st.text_area(
                "翻译结果",
                value=translated_text, 
                height=200,disabled=True,
                label_visibility="collapsed"
                )
        except Exception as exc:
            st.error(f"翻译失败: {type(exc).__name__}: {exc}")