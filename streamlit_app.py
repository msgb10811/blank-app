import streamlit as st

# 제목 및 설명 생성
st.title("최대값 찾기 앱")
st.caption("세 개의 정수 중에서 가장 큰 수를 찾아줍니다.")

# --- 원본 주석 유지 ---
#*세 개의 정수 중에서 가장 큰 수를 찾으려면 최소 두 번의 비교가 필요합니다.*

#*예를 들어, 세 정수가 a, b, c라고 가정해 봅시다:
#먼저 a와 b를 비교하여 둘 중 더 큰 값을 찾습니다. (1회 비교)
#그 다음, (1)에서 찾은 큰 값과 c를 비교하여 최종적으로 가장 큰 값을 찾습니다. (1회 비교)*

#*따라서 총 두 번의 비교를 통해 가장 큰 수를 알아낼 수 있습니다.*

# 스트림릿 입력창으로 변경 (원본 input() 대체)
num1 = st.number_input("첫 번째 정수를 입력하세요 (num1)", value=0, step=1)
num2 = st.number_input("두 번째 정수를 입력하세요 (num2)", value=0, step=1)
num3 = st.number_input("세 번째 정수를 입력하세요 (num3)", value=0, step=1)

# 계산 실행 버튼
if st.button("가장 큰 수 찾기"):
    st.subheader("결과:")
    
    # --- 원본 조건문 구조 100% 동일 유지 ---
    if num1 > num2:
        if num1 > num3:
            st.write(f"가장 큰 수는 **{num1}**입니다.")  # print(num1) 대체
        else:
            st.write(f"가장 큰 수는 **{num3}**입니다.")  # print(num3) 대체
    else:
        if num2 > num3:
            st.write(f"가장 큰 수는 **{num2}**입니다.")  # print(num2) 대체
        else:
            st.write(f"가장 큰 수는 **{num3}**입니다.")  # print(num3) 대체