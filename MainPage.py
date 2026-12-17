import streamlit as st

st.set_page_config(page_title="主页", page_icon="🌬️", layout="wide")

st.markdown(
    """
    <style>
    .center { text-align: center; }
    .main-title { font-size: 2.4rem; font-weight: 700; margin-top: 3rem; }
    .sub-title { font-size: 1.1rem; color: #666; margin-top: 0.5rem; }
    .desc { color: #888; margin-top: 1.5rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("<h1 class='center main-title'>🌬️ 基于多空气质量指标的健康影响等级预测系统</h1>", unsafe_allow_html=True)
st.markdown("<p class='center sub-title'>机器学习课程演示系统</p>", unsafe_allow_html=True)
st.markdown(
    "<p class='center desc'>综合 AQI、PM2.5、PM10、NO₂、SO₂、O₃ 等多项指标，对空气质量对应的健康影响等级进行分类预测。</p>",
    unsafe_allow_html=True,
)

st.write("")
st.write("")

col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        st.markdown("### 📄 项目背景")
        st.caption("了解研究背景、项目设计方案以及不足与展望")
        st.write("")
        if st.button("进入背景介绍", use_container_width=True, key="go_bg"):
            st.switch_page("pages/background.py")

with col2:
    with st.container(border=True):
        st.markdown("### 🔍 在线预测")
        st.caption("手动输入指标或上传 CSV，预测健康影响等级")
        st.write("")
        if st.button("进入预测页面", use_container_width=True, key="go_predict"):
            st.switch_page("pages/predict.py")

st.write("")
st.markdown("<p class='center desc'>也可以通过左侧导航栏切换功能页面。</p>", unsafe_allow_html=True)