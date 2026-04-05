import streamlit as st
import os  # <--- 就是少了這一行！請務必補上
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# --- 終極中文字體修復 ---
font_path = 'NotoSansTC-Regular.ttf'

if os.path.exists(font_path):
    # 1. 強制加入字體到管理員
    fe = fm.FontEntry(
        fname=font_path,
        name='CustomFont' # 我們自己幫它取一個簡單的名字
    )
    fm.fontManager.ttflist.insert(0, fe) # 把這個字體插到清單的第一個
    
    # 2. 全域設定使用這個 'CustomFont'
    plt.rcParams['font.family'] = 'CustomFont'
    plt.rcParams['axes.unicode_minus'] = False
else:
    st.error(f"找不到字體檔：{font_path}，請檢查 GitHub 上是否有此檔案。")

# 頁面設定
st.set_page_config(page_title="旅遊花費分析系統", layout="wide")
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei', 'Arial Unicode MS'] # 中文支援

st.title("✈️ 旅遊花費追蹤網頁版")

# 初始化資料儲存 (使用 Session State 確保重新整理時資料不會消失)
if 'expenses' not in st.session_state:
    st.session_state.expenses = []

# --- 側邊欄：輸入區 ---
with st.sidebar:
    st.header("新增花費")
    date = st.date_input("日期")
    category = st.selectbox("分類", ["食", "衣", "住", "行", "育", "樂"])
    item = st.text_input("項目", placeholder="例如：拉麵")
    cost = st.number_input("金額", min_value=0, step=10)
    
    if st.button("加入紀錄"):
        if item:
            st.session_state.expenses.append({
                "日期": str(date),
                "分類": category,
                "項目": item,
                "金額": cost
            })
            st.success(f"已加入：{item}")
        else:
            st.error("請輸入項目名稱！")

# --- 主畫面：報表呈現 ---
if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    total_all = df["金額"].sum()

    # 1. 總覽
    st.metric("💰 旅遊總花費", f"{total_all:,} 元")
    
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 詳細花費清單")
        st.dataframe(df, use_container_width=True)

    with col2:
        st.subheader("🍰 分類佔比圖")
        category_totals = df.groupby("分類")["金額"].sum()
        fig, ax = plt.subplots()
        ax.pie(category_totals, labels=category_totals.index, autopct='%1.1f%%', startangle=140)
        st.pyplot(fig)

    # 2. 統計分析
    st.divider()
    st.subheader("📈 多維度分析")
    
    sub_col1, sub_col2 = st.columns(2)
    with sub_col1:
        st.write("**📅 依日期統計**")
        st.table(df.groupby("日期")["金額"].sum())
    
    with sub_col2:
        st.write("**📂 依分類統計**")
        st.table(df.groupby("分類")["金額"].sum())

    if st.button("清除所有紀錄"):
        st.session_state.expenses = []
        st.rerun()
else:
    st.info("目前還沒有資料，請從左側欄位開始輸入！")