import streamlit as st

st.set_page_config(page_title="项目背景", page_icon="📄", layout="wide")

# 初始化状态
if "bg_view" not in st.session_state:
    st.session_state.bg_view = "overview"

# 切换函数
def set_view(view_name):
    st.session_state.bg_view = view_name

# 内容函数
def show_research_content():
    st.subheader("🔬 研究背景")
    st.markdown("""
    空气污染是城市环境中值得关注的问题，各类大气污染物会对人体健康造成不同程度影响，不同浓度组合对应的健康风险并不相同。
    本项目希望借助机器学习分类模型，综合多项空气质量指标，自动判断对应的健康影响等级，为健康预警提供一个演示方案。
    """)

def show_design_content():
    st.subheader("🏗️ 项目设计")
    st.markdown("**开发载体**：Streamlit，快速搭建机器学习演示网页，无需大量前端代码。")
    st.markdown("**页面结构**：首页引导页、预测功能页、项目说明页，侧边栏导航切换。")
    st.markdown("**输入**：9 项空气质量与气象指标。")
    st.markdown("**输出**：健康影响等级（0~4，风险逐级升高）。")
    st.divider()
    st.markdown("**模型选择说明**")
    st.markdown("""
    数据集类别不平衡，实验对比了逻辑回归、KNN、决策树、SVM、随机森林多种分类算法；
    综合宏 F1、召回率等评估指标，随机森林在本数据集上效果最优。
    训练时使用 `class_weight="balanced"` 缓解类别不平衡问题，采用分层抽样划分数据集，防止数据泄露。
    """)
    st.markdown("**系统优势**")
    st.markdown("""
    - 多指标联合判断，不单一依靠 AQI
    - 网页操作简单，输入指标即可得到预测结果，可视化直观
    - 代码结构清晰，使用标准机器学习流程，可拓展性强（后续可接入大模型生成防护建议）
    """)

def show_outlook_content():
    st.subheader("🚧 不足与展望")
    st.markdown("**存在不足与实验局限**")
    st.markdown("""
    - 数据集为合成数据，数据分布和真实大气环境存在差距，模型不能直接落地使用
    - 高风险类别样本数量偏少，模型对高危样本识别能力还有提升空间
    - 当前版本只支持单条样本手动预测，暂未实现批量预测功能
    """)
    st.markdown("**后续展望**")
    st.markdown("""
    - 采集真实监测数据重新训练，缩小模型与实际环境的差距
    - 补充高风险类别样本，优化少数类识别效果
    - 拓展批量预测与可视化展示，并可结合大模型输出针对性防护建议
    """)


# 页面主体
st.title("📄 项目背景与系统说明")
st.divider()

# 目录页
if st.session_state.bg_view == "overview":
    st.write("请选择需要查看的板块：")
    col1, col2, col3 = st.columns(3, gap="large")
    with col1:
        with st.container(border=True):
            st.markdown("### 🔬 研究背景")
            st.caption("空气污染问题、研究目的与项目意义")
            if st.button("进入板块 →", key="btn_r"):
                set_view("research")
    with col2:
        with st.container(border=True):
            st.markdown("### 🏗️ 项目设计")
            st.caption("系统方案、模型选择与系统优势")
            if st.button("进入板块 →", key="btn_d"):
                set_view("design")
    with col3:
        with st.container(border=True):
            st.markdown("### 🚧 不足与展望")
            st.caption("当前局限分析与后续改进方向")
            if st.button("进入板块 →", key="btn_o"):
                set_view("outlook")

# 详情页
else:
    if st.button("← 返回背景目录", key="btn_back_main"):
        set_view("overview")

    if st.session_state.bg_view == "research":
        show_research_content()
    elif st.session_state.bg_view == "design":
        show_design_content()
    elif st.session_state.bg_view == "outlook":
        show_outlook_content()

