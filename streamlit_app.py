import streamlit as st

# 웹 페이지 기본 설정
st.set_page_config(page_title="스트레스 자가진단", page_icon="🧠", layout="centered")

st.title("🧠 스트레스 자가진단 프로그램")
st.markdown("---")

# 1. 질문 리스트 선언 (기존 로직 그대로 유지)
questions = [
    '잠을 충분히 자지 못하는가?',
    '집중을 잘 못하는가?',
    '사소한 거에도 짜증을 내는가?',
    '공부 부담이 있는가?',
    '아무것도 하기 싫은가?'
]

# 2. 스트림릿 세션 상태(Session State) 초기화
# 웹 앱 특성상 값이 초기화되는 것을 방지하고 점수와 질문 단계를 기억합니다.
if 'current_step' not in st.session_state:
    st.session_state.current_step = 0  # 현재 몇 번째 질문인지 (0 ~ 4)
if 'score' not in st.session_state:
    st.session_state.score = 0         # 누적 점수

current_idx = st.session_state.current_step

# 3. 핵심 로직 진행 (모든 질문을 다 수행할 때까지)
if current_idx < len(questions):
    st.subheader(f"📋 질문 {current_idx + 1} / {len(questions)}")
    st.info(f"**\"{questions[current_idx]}\"**")
    
    # 입력값(Input): st.number_input 위젯을 사용하여 1~5 사이의 정수만 입력받음
    # 기존 코드의 try-except 예외 처리와 1~5 범위 제한 로직을 위젯 자체 기능으로 대체
    answer = st.number_input(
        label="1점(전혀 아니다)부터 5점(매우 그렇다) 사이의 숫자를 입력하세요.",
        min_value=1,
        max_value=5,
        value=3, # 기본값
        step=1,
        key=f"q_{current_idx}"
    )
    
    # 다음 질문으로 넘어가는 버튼
    if st.button("다음 질문으로 ➡️", use_container_width=True):
        st.session_state.score += answer          # 점수 누적
        st.session_state.current_step += 1        # 다음 단계로 이동
        st.rerun()                                # 화면 새로고침하여 다음 질문 표시

# 4. 출력값(Output): 모든 질문이 끝났을 때 결과 화면 출력
else:
    final_score = st.session_state.score
    
    # print() 대신 st.write()와 st.success() 등을 활용해 깔끔하게 출력
    st.success("🎉 모든 문항에 답변하셨습니다! 결과를 확인하세요.")
    
    # 큰 글씨로 총점 시각화
    st.metric(label="📊 당신의 스트레스 총점", value=f"{final_score} 점")
    
    # 기존 코드의 점수 판정 로직 그대로 유지
    if final_score <= 10:
        st.balloons() # 축하 효과
        st.success("🟢 결과: 스트레스 수치 낮음 (아주 좋은 상태입니다!)")
    elif final_score <= 18:
        st.warning("🟡 결과: 스트레스 수치 보통 (약간의 피로감이 있을 수 있습니다.)")
    else:
        st.error("🔴 결과: 스트레스 수치 높음 (휴식과 관리가 필요한 상태입니다.)")
        
    # 다시 검사하기 버튼
    if st.button("🔄 처음부터 다시 검사하기", type="secondary"):
        st.session_state.current_step = 0
        st.session_state.score = 0
        st.rerun()