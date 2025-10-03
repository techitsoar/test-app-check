# streamlit 라이브러리를 st라는 별칭으로 가져옵니다.
import streamlit as st

# --- 데이터 정의 ---
# 각 MBTI 유형별 학습 스타일 설명을 담은 딕셔너리입니다.
learning_styles = {
    "ISTJ": "체계적이고 사실에 기반한 학습을 선호합니다. 명확한 지침과 실제적인 예시가 있을 때 가장 잘 배웁니다.",
    "ISFJ": "구체적인 정보를 다루고 다른 사람들을 돕는 것을 좋아합니다. 조용하고 지지적인 환경에서 학습 효율이 높습니다.",
    "INFJ": "개념과 아이디어의 깊은 의미를 탐구하는 것을 즐깁니다. 통찰력을 자극하는 자료와 개인적인 성찰 시간이 필요합니다.",
    "INTJ": "복잡한 이론과 시스템을 이해하려는 경향이 있습니다. 논리적이고 독립적인 학습 환경에서 최고의 성과를 냅니다.",
    "ISTP": "직접 경험하고 문제를 해결하며 배우는 것을 선호합니다. 실용적이고 유연한 학습 방식이 적합합니다.",
    "ISFP": "미적 감각이 뛰어나고 현재의 경험을 중시합니다. 자유롭고 창의적인 활동을 통해 즐겁게 학습합니다.",
    "INFP": "자신의 가치와 신념에 부합하는 내용을 배울 때 동기부여됩니다. 상상력을 자극하고 의미를 찾는 학습을 좋아합니다.",
    "INTP": "논리적 분석과 추상적인 아이디어를 탐구하는 것을 즐깁니다. 지적 호기심을 채울 수 있는 도전적인 과제를 선호합니다.",
    "ESTP": "활동적이고 사교적인 환경에서 직접 부딪히며 배우는 스타일입니다. 실시간 문제 해결과 경쟁을 즐깁니다.",
    "ESFP": "사람들과 어울리며 재미있게 배우는 것을 좋아합니다. 역동적이고 즐거운 그룹 활동에서 학습 효과가 큽니다.",
    "ENFP": "다양한 가능성을 탐색하고 열정적으로 아이디어를 공유합니다. 창의적이고 영감을 주는 환경에서 능력을 발휘합니다.",
    "ENTP": "지적인 토론과 논쟁을 통해 아이디어를 발전시키는 것을 즐깁니다. 복잡한 문제를 다각도로 분석하는 것을 선호합니다.",
    "ESTJ": "논리적이고 효율적으로 목표를 달성하는 것을 중요하게 생각합니다. 구조화된 학습 계획과 명확한 평가 기준을 선호합니다.",
    "ESFJ": "다른 사람들과 협력하고 조화로운 관계 속에서 배우는 것을 좋아합니다. 긍정적인 피드백과 격려가 큰 힘이 됩니다.",
    "ENFJ": "사람들의 성장을 돕고 영감을 주며 함께 배우는 것을 즐깁니다. 그룹 프로젝트나 멘토링 활동에 적극적입니다.",
    "ENTJ": "전략적으로 사고하고 목표 지향적인 학습을 선호합니다. 리더 역할을 맡아 도전을 이끌어 나갈 때 가장 잘 배웁니다.",
}

# 진단에 사용될 질문 리스트입니다. 각 딕셔너리는 질문 내용과 답변에 따른 유형(차원)을 담고 있습니다.
questions = [
    {
        "question": "1. 나는 여러 사람들과 어울리는 것보다 혼자 시간을 보내는 것을 더 선호한다.",
        "options": ["그렇다", "아니다"],
        "dimension": ("I", "E")  # 그렇다 -> I, 아니다 -> E
    },
    {
        "question": "2. 나는 상상하기보다 직접 경험하는 것을 더 중요하게 생각한다.",
        "options": ["그렇다", "아니다"],
        "dimension": ("S", "N")  # 그렇다 -> S, 아니다 -> N
    },
    {
        "question": "3. 결정을 내릴 때, 나는 개인적인 감정보다 객관적인 사실을 더 중요하게 생각한다.",
        "options": ["그렇다", "아니다"],
        "dimension": ("T", "F")  # 그렇다 -> T, 아니다 -> F
    },
    {
        "question": "4. 나는 즉흥적인 여행보다 미리 계획된 여행을 더 좋아한다.",
        "options": ["그렇다", "아니다"],
        "dimension": ("J", "P")  # 그렇다 -> J, 아니다 -> P
    },
    {
        "question": "5. 새로운 사람을 만나는 것은 나에게 활력을 준다.",
        "options": ["그렇다", "아니다"],
        "dimension": ("E", "I")  # 그렇다 -> E, 아니다 -> I
    },
    {
        "question": "6. 나는 나무보다 숲을 보는 경향이 있다 (전체적인 그림을 먼저 본다).",
        "options": ["그렇다", "아니다"],
        "dimension": ("N", "S")  # 그렇다 -> N, 아니다 -> S
    }
]

# --- 앱 UI 및 로직 ---

# 앱의 제목 설정
st.title("🚀 MBTI 기반 학습 유형 진단")
st.write("---")
st.write("간단한 질문에 답하고 자신의 학습 스타일을 알아보세요!")


# 세션 상태(Session State) 초기화
# 'submitted' 키가 세션 상태에 없으면 False로 초기화합니다.
# 이 값은 사용자가 제출 버튼을 눌렀는지 여부를 추적합니다.
if 'submitted' not in st.session_state:
    st.session_state.submitted = False

# 사용자의 답변을 저장할 딕셔너리
user_answers = {}

# st.form을 사용하여 질문들을 그룹화하고, 한 번에 제출받습니다.
# form을 사용하면 각 라디오 버튼을 누를 때마다 화면이 새로고침되지 않아 편리합니다.
with st.form(key='mbti_form'):
    # 질문 리스트를 순회하며 각 질문에 대한 라디오 버튼을 생성합니다.
    for i, q in enumerate(questions):
        # st.radio를 사용해 질문과 선택지를 화면에 표시합니다.
        # key는 각 위젯을 고유하게 식별하기 위해 필요합니다.
        user_answers[f'Q{i+1}'] = st.radio(q['question'], q['options'], key=f'q{i}')

    # form 내부에 제출 버튼을 만듭니다.
    submitted = st.form_submit_button('결과 확인하기')

# 제출 버튼이 눌렸을 때의 로직
if submitted:
    # 세션 상태의 'submitted'를 True로 변경하여 결과가 표시되도록 합니다.
    st.session_state.submitted = True

# 세션 상태의 'submitted'가 True일 때 (즉, 사용자가 제출 버튼을 눌렀을 때) 결과를 표시합니다.
if st.session_state.submitted:
    # 점수를 계산하기 위한 딕셔너리 초기화
    scores = {'E': 0, 'I': 0, 'S': 0, 'N': 0, 'T': 0, 'F': 0, 'J': 0, 'P': 0}

    # 각 질문과 사용자의 답변을 확인하며 점수를 계산합니다.
    for i, q in enumerate(questions):
        answer = user_answers[f'Q{i+1}']
        dimension = q['dimension']
        
        # '그렇다'를 선택한 경우
        if answer == q['options'][0]:
            scores[dimension[0]] += 1
        # '아니다'를 선택한 경우
        else:
            scores[dimension[1]] += 1

    # 최종 MBTI 유형 계산
    mbti_type = ""
    mbti_type += "E" if scores['E'] > scores['I'] else "I"
    mbti_type += "S" if scores['S'] > scores['N'] else "N"
    mbti_type += "T" if scores['T'] > scores['F'] else "F"
    mbti_type += "J" if scores['J'] > scores['P'] else "P"

    # 결과 화면 표시
    st.write("---")
    st.header("📈 진단 결과")
    st.info(f"당신의 MBTI 학습 유형은 **{mbti_type}** 입니다.")
    
    # 풍선 효과로 결과 발표를 축하합니다.
    st.balloons()
    
    # 계산된 MBTI 유형에 맞는 학습 스타일 설명을 표시합니다.
    st.success(f"**{mbti_type} 유형의 학습 스타일:**\n\n{learning_styles[mbti_type]}")

    # 다시 시작 버튼
    if st.button("다시 진단하기"):
        # 세션 상태를 초기화하고 페이지를 새로고침하여 처음부터 다시 시작할 수 있게 합니다.
        st.session_state.submitted = False
        st.rerun()