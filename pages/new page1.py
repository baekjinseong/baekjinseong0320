import streamlit as st
import pandas as pd
import numpy as np

st.title("이차함수의 접선 찾기")
st.write("y = x²에서 접선의 기울기가 0이 되는 점을 찾아봅시다.")

st.subheader("📐 수학 설명")
st.write("""
- **함수**: y = x²
- **도함수**: dy/dx = 2x
- **접선 기울기가 0이 되는 조건**: 2x = 0 → **x = 0**
- **최솟값**: (0, 0)에서 접선의 기울기가 0입니다.
""")

# 데이터 생성
x_values = np.linspace(-3, 3, 100)
y_values = x_values ** 2

# DataFrame 생성
df = pd.DataFrame({
    'x': x_values,
    'y = x²': y_values
})

# 그래프 그리기 (Streamlit 내장 라인 차트)
st.subheader("📊 그래프")
st.line_chart(df.set_index('x')['y = x²'], use_container_width=True)

# 중요한 점 표시
st.subheader("🎯 접선의 기울기가 0인 점들")
tangent_data = pd.DataFrame({
    'x 값': [0],
    'y 값': [0],
    '기울기 (dy/dx)': [0],
    '설명': ['최솟값']
})
st.dataframe(tangent_data, use_container_width=True)

# 추가 정보
st.subheader("💡 함수 값 샘플")
sample_data = pd.DataFrame({
    'x': [-2, -1, 0, 1, 2],
    'y = x²': [4, 1, 0, 1, 4],
    '기울기 (2x)': [-4, -2, 0, 2, 4]
})
st.dataframe(sample_data, use_container_width=True)

st.subheader("✅ 결론")
st.success("이차함수 y = x²에서 접선의 기울기가 0이 되는 점은 **x = 0** (즉, (0, 0))입니다.")
