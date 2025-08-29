import streamlit as st

# --- 頁面設定 ---
st.set_page_config(
    page_title="歸屬港灣組",
    layout="wide",
    initial_sidebar_state="auto"
)

# --- 標頭 ---
st.title("⚓ 歸屬港灣組 × Coffee Chat 深度討論全紀錄", anchor=False)
st.markdown("我們是 **歸屬港灣組**。這份成果彙整了我們針對六大議題的討論內容")
st.markdown("---")

# --- 議題一 ---
with st.expander("💡 議題一：當你希望穩定和安全，但工作中難免變動，你會怎麼面對這種矛盾？", expanded=True):
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        with st.container(border=True):
            st.subheader("L", anchor=False)
            st.markdown("上頭頻繁制度變化調整，要提出矛盾不合理之處，甚至以過去的衝突案例去說服（用他的魔法去打敗他的魔法）")

    with col2:
        with st.container(border=True):
            st.subheader("A", anchor=False)
            st.markdown("變動很多時，要讓老闆知道想法和現場的落差，給予優先順序的建議")

    with col3:
        with st.container(border=True):
            st.subheader("J", anchor=False)
            st.markdown("自動化這些變化，例如：每次都要檢查資料源，建立自動檢查資料源的方式")
            
    with col4:
        with st.container(border=True):
            st.subheader("J", anchor=False)
            st.markdown("工作上，有一個自己的使用手冊（工作上有什麼溝通方式，喜歡的點或是雷點、興趣是什麼）")


# --- 議題二 ---
with st.expander("💡 議題二：你覺得穩定和成長之間，有沒有衝突？你怎麼看待這兩者？"):
    
    col1, col2, _ = st.columns(3)
    with col1:
        with st.container(border=True):
            st.subheader("A & J", anchor=False)
            st.markdown("沒有衝突，穩定的成長也是一種成長，維持穩定才能成長")

    with col2:
        with st.container(border=True):
            st.subheader("龜", anchor=False)
            st.markdown("要維持成長，才能穩定")


# --- 議題三 ---
with st.expander("💡 議題三：當你感到疲憊時，怎麼在工作要求和照顧自己之間找到平衡？"):
    
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.subheader("L", anchor=False)
            st.markdown("工作中很疲憊的時候，會先ㄍㄧㄥ著，下班後切換完全不同的環境進行身心靈充電")

    with col2:
        with st.container(border=True):
            st.subheader("J", anchor=False)
            st.markdown("《 高效原力》可以稍微改變自己日常生活的習慣（例如：上班換個路線走）")
    
    with col3:
        with st.container(border=True):
            st.subheader("龜", anchor=False)
            st.markdown("公司有拼圖角，把未完成的拼圖放在角落，累的時候可以去拼一下")
            
    col4, col5, _ = st.columns(3)
    with col4:
        with st.container(border=True):
            st.subheader("J", anchor=False)
            st.markdown("吃飯睡覺運動")

    with col5:
        with st.container(border=True):
            st.subheader("J", anchor=False)
            st.markdown("每天花30分鐘做自己喜歡的事情")

# --- 議題四 ---
with st.expander("💡 議題四：你覺得在團隊中表達脆弱和尋求幫助，對你來說難不難？有什麼經驗分享？"):
    
    col1, col2, _ = st.columns(3)
    with col1:
        with st.container(border=True):
            st.subheader("龜", anchor=False)
            st.markdown("很吃環境，但主管營造「勇敢說自己不知道」的環境")

    with col2:
        with st.container(border=True):
            st.subheader("V", anchor=False)
            st.markdown("其他人也要耳朵張開來聽")


# --- 議題五 ---
with st.expander("💡 議題五：當你感到焦慮或迷惘時，你怎麼照顧自己的心？有沒有推薦的放鬆方法、書籍、podcast、影集讓你覺得被療癒？"):
    
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.subheader("J", anchor=False)
            st.markdown("允許自己是這樣的狀態、看書、看自己的價值是什麼")

    with col2:
        with st.container(border=True):
            st.subheader("A", anchor=False)
            st.markdown("推薦書籍《小紅書的種草》")
            
    with col3:
        with st.container(border=True):
            st.subheader("龜", anchor=False)
            st.markdown("Netflix: 放鬆安眠指南（可以跳著看）")

# --- 議題六 ---
with st.expander("💡 議題六：團隊裡遇到意見不合或衝突時，你是怎麼處理的？你覺得這種經驗怎麼幫助你？"):
    
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.subheader("L", anchor=False)
            st.markdown("醫生和護理師的order衝突，先完成眼下緊急情況，之後請上級組織開會個案討論&確立制定SOP")

    with col2:
        with st.container(border=True):
            st.subheader("龜", anchor=False)
            st.markdown("要負責的人有決定權，所以有衝突時交給最後做決定的人")
            
    with col3:
        with st.container(border=True):
            st.subheader("J", anchor=False)
            st.markdown("意見不同時，原本會用理去說服別人，但最近轉換成先認同對方，再來討論")

# --- 頁尾 ---
st.markdown("---")
st.caption("本頁由歸屬港灣組彙整製作 · 使用 Streamlit 呈現")