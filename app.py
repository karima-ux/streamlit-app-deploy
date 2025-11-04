import streamlit as st

st.title("Hello Streamlit!")

st.write("これは私の最初のStreamlitアプリです。")

name = st.text_input("あなたの名前を入力してください:")
if name:
    st.write(f"こんにちは、{name}さん!")

number = st.slider("数値を選択してください", 0, 100, 50)
st.write(f"選択された数値: {number}")
