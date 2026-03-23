import streamlit as st
import pandas as pd
import numpy as np

st.title("이차함수의 기울기 계산기")
st.write("y = x² 함수에서 특정 x값에서의 기울기(접선의 기울기)를 구하세요.")

st.subheader("📐 함수 정보")
st.write("""
- **함수**: y = x²
- **도함수**: dy/dx = 2x
- **설명**: x값을 입력하면 그 점에서의 접선의 기울기를 계산합니다.
""")

# 사이드바에서 x값 입력
st.subheader("🔢 x값 입력")
x_input = st.number_input("x 값을 입력하세요:", value=0.0, step=0.5)

# 기울기 계산
slope = 2 * x_input
y_value = x_input ** 2

# 결과 표시
st.subheader("📊 결과")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="x 값", value=f"{x_input}")

with col2:
    st.metric(label="y 값 (x²)", value=f"{y_value:.2f}")

with col3:
    st.metric(label="기울기 (2x)", value=f"{slope:.2f}")

# 점의 좌표
st.subheader("📍 점의 좌표")
point_data = pd.DataFrame({
    '구분': ['점의 좌표'],
    'x': [x_input],
    'y': [y_value],
    '기울기': [slope]
})
st.dataframe(point_data, use_container_width=True)

# 근처 x값들의 기울기
st.subheader("📈 주변 x값들의 기울기")
x_range = np.linspace(x_input - 2, x_input + 2, 9)
slope_range = 2 * x_range
y_range = x_range ** 2

nearby_data = pd.DataFrame({
    'x': x_range,
    'y = x²': y_range,
    '기울기 (2x)': slope_range
})
st.dataframe(nearby_data, use_container_width=True)

# 설명
st.subheader("💡 해석")
if slope == 0:
    st.info(f"x = {x_input}에서 기울기가 0입니다. 이 점은 함수의 최솟값입니다.")
elif slope > 0:
    st.success(f"x = {x_input}에서 기울기가 {slope:.2f}입니다. 함수가 증가하고 있습니다.")
else:
    st.warning(f"x = {x_input}에서 기울기가 {slope:.2f}입니다. 함수가 감소하고 있습니다.")