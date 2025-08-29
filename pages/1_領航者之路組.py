import streamlit as st

# --- 頁面設定 ---
st.set_page_config(
    page_title="領航者之路組",
    layout="wide",
    initial_sidebar_state="auto"
)

# --- 標頭 ---
st.title("🧭 領航者之路組 × Coffee Chat 深度討論全紀錄", anchor=False)
st.markdown("我們是 **領航者之路組**！在職涯的航道上，我們探索個人價值與影響力的交會點。這份成果彙整了我們針對四大核心議題的思辨與洞察，希望能為同樣在路上的你，提供一些領航的參考座標")
st.markdown("---")

# --- 議題一 ---
with st.expander("💡 議題一：最近一次讓你覺得「這就是我想做的事！」的時刻是什麼？", expanded=True):
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        with st.container(border=True):
            st.subheader("👩‍🏫 Tina", anchor=False)
            st.markdown("在探索職涯、八字與催眠的過程中，當這三者能夠結合，為他人帶來啟發與療癒的那個瞬間，讓我深刻感受到這就是我想投入的志業")

    with col2:
        with st.container(border=True):
            st.subheader("👩‍💻 Ellie", anchor=False)
            st.markdown("當我成功導入新工具，看到它顯著優化了部門同事的工作流程，為大家帶來實質的便利性時，那種成就感讓我確信這是我熱愛的工作")

    with col3:
        with st.container(border=True):
            st.subheader("👩‍💼 Lulu", anchor=False)
            st.markdown("在處理跨國企業的租稅規劃與投資抵減專案時，能運用專業知識為公司創造價值，並在複雜的國際法規中找到最佳解方，這讓我充滿熱情")

    with col4:
        with st.container(border=True):
            st.subheader("🤖 Yuping", anchor=False)
            st.markdown("從零到一開發出一個 Line Bot 聊天機器人，用來幫助大家養成運動習慣。當我親手部署它，並看到它真的開始運作時，那種創造的樂趣無可比擬")


# --- 議題二 ---
with st.expander("⚖️ 議題二：你如何看待「影響力」和「個人價值」之間的平衡？有沒有為了追求影響力，而讓自己妥協的時候？"):
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        with st.container(border=True):
            st.subheader("👩‍🏫 Tina", anchor=False)
            st.markdown("我認為這兩者並非取捨關係。當你持續專注於提升個人價值，讓自己變得更專業、更有智慧時，影響力自然會隨之而來，是一種由內而外的散發")

    with col2:
        with st.container(border=True):
            st.subheader("👩‍💻 Ellie", anchor=False)
            st.markdown("對我來說，只要一件事符合我的價值觀，我就會全力投入。在這個過程中，不斷修正錯誤、累積成果，影響力是自然而然產生的副產品，而非刻意追求的目標")

    with col3:
        with st.container(border=True):
            st.subheader("👩‍💼 Lulu", anchor=False)
            st.markdown("絕對不能為了追求表面的影響力而影響。任何行動都必須根植於自己的核心價值觀，否則這種影響力不僅短暫，還可能讓自己迷失方向")

    with col4:
        with st.container(border=True):
            st.subheader("🤖 Yuping", anchor=False)
            st.markdown("我會採取動態平衡的策略。在人生的不同階段，我會設定不同的主要目標。有時會將重心放在志工服務（追求影響力），有時則會專注於個人成長（提升個人價值）")


# --- 議題三 ---
with st.expander("🚧 議題三：在職涯規劃中，你會如何面對「理想」與「現實限制」的矛盾？"):
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        with st.container(border=True):
            st.subheader("👩‍🏫 Tina", anchor=False)
            st.markdown("就像在學習八字的過程中，我總是在「理應要會」的理想與「目前還不會」的現實之間掙扎。我學會接受這個過程，將其視為成長的必經之路，持續精進")

    with col2:
        with st.container(border=True):
            st.subheader("👩‍💻 Ellie", anchor=False)
            st.markdown("理想與現實的矛盾是常態。如果當下不具備實現理想的條件，我會評估所有需要考量的因素，然後主動去創造或尋找這些條件，而不是被動等待")
    
    with col3:
        with st.container(border=True):
            st.subheader("👩‍💼 Lulu", anchor=False)
            st.markdown("我的理想是大學畢業後能出國深造，但現實的限制是經濟狀況不允許。因此，我目前的務實做法是先專注於工作、累積存款，將現實的限制轉化為實現理想的階梯")
            
    with col4:
        with st.container(border=True):
            st.subheader("🤖 Yuping", anchor=False)
            st.markdown("在決定跨領域發展時，最大的現實限制就是要放棄原本穩定的工作。我選擇勇敢面對，投入必要的心力與時間去補足學歷、累積新技能，為理想重新出發")


# --- 議題四 ---
with st.expander("📚 議題四：有沒有推薦的書籍、podcast、影集能夠幫助提升影響力與被看見的成就？"):
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        with st.container(border=True):
            st.subheader("👩‍🏫 Tina", anchor=False)
            st.markdown("""
            - **書**：《釋放全腦潛能的吸引力練習》
            - **理由**：這本書幫助我理解思維如何影響現實，從內在調整頻率，進而吸引正向的機會與影響力
            """)

    with col2:
        with st.container(border=True):
            st.subheader("👩‍💻 Ellie", anchor=False)
            st.markdown("""
            - **課程**：史丹佛大學「Design Thinking」
            - **理由**：設計思考教會我如何以人為本去解決問題，這種思維模式不僅能創造價值，更能讓你的解決方案產生深遠的影響力
            """)

    with col3:
        with st.container(border=True):
            st.subheader("👩‍💼 Lulu", anchor=False)
            st.markdown("""
            - **書**：《影響力：讓人乖乖聽話的說服術》
            - **理由**：這本書是說服心理學的經典，它系統性地拆解了影響力的底層邏輯，非常實用
            """)

    with col4:
        with st.container(border=True):
            st.subheader("🤖 Yuping", anchor=False)
            st.markdown("""
            - **書**：《無路之路：你的人生怎麼可能有前例？》
            - **理由**：這本傳奇的商業故事告訴我們，真正的影響力來自於走一條沒人走過的道路，創造屬於自己的典範
            """)


# --- 頁尾 ---
st.markdown("---")
st.caption("本頁由領航者之路組彙整製作 · 使用 Streamlit 呈現")