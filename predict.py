import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="预测页面", page_icon="🔍", layout="wide")
st.title("🔍 空气质量健康等级预测")
st.divider()

@st.cache_resource
def load_and_train_model():
    df = pd.read_csv("air_quality_health_impact_data.csv")
    X = df[["AQI", "PM10", "PM2_5", "NO2", "SO2", "O3", "Temperature", "Humidity", "WindSpeed"]]
    y = df["HealthImpactClass"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    rf = RandomForestClassifier(random_state=42, class_weight="balanced")
    rf.fit(X_train_scaled, y_train)
    return rf, scaler, X.columns, X

rf, scaler, feature_cols, X_raw = load_and_train_model()

class_desc = {
    0: "✅ 无明显健康风险",
    1: "🟡 较低健康风险",
    2: "🟠 中等健康风险，敏感人群减少外出",
    3: "🔴 较高健康风险，尽量减少户外活动",
    4: "⛔ 很高健康风险，避免外出"
}

input_keys = ["aqi", "pm10", "pm25", "no2", "so2", "o3", "temp", "hum", "wind"]
for k in input_keys:
    if f"input_{k}" not in st.session_state:
        st.session_state[f"input_{k}"] = None

if "pred_result" not in st.session_state:
    st.session_state.pred_result = None
if "input_row_data" not in st.session_state:
    st.session_state.input_row_data = None
if "advice_text" not in st.session_state:
    st.session_state.advice_text = None
if "history_records" not in st.session_state:
    st.session_state.history_records = pd.DataFrame(
        columns=["AQI", "PM10", "PM2_5", "NO2", "SO2", "O3",
                 "Temperature", "Humidity", "WindSpeed",
                 "预测等级", "等级说明"]
    )


def clear_all():
    """清空当前输入和本次结果，不删除历史记录"""
    for k in input_keys:
        st.session_state[f"input_{k}"] = None
    st.session_state.pred_result = None
    st.session_state.input_row_data = None
    st.session_state.advice_text = None


def clear_history():
    """单独清空历史记录表"""
    st.session_state.history_records = pd.DataFrame(
        columns=["AQI", "PM10", "PM2_5", "NO2", "SO2", "O3",
                 "Temperature", "Humidity", "WindSpeed",
                 "预测等级", "等级说明"]
    )


max_vals = X_raw.max()

# ==========CSV批量预测==========
st.subheader("📂 上传 CSV 文件批量预测")
uploaded_file = st.file_uploader("上传包含 9 个特征列的 csv 文件", type="csv")
if uploaded_file is not None:
    try:
        df_upload = pd.read_csv(uploaded_file)
        if not set(feature_cols).issubset(df_upload.columns):
            st.error("文件缺少需要的指标列！需要：AQI,PM10,PM2_5,NO2,SO2,O3,Temperature,Humidity,WindSpeed")
        else:
            X_upload = df_upload[feature_cols]
            X_scaled = scaler.transform(X_upload)
            preds = rf.predict(X_scaled)
            df_upload["HealthImpactClass_Pred"] = preds
            df_upload["等级说明"] = [class_desc[p] for p in preds]
            st.dataframe(df_upload)
            st.download_button("📥 下载带预测结果的CSV",
                               data=df_upload.to_csv(index=False).encode("utf-8-sig"),
                               file_name="predict_result.csv", mime="text/csv")
    except Exception as e:
        st.error(f"文件读取失败：{e}")

st.divider()

# ==========单条手动输入预测==========
title_col, clear_col = st.columns([4, 1])
with title_col:
    st.subheader("📝 单条指标手动输入预测")
with clear_col:
    st.button("🗑️ 清空本次", on_click=clear_all)

with st.form("predict_form"):
    col1, col2, col3 = st.columns(3)
    with col1:
        aqi = st.number_input("AQI", min_value=0.0, value=None, placeholder="请输入AQI", key="input_aqi")
        pm10 = st.number_input("PM10", min_value=0.0, value=None, placeholder="请输入PM10", key="input_pm10")
        pm25 = st.number_input("PM2.5", min_value=0.0, value=None, placeholder="请输入PM2.5", key="input_pm25")
    with col2:
        no2 = st.number_input("NO2", min_value=0.0, value=None, placeholder="请输入NO2", key="input_no2")
        so2 = st.number_input("SO2", min_value=0.0, value=None, placeholder="请输入SO2", key="input_so2")
        o3 = st.number_input("O3", min_value=0.0, value=None, placeholder="请输入O3", key="input_o3")
    with col3:
        temp = st.number_input("Temperature 温度", value=None, placeholder="请输入温度", key="input_temp")
        hum = st.number_input("Humidity 湿度", min_value=0.0, max_value=100.0, value=None, placeholder="0~100", key="input_hum")
        wind = st.number_input("WindSpeed 风速", min_value=0.0, value=None, placeholder="请输入风速", key="input_wind")

    submit_btn = st.form_submit_button("✨ 开始预测")

if submit_btn:
    input_list = [aqi, pm10, pm25, no2, so2, o3, temp, hum, wind]
    if any(v is None for v in input_list):
        st.error("❌ 请填写全部指标，不能为空！")
    else:
        input_data = pd.DataFrame([input_list], columns=feature_cols)
        input_scaled = scaler.transform(input_data)
        pred = rf.predict(input_scaled)[0]
        pred = int(pred)
        st.session_state.pred_result = pred
        st.session_state.input_row_data = input_data.iloc[0]
        st.session_state.advice_text = None

        # 保存到历史记录
        new_row = pd.DataFrame([{
            "AQI": aqi,
            "PM10": pm10,
            "PM2_5": pm25,
            "NO2": no2,
            "SO2": so2,
            "O3": o3,
            "Temperature": temp,
            "Humidity": hum,
            "WindSpeed": wind,
            "预测等级": pred,
            "等级说明": class_desc[pred]
        }])
        st.session_state.history_records = pd.concat(
            [st.session_state.history_records, new_row], ignore_index=True
        )

# 预测结果｜雷达图
if st.session_state.pred_result is not None:
    col_res, col_radar = st.columns([1, 1.2])
    with col_res:
        st.subheader("📊 预测结果")
        st.success(f"预测健康影响等级：{st.session_state.pred_result}")
        st.info(class_desc[st.session_state.pred_result])
    with col_radar:
        st.subheader("📈 各项指标雷达图")
        normed = st.session_state.input_row_data / max_vals
        radar_df = pd.DataFrame({
            "指标": normed.index,
            "归一化数值": normed.values
        })
        fig = px.line_polar(radar_df, r="归一化数值", theta="指标", line_close=True,
                            range_r=[0, 1], title="空气质量指标分布雷达图")
        fig.update_traces(fill="toself", opacity=0.3)
        st.plotly_chart(fig, use_container_width=True)

# 防护建议区域
st.subheader("💡 健康防护建议")
if st.session_state.pred_result is not None:
    if st.button("🤖 一键生成防护建议"):
        level = st.session_state.pred_result
        row = st.session_state.input_row_data
        advice = f"""
当前空气质量综合判定健康等级为 {level}。
指标情况：AQI:{row['AQI']}, PM2.5:{row['PM2_5']}, PM10:{row['PM10']}, NO2:{row['NO2']}, SO2:{row['SO2']}, O3:{row['O3']}。
{class_desc[level]}。
建议：
        """
        if level == 0:
            advice += "空气质量良好：各类人群可以正常户外活动，保持通风即可。"
        elif level == 1:
            advice += "空气质量轻度影响：敏感人群（老人、呼吸道疾病患者）减少长时间户外停留，外出建议佩戴口罩。"
        elif level == 2:
            advice += "空气质量中度影响：儿童、老人、心肺疾病人群尽量减少户外活动；室内多开窗，必要时开启空气净化设备。"
        elif level == 3:
            advice += "空气质量较高影响：敏感人群避免外出；普通人群缩短户外时间，外出佩戴防护口罩；关闭门窗，开启净化器。"
        elif level == 4:
            advice += "空气质量高风险：所有人尽量不外出；室内密闭，开启空气净化装置；出现咳嗽胸闷不适及时就医。"
        st.session_state.advice_text = advice

    if st.session_state.advice_text is not None:
        st.write(st.session_state.advice_text)
else:
    st.info("请先完成单条样本预测，再生成防护建议")

st.divider()

# ========== 历史预测记录 ==========
st.subheader("📜 历史预测记录")
hist_col1, hist_col2 = st.columns([5, 1])
with hist_col2:
    st.button("🗑️ 清空全部历史", on_click=clear_history)

if st.session_state.history_records.empty:
    st.info("暂无历史预测记录，完成一次预测后自动保存")
else:
    st.dataframe(st.session_state.history_records, use_container_width=True)
    st.download_button(
        "📥 导出历史记录 CSV",
        data=st.session_state.history_records.to_csv(index=False).encode("utf-8-sig"),
        file_name="history_predict.csv",
        mime="text/csv"
    )