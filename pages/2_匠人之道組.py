import streamlit as st

# --- 頁面設定 ---
st.set_page_config(
    page_title="匠人之道組",
    layout="wide",
    initial_sidebar_state="auto"
)

# --- 標頭 ---
st.title("🛠️ 匠人之道組 × Coffee Chat 深度討論全紀錄", anchor=False)
st.markdown("我們是 **匠人之道組**。這份成果彙整了我們針對四大議題的討論內容")
st.markdown("---")

# --- 議題一 ---
with st.expander("💡 議題一：分享最近你學到的一個新技能或觀念是什麼？你是怎麼學的？", expanded=True):
    
    col1, _, _ = st.columns(3)
    with col1:
        with st.container(border=True):
            st.subheader("AI工具使用", anchor=False)
            st.markdown("從情境學習，動手做，融會貫通的問題")


# --- 議題二 ---
with st.expander("💡 議題二：有沒有什麼「非主流但很受用」的學習方法或習慣？"):
    
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.markdown("Case by case 的決定要深入探討還是快速做中學")

    with col2:
        with st.container(border=True):
            st.markdown("確定好框架就趕快開始做")

    with col3:
        with st.container(border=True):
            st.markdown("確認學習背後想達成的目的")
    
    col4, col5, col6 = st.columns(3)
    with col4:
        with st.container(border=True):
            st.markdown("Coffee talk, 跟該領域的人聊聊, 參加相關的線上線下小聚")

    with col5:
        with st.container(border=True):
            st.markdown("從實務情境出發")
            
    with col6:
        with st.container(border=True):
            st.markdown("放棄的勇氣")

# --- 議題三 ---
with st.expander("💡 議題三：當持續學習讓你感到疲憊時，你會怎麼調整或找回動力？"):
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        with st.container(border=True):
            st.markdown("找下一個學習目標")

    with col2:
        with st.container(border=True):
            st.markdown("回頭想想當時開始學習的目的-> 以終為始")

    with col3:
        with st.container(border=True):
            st.markdown("找到關鍵的學習路徑")
    
    with col4:
        with st.container(border=True):
            st.markdown("適度切換學習的內容")


# --- 議題四 ---
with st.expander("💡 議題四：有沒有推薦的書籍、podcast、影集能夠幫助提升工作技能？"):
    
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.subheader("Podcast-科技浪、矽谷輕鬆談", anchor=False)
            st.markdown("AI相關趨勢")
    with col2:
        with st.container(border=True):
            st.subheader("Podcast-大人學", anchor=False)
            st.markdown("職場學（soft skill）")
    with col3:
        with st.container(border=True):
            st.subheader("書-窮查理的普通常識", anchor=False)
            st.markdown("個人成長（「當你手裡只有錘子，在你看起來，所有東西都像是釘子」）")

    col4, col5, col6 = st.columns(3)
    with col4:
        with st.container(border=True):
            st.subheader("實境秀-誰是接班人 one championship S1", anchor=False)
            st.markdown("職場之道")
    with col5:
        with st.container(border=True):
            st.subheader("持續買進-資料分析思維", anchor=False)
    with col6:
        with st.container(border=True):
            st.subheader("書-常識統計學", anchor=False)
            st.markdown("統計重要觀念")

# --- 頁尾 ---
st.markdown("---")
st.caption("本頁由匠人之道組彙整製作 · 使用 Streamlit 呈現")