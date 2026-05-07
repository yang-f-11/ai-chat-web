import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="个人 AI 聊天网页", page_icon="🤖")

st.title("🤖 个人 AI 聊天网页")
st.caption("一个用 Streamlit + OpenAI API 搭建的简单聊天应用")

#client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
client = OpenAI(
    api_key=st.secrets["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com"
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "你是一个友好、清晰、有帮助的中文 AI 助手。"}
    ]

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

user_input = st.chat_input("请输入你的问题...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("AI 正在思考..."):
            response = client.chat.completions.create(
                model="deepseek-v4-flash",
                messages=st.session_state.messages
            )

            answer = response.choices[0].message.content
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})