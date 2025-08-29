import streamlit as st

st.set_page_config(
    page_title="PyLadies Coffee Chat 成果展",
    page_icon="👋",
    layout="wide"
)

st.title("👋 歡迎來到 PyLadies Coffee Chat 成果展", anchor=False)
st.sidebar.success("請從上方選擇一個組別來查看成果。")

st.subheader("大家好！", anchor=False)
st.markdown(
    """
    這裡是 PyLadies Taiwan Coffee Chat 各組的成果展示。我們透過定期的小組討論，
    在不同主題上進行了深入的交流與思辨。

    **👈 請從左方的側邊欄選擇您想查看的組別**，探索我們的討論火花！
    """
)

st.subheader("各組主題", anchor=False)
st.markdown(
    """
    - **領航者之路組**
    - **匠人之道組**
    - **自由藍圖組**
    - **歸屬港灣組**

    希望我們的成果能為您帶來一些啟發！
    """
)