from datetime import datetime
import pandas as pd
import streamlit as st

# 設定網頁標題
st.set_page_config(
    page_title="簡易油價與加油紀錄器", page_icon="⛽", layout="centered"
)

st.title("⛽ 智慧油價與加油紀錄系統")
st.markdown("快速記錄每一次的加油花費，資料會暫存於目前的連線工作階段中。")

# 初始化 Session State 用來儲存紀錄
if "fuel_records" not in st.session_state:
    st.session_state.fuel_records = []

# --- 側邊欄或主要表單：輸入資料 ---
with st.form("fuel_form", clear_on_submit=True):
    st.subheader("📝 新增加油紀錄")

    # 自動取得今日日期與當前時間
    default_date = datetime.now().date()
    default_time = datetime.now().time()

    col1, col2 = st.columns(2)
    with col1:
        # 日期欄位（預設今日）
        record_date = st.date_input("加油日期", value=default_date)
    with col2:
        # 時間欄位（預設現在）
        record_time = st.time_input("加油時間", value=default_time)

    # 公升數與油價輸入
    col3, col4 = st.columns(2)
    with col3:
        liters = st.number_input(
            "加油公升數 (L)", min_value=0.0, format="%.2f", step=0.1
        )
    with col4:
        price_per_liter = st.number_input(
            "每公升價格 (元/L)", min_value=0.0, format="%.2f", step=0.1
        )

    # 即時計算總價預覽
    total_price = liters * price_per_liter
    st.info(計算總價：**NT$ {total_price:.2f}**元)

    # 送出按鈕
    submitted = st.form_submit_button("💾 儲存紀錄")

    if submitted:
        if liters > 0 and price_per_liter > 0:
            # 組合日期時間
            dt_str = datetime.combine(record_date, record_time).strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            # 新增至紀錄清單
            st.session_state.fuel_records.append(
                {
                    "時間": dt_str,
                    "公升數 (L)": liters,
                    "每公升價格 (元)": price_per_liter,
                    "總價 (元)": round(total_price, 2),
                }
            )
            st.success("成功新增一筆加油紀錄！")
        else:
            st.warning("請輸入大於 0 的公升數與油價！")

# --- 顯示歷史紀錄表格 ---
st.divider()
st.subheader("📊 歷史加油紀錄清單")

if len(st.session_state.fuel_records) > 0:
    # 轉換成 Pandas DataFrame 顯示
    df = pd.DataFrame(st.session_state.fuel_records)

    # 顯示總計數據
    total_spent = df["總價 (元)"].sum()
    total_liters = df["公升數 (L)"].sum()

    col_m1, col_m2 = st.columns(2)
    with col_m1:
        st.metric(label="累計總花費", value=f"NT$ {total_spent:.2f}")
    with col_m2:
        st.metric(label="累計總公升數", value=f"{total_liters:.2f} L")

    # 顯示表格
    st.dataframe(df, use_container_width=True)

    # 清除紀錄按鈕
    if st.button("🗑️ 清空所有紀錄"):
        st.session_state.fuel_records = []
        st.rerun()
else:
     st.info("目前尚無任何加油紀錄，請透過上方表單新增。")
