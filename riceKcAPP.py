# -*- coding: utf-8 -*-
"""
水稻作物系数计算器 (Streamlit 紧凑布局 + 手动输入 + 统一字体18px)
"""

import streamlit as st

# 页面配置
st.set_page_config(page_title="水稻作物系数计算器v1", layout="wide")

# ================= 辅助函数 =================
def float_input(label, default=0.0, fmt="%.2f"):
    """文本输入浮点数，支持手动输入，不显示加减按钮"""
    val = st.text_input(label, value="", key=label)
    try:
        return float(val)
    except:
        return default

def format_result(val):
    """格式化结果：有数值 → 保留三位小数；无数值 → 显示 —"""
    return f"{val:.3f}" if val is not None else "—"

# ================= 全局 CSS 美化 =================
st.markdown("""
<style>
.block-container {
    max-width: 650px;    
    margin: auto;        
    padding: 10px;
}

/* app 区域样式 */
.app-box {
    padding: 5px;
    border: 1px solid #ccc;
    border-radius: 8px;
    background-color: #f9f9f9;
    box-shadow: 2px 2px 8px rgba(0,0,0,0.05);
}

/* 横幅 */
.banner {
    display: flex;
    align-items: center;
    justify-content: center;
    height: 100px;
    background-color: #2e86c1; 
    border-radius: 0px;
    margin-bottom: 10px;
}
.banner h1 {
    font-size: 28px;
    font-weight: 600;
    color: white;
    margin: 0;
    line-height: 60px;
}

/* 子标题 */
h2 {
    font-size: 18px !important;  
    margin-top: 6px;
    margin-bottom: 6px;
    color: #2c3e50;
    font-weight: 600
}

/* 输入框标签和数字字体 */
label {
    font-size: 20px !important;
    font-weight: 500 !important;
}
.stTextInput input {
    font-size: 18px !important;
    padding: 6px 8px !important;
}

/* 结果区 */
.result-label {
    font-size: 18px;
    font-weight: bold;
    color: #2c3e50;
    margin-bottom: 2px;
}
.result-box {
    border: 1px solid #ddd;
    border-radius: 6px;
    padding: 6px 10px;
    background-color: #fff;
    text-align: left;
    font-size: 18px;
    color: #d9534f;
    font-weight: bold;
    margin-bottom: 8px;
}
</style>
""", unsafe_allow_html=True)

# ================= 顶部横幅 =================
st.markdown(
    """
    <div class="banner">
        <h1>水稻作物系数计算器</h1>
    </div>
    """,
    unsafe_allow_html=True
)

# ================= 主体内容 =================
with st.container():
    st.markdown('<div class="app-box">', unsafe_allow_html=True)

    # ---------- 基础参数 ----------
    st.header("基础 Kc 输入")
    col1, col2, col3 = st.columns(3)
    with col1: kcini = float_input("Kc 初期", 0.0, fmt=".3f")
    with col2: kcmid = float_input("Kc 中期", 0.0, fmt=".3f")
    with col3: kcend = float_input("Kc 末期", 0.0, fmt=".3f")

    # ---------- 生长初期 ----------
    st.header("生长初期")
    col1, col2, col3 = st.columns(3)
    with col1:
        u1ini = float_input("U_ini (m/s)", 0.0, fmt=".2f")
        rh1ini = float_input("RHmin_ini (%)", 0.0, fmt=".1f")
    with col2:
        u2ini = float_input("U'_ini (m/s)", 0.0, fmt=".2f")
        rh2ini = float_input("RHmin'_ini (%)", 0.0, fmt=".1f")
    with col3:
        hini = float_input("h_ini (m)", 0.0, fmt=".2f")
        et0ini = float_input("ET0_ini (mm/d)", 0.0, fmt=".2f")

    # ---------- 生长中期 ----------
    st.header("生长中期")
    col1, col2, col3 = st.columns(3)
    with col1:
        u1mid = float_input("U_mid (m/s)", 0.0, fmt=".2f")
        rh1mid = float_input("RHmin_mid (%)", 0.0, fmt=".1f")
    with col2:
        u2mid = float_input("U'_mid (m/s)", 0.0, fmt=".2f")
        rh2mid = float_input("RHmin'_mid (%)", 0.0, fmt=".1f")
    with col3:
        hmid = float_input("h_mid (m)", 0.0, fmt=".2f")
        et0mid = float_input("ET0_mid (mm/d)", 0.0, fmt=".2f")

    # ---------- 生长晚期 ----------
    st.header("生长晚期")
    col1, col2, col3 = st.columns(3)
    with col1:
        u1end = float_input("U_end (m/s)", 0.0, fmt=".2f")
        rh1end = float_input("RHmin_end (%)", 0.0, fmt=".1f")
    with col2:
        u2end = float_input("U'_end (m/s)", 0.0, fmt=".2f")
        rh2end = float_input("RHmin'_end (%)", 0.0, fmt=".1f")
    with col3:
        hend = float_input("h_end (m)", 0.0, fmt=".2f")
        et0end = float_input("ET0_end (mm/d)", 0.0, fmt=".2f")

    # ---------- 计算结果 ----------
    st.header("计算结果")

    kc_ini_adj = kc_mid_adj = kc_end_adj = kc_all_val = None

    if st.button("点击计算"):
        kc_ini_adj = kcini + (0.04*(u2ini-u1ini) - 0.004*(rh2ini-rh1ini)) * ((hini/3)**0.3)
        kc_mid_adj = kcmid + (0.04*(u2mid-u1mid) - 0.004*(rh2mid-rh1mid)) * ((hmid/3)**0.3)
        kc_end_adj = kcend + (0.04*(u2end-u1end) - 0.004*(rh2end-rh1end)) * ((hend/3)**0.3)
        kc_all_val = (kc_ini_adj*et0ini + kc_mid_adj*et0mid + kc_end_adj*et0end) / (et0ini + et0mid + et0end)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<p class='result-label'>初期 Kc</p>", unsafe_allow_html=True)
        st.markdown(f"<div class='result-box'>{format_result(kc_ini_adj)}</div>", unsafe_allow_html=True)

        st.markdown("<p class='result-label'>晚期 Kc</p>", unsafe_allow_html=True)
        st.markdown(f"<div class='result-box'>{format_result(kc_end_adj)}</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<p class='result-label'>中期 Kc</p>", unsafe_allow_html=True)
        st.markdown(f"<div class='result-box'>{format_result(kc_mid_adj)}</div>", unsafe_allow_html=True)

        st.markdown("<p class='result-label'>全生育期 Kc</p>", unsafe_allow_html=True)
        st.markdown(f"<div class='result-box'>{format_result(kc_all_val)}</div>", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
