import streamlit as st
import random
import os

st.set_page_config(page_title="가위바위보 게임", page_icon="✊")

st.title("✊✋✌️ 가위바위보 게임")
st.write("컴퓨터와 대결하세요!")

# 이미지 경로 설정
IMG_PATH = "images"
choices = {
    "가위": "https://search.pstatic.net/sunny/?src=https%3A%2F%2Fe7.pngegg.com%2Fpngimages%2F637%2F403%2Fpng-clipart-hair-cutting-shears-scissors-computer-icons-tailor-scissors-image-file-formats-technic.png&type=sc960_832",
    "바위": "https://search.pstatic.net/sunny/?src=https%3A%2F%2Fe7.pngegg.com%2Fpngimages%2F16%2F385%2Fpng-clipart-pile-of-rocks-rock-boulder-stones-and-rocks-desktop-wallpaper-outcrop.png&type=sc960_832",
    "보": "https://search.pstatic.net/common/?src=http%3A%2F%2Fblogfiles.naver.net%2FMjAyNDA4MzBfNzkg%2FMDAxNzI0OTg5NTgxNDMz.BoOkrh5S3YT-FMkU1r75XJLk-WIghGnCXNjCtU_u6jAg.yIK2vdVm05uPyUMtxscMqLKVz0N1WHh1lnh25aKzPT8g.PNG%2F20240830_124544.png&type=sc960_832",
}

# 세션 상태 초기화
if "user_choice" not in st.session_state:
    st.session_state.user_choice = None
    st.session_state.comp_choice = None
    st.session_state.result = None

col1, col2, col3 = st.columns(3)

# 버튼 UI
for i, choice in enumerate(choices.keys()):
    with [col1, col2, col3][i]:
        if st.button(choice):
            st.session_state.user_choice = choice
            st.session_state.comp_choice = random.choice(list(choices.keys()))

            user = st.session_state.user_choice
            comp = st.session_state.comp_choice

            if user == comp:
                st.session_state.result = "비겼습니다 😐"
            elif (user == "가위" and comp == "보") or \
                 (user == "바위" and comp == "가위") or \
                 (user == "보" and comp == "바위"):
                st.session_state.result = "이겼습니다 🎉"
            else:
                st.session_state.result = "졌습니다 😢"

# 결과 출력
if st.session_state.user_choice:
    st.subheader("결과")
    c1, c2 = st.columns(2)

    with c1:
        st.image(choices[st.session_state.user_choice], caption="당신", width=200)
    with c2:
        st.image(choices[st.session_state.comp_choice], caption="컴퓨터", width=200)

    st.markdown(f"### {st.session_state.result}")
