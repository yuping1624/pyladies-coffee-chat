import streamlit as st

# --- 頁面設定 ---
st.set_page_config(
    page_title="自由藍圖組",
    layout="wide",
    initial_sidebar_state="auto"
)

# --- 標頭 ---
st.title("🗺️ 自由藍圖組 × Coffee Chat 深度討論全紀錄", anchor=False)
st.markdown("我們是 **自由藍圖組**。這份成果彙整了我們針對四大議題的討論內容", unsafe_allow_html=False)
st.markdown("---", unsafe_allow_html=False)

# --- 議題一 ---
with st.expander("💡 議題一：你理想中的工作/生活樣貌是什麼樣子？現在達成了嗎？", expanded=True):
    
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.markdown("希望可以做有意義（跟價值觀符合）或待遇好的工作、工作彈性。例如在做人的工作但是工作的規定卻是以錢為主", unsafe_allow_html=False)

    with col2:
        with st.container(border=True):
            st.markdown("希望工作是有成果的，希望是有使用者回饋的、不想要被束縛。希望工作上的內容跟時間是彈性的", unsafe_allow_html=False)

    with col3:
        with st.container(border=True):
            st.markdown("希望可以數位遊牧", unsafe_allow_html=False)


# --- 議題二 ---
with st.expander("💡 議題二：你做過最有創意或最能做自己的專案是什麼？"):
    
    # 使用 st.columns 來讓卡片寬度保持一致性
    col1, _, _ = st.columns(3)
    with col1:
        with st.container(border=True):
            st.subheader("知識嘉年華", anchor=False)
            st.markdown("對內分享礦石的行情價、如何判斷礦石的真偽", unsafe_allow_html=False)


# --- 議題三 ---
with st.expander("💡 議題三：冒險帶來成長，也伴隨風險，你是如何評估取捨的？"):
    
    col1, _, _ = st.columns(3)
    with col1:
        with st.container(border=True):
            st.markdown("有發現隨著年紀增長，越來越不能接受風險。評估最高的情況，若可以接受的話就可以接受", unsafe_allow_html=False)
    

# --- 議題四 ---
with st.expander("💡 議題四：有沒有推薦的書籍、podcast、影集能夠幫助實現自由藍圖？"):
    
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.subheader("老莫的 ig, 鬼滅", anchor=False)
    with col2:
        with st.container(border=True):
            st.subheader("從噁心到同理", anchor=False)
    with col3:
        with st.container(border=True):
            st.subheader("非暴力溝通", anchor=False)

    col4, col5, col6 = st.columns(3)
    with col4:
        with st.container(border=True):
            st.subheader("精神科醫生跟心理師的研討會", anchor=False)
    with col5:
        with st.container(border=True):
            st.subheader("那瓦爾法典", anchor=False)
            st.markdown("吸引力法則", unsafe_allow_html=False)
    with col6:
        with st.container(border=True):
            st.subheader("怎麼透過數位遊牧拿到永居權", anchor=False)

# --- 頁尾 ---
st.markdown("---", unsafe_allow_html=False)
st.caption("本頁由自由藍圖組彙整製作 · 使用 Streamlit 呈現")