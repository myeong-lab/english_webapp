import streamlit as st
import pandas as pd

# =========================
# 페이지 설정
# =========================
st.set_page_config(
    page_title="필수 원어민 영어 회화 문장",
    layout="wide"
)

# =========================
# CSV 읽기
# =========================
try:
    df = pd.read_csv(
        "WebApp.csv",
        encoding="utf-8",
        header=None
    )

except:
    df = pd.read_csv(
        "WebApp.csv",
        encoding="cp949",
        header=None
    )

# =========================
# CSS
# =========================
st.markdown("""
<style>

/* 전체 배경 */

html, body, [data-testid="stAppViewContainer"] {

    background-color: #eaf6fc;
}

/* 제목 여백 */

h1 {

    padding-top: 15px;

    margin-bottom: 20px;
}

/* 파란 박스 */

[data-testid="stVerticalBlock"] > div:has(.blue-area) {

    background-color: #3BB5F7;

    padding: 25px;

    border-radius: 8px;
}

/* 글자 */

.eng {

    font-size: 18pt;

    line-height: 2.0;

    color: black;
}

.kor {

    font-size: 18pt;

    line-height: 2.0;

    color: black;
}

</style>
""", unsafe_allow_html=True)

# =========================
# 제목
# =========================
st.title("필수 원어민 영어 회화 문장")

# =========================
# 파란 영역 시작
# =========================

scroll_area = st.container(height=700)

with scroll_area:
    
    st.markdown(
        '<div class="blue-area"></div>',
        unsafe_allow_html=True
    )

    # =========================
    # 문장 출력
    # =========================
    for _, row in df.iterrows():

        eng = str(row[0]).strip()

        kor = ""

        if len(row) > 1:
            kor = str(row[1]).strip()

        # 헤더 제거
        if eng.lower() == "english":
            continue

        col1, col2 = st.columns([5, 5])

        with col1:

            st.markdown(
                f'<div class="eng">{eng}</div>',
                unsafe_allow_html=True
            )

        with col2:

            st.markdown(
                f'<div class="kor">{kor}</div>',
                unsafe_allow_html=True
            )