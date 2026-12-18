
import streamlit as st

# ==========================================
# 1. 페이지 설정
# ==========================================

st.set_page_config(
    page_title="MY MBTI WORLD",
    page_icon="✨",
    layout="wide"
)


# ==========================================
# 2. MBTI별 추천 데이터
# ==========================================

MBTI_DATA = {
    "ISTJ": {
        "jobs": ["회계사", "공무원", "품질관리 전문가"],
        "pokemon": "꼬부기",
        "reason": "차분하고 꾸준하게 자신의 역할을 수행하는 성실한 이미지가 닮았어요."
    },
    "ISFJ": {
        "jobs": ["간호사", "교사", "사회복지사"],
        "pokemon": "해피너스",
        "reason": "다른 사람을 세심하게 돌보고 도움을 주는 따뜻한 이미지가 닮았어요."
    },
    "INFJ": {
        "jobs": ["심리상담사", "작가", "사회문제 연구원"],
        "pokemon": "뮤",
        "reason": "호기심이 많고 깊이 있는 생각을 하는 신비로운 이미지가 닮았어요."
    },
    "INTJ": {
        "jobs": ["연구원", "데이터 분석가", "전략 기획자"],
        "pokemon": "뮤츠",
        "reason": "지적인 면모와 독립적이고 분석적인 이미지가 닮았어요."
    },
    "ISTP": {
        "jobs": ["엔지니어", "외과의사", "기계 설계 전문가"],
        "pokemon": "메타몽",
        "reason": "상황에 맞게 유연하게 대처하고 새로운 방식에 적응하는 이미지가 닮았어요."
    },
    "ISFP": {
        "jobs": ["디자이너", "수의사", "사진작가"],
        "pokemon": "이브이",
        "reason": "부드럽고 자유로운 분위기와 다양한 가능성을 가진 이미지가 닮았어요."
    },
    "INFP": {
        "jobs": ["작가", "일러스트레이터", "상담 전문가"],
        "pokemon": "푸린",
        "reason": "감수성이 풍부하고 자신만의 감정과 표현을 소중히 여기는 이미지가 닮았어요."
    },
    "INTP": {
        "jobs": ["과학자", "프로그래머", "철학 연구원"],
        "pokemon": "폴리곤",
        "reason": "논리적이고 독특한 방식으로 세상을 탐구하는 이미지가 닮았어요."
    },
    "ESTP": {
        "jobs": ["스포츠 지도자", "기업가", "응급구조사"],
        "pokemon": "루카리오",
        "reason": "적극적이고 행동력이 있으며 상황에 빠르게 대응하는 이미지가 닮았어요."
    },
    "ESFP": {
        "jobs": ["배우", "이벤트 기획자", "방송인"],
        "pokemon": "피카츄",
        "reason": "밝고 활발하며 주변에 긍정적인 에너지를 전달하는 이미지가 닮았어요."
    },
    "ENFP": {
        "jobs": ["마케팅 전문가", "콘텐츠 기획자", "창업가"],
        "pokemon": "파치리스",
        "reason": "호기심이 많고 활기차며 새로운 것을 즐기는 이미지가 닮았어요."
    },
    "ENTP": {
        "jobs": ["발명가", "광고 기획자", "벤처 기업가"],
        "pokemon": "팬텀",
        "reason": "재치 있고 독창적이며 남다른 발상으로 주변을 놀라게 하는 이미지가 닮았어요."
    },
    "ESTJ": {
        "jobs": ["경영 관리자", "프로젝트 매니저", "경찰관"],
        "pokemon": "괴력몬",
        "reason": "책임감이 강하고 목표를 향해 체계적으로 나아가는 이미지가 닮았어요."
    },
    "ESFJ": {
        "jobs": ["교사", "인사 담당자", "간호사"],
        "pokemon": "푸크린",
        "reason": "친근하고 사교적이며 주변 사람들과 조화를 이루는 이미지가 닮았어요."
    },
    "ENFJ": {
        "jobs": ["교사", "상담심리사", "인재개발 전문가"],
        "pokemon": "가디안",
        "reason": "다른 사람을 이해하고 배려하며 함께 성장하려는 이미지가 닮았어요."
    },
    "ENTJ": {
        "jobs": ["기업 경영자", "변호사", "경영 컨설턴트"],
        "pokemon": "리자몽",
        "reason": "자신감과 추진력을 바탕으로 목표를 향해 나아가는 이미지가 닮았어요."
    }
}


# ==========================================
# 3. 포켓몬 이미지 데이터
# ==========================================

POKEMON_IMAGES = {
    "꼬부기": 7,
    "해피너스": 242,
    "뮤": 151,
    "뮤츠": 150,
    "메타몽": 132,
    "이브이": 133,
    "푸린": 39,
    "폴리곤": 137,
    "루카리오": 448,
    "피카츄": 25,
    "파치리스": 417,
    "팬텀": 94,
    "괴력몬": 68,
    "푸크린": 40,
    "가디안": 282,
    "리자몽": 6
}


# ==========================================
# 4. 디자인 설정
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F7F8FC;
}

h1, h2, h3 {
    color: #6479C9;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: white;
    border-radius: 18px;
}

div.stButton > button {
    background-color: #7188D8;
    color: white;
    border: none;
    border-radius: 12px;
    height: 48px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #566FC2;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. 메인 화면
# ==========================================

st.title("✨ MY MBTI WORLD")

st.markdown(
    "<center>나의 성격으로 발견하는 직업과 포켓몬의 세계</center>",
    unsafe_allow_html=True
)

st.divider()

st.subheader("🔍 나의 MBTI를 선택해 보세요!")

st.write(
    "16가지 성격 유형 중 나에게 해당하는 MBTI를 선택하면 "
    "어울리는 직업 3가지와 나를 닮은 포켓몬을 알려줄게요!"
)

selected_mbti = st.selectbox(
    "MBTI 유형 선택",
    ["선택하세요"] + list(MBTI_DATA.keys())
)


# ==========================================
# 6. 결과 확인 버튼
# ==========================================

if st.button("✨ 나의 결과 확인하기", use_container_width=True):

    if selected_mbti == "선택하세요":

        st.warning("먼저 자신의 MBTI를 선택해 주세요!")

    else:

        result = MBTI_DATA[selected_mbti]
        pokemon_name = result["pokemon"]
        pokemon_id = POKEMON_IMAGES[pokemon_name]

        pokemon_image_url = (
            "https://raw.githubusercontent.com/"
            "PokeAPI/sprites/master/sprites/pokemon/"
            "other/official-artwork/"
            f"{pokemon_id}.png"
        )

        st.balloons()
        st.divider()

        # ==================================
        # 7. MBTI 결과
        # ==================================

        st.header(f"🎉 당신의 MBTI는 {selected_mbti}입니다!")

        st.write(
            "선택한 성격 유형을 바탕으로 추천 결과를 확인해 보세요."
        )

        # ==================================
        # 8. 직업 추천 TOP 3
        # ==================================

        st.subheader("💼 당신에게 어울리는 추천 직업 TOP 3")

        job_columns = st.columns(3)

        for i, job in enumerate(result["jobs"]):

            with job_columns[i]:

                with st.container(border=True):

                    st.caption(f"JOB {i + 1}")

                    st.markdown(f"### {job}")

                    st.caption("새로운 가능성을 탐색해 보세요!")

        # ==================================
        # 9. 포켓몬 추천
        # ==================================

        st.subheader("⚡ 당신과 닮은 포켓몬은?")

        image_col, text_col = st.columns([1, 1.5])

        with image_col:

            try:
                st.image(
                    pokemon_image_url,
                    caption=pokemon_name,
                    use_container_width=True
                )

            except Exception:
                st.warning(
                    "포켓몬 이미지를 불러오지 못했어요. "
                    "인터넷 연결을 확인해 주세요."
                )

        with text_col:

            with st.container(border=True):

                st.markdown(f"## 🌟 {pokemon_name}")

                st.write(result["reason"])

                st.divider()

                st.caption(
                    "나와 닮은 성격적 특징을 가진 포켓몬이에요!"
                )

        # ==================================
        # 10. 마무리
        # ==================================

        st.write("")

        st.success(
            "나의 성격을 이해하고 다양한 진로 가능성을 탐색해 보세요!"
        )

        st.caption(
            "※ MBTI별 추천 결과는 재미와 진로 탐색을 위한 참고 자료이며, "
            "실제 직업 적성을 확정하는 검사는 아닙니다."
        )


# ==========================================
# 11. 하단 문구
# ==========================================

st.divider()

st.caption(
    "MY MBTI WORLD · Discover Your Possibilities ✨"
)
