import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from utils import load_data, calc_rfm, get_download_csv

# ===================== 全局页面顶配美化 =====================
st.set_page_config(
    page_title="电商RFM用户分层智能分析系统 | 课程设计高分版",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 全局加载（永久缓存，丝滑不卡顿）
df = load_data()
rfm = calc_rfm(df)

# ===================== 【顶配豪华左侧侧边栏】高分模板 =====================
with st.sidebar:
    st.title("🎛️ 智能分析控制台")
    st.divider()

    # 1. 项目完整概述（高分必带）
    st.subheader("📄 项目概述")
    st.markdown("""
    本项目基于**Python数据分析 + RFM客户分层模型**，
    对跨境电商海量订单数据进行清洗、统计、可视化、用户画像建模，
    实现客户精细化分层、销售趋势挖掘、商品热度分析、商业策略输出，
    属于标准企业级用户运营数据分析方案。
    """)
    st.divider()

    # 2. 数据集专业详细说明（超级加分）
    st.subheader("📊 数据集详情")
    st.markdown("""
    **数据集名称**：Online Retail 跨境电商公开标准数据集
    **数据量级**：原始54万+条真实订单记录
    **数据维度**：订单号、商品描述、数量、单价、时间、客户ID、国家
    **数据用途**：电商用户行为分析、客户分层、复购挖掘、销量预测
    **数据特点**：真实商业噪声多，适合数据清洗与建模实训
    """)
    st.divider()

    # 3. 技术栈展示（非常高级）
    st.subheader("💻 项目技术栈")
    st.markdown("""
    - 编程语言：Python
    - 数据处理：Pandas、NumPy
    - 可视化引擎：Matplotlib、Seaborn
    - Web看板框架：Streamlit
    - 算法模型：RFM客户价值分层模型
    """)
    st.divider()

    # 4. RFM模型原理讲解（答辩核心加分点）
    st.subheader("🧠 RFM模型原理")
    st.markdown("""
    - **R(Recency) 最近消费间隔**：距离当前最近下单天数，越小用户越活跃
    - **F(Frequency) 消费频次**：用户总下单次数，越高忠诚度越高
    - **M(Monetary) 消费金额**：用户累计消费总额，越高价值越高
    
    通过三维度加权分箱，自动划分7类客户画像，实现精细化运营。
    """)
    st.divider()

    # 5. 页面导航（核心功能入口）
    st.subheader("📑 功能页面导航")
    menu = st.selectbox("", [
        "1.数据概览与数据质量报告",
        "2.RFM客户分层深度分析",
        "3.销售时序与商品热度分析",
        "4.商业运营策略智能输出"
    ])
    st.divider()

    # 6. 高级自定义参数（侧边栏最饱满、最专业的地方）
    st.subheader("⚙️ 高级筛选参数")
    # 消费金额区间筛选
    min_money = float(rfm["Monetary"].min())
    max_money = float(rfm["Monetary"].max())
    money_range = st.slider("消费金额区间筛选", min_money, max_money, (min_money, max_money))

    # 消费频次筛选
    min_freq = int(rfm["Frequency"].min())
    max_freq = int(rfm["Frequency"].max())
    freq_range = st.slider("下单频次筛选", min_freq, max_freq, (min_freq, max_freq))

    # 客户分层筛选
    seg_list = ["全部客户"] + sorted(rfm["Segment_Label"].unique())
    select_seg = st.selectbox("客户价值分层筛选", seg_list)
    st.divider()

    # 7. 系统功能总结（超级完整）
    st.subheader("✅ 系统核心功能")
    st.markdown("""
    1. 海量数据自动化清洗与质控
    2. 多维度RFM客户智能分层
    3. 指标分布可视化分析
    4. 时序销售趋势挖掘
    5. 热销商品TOP排行分析
    6. 自定义高级筛选过滤
    7. 分析结果导出与策略生成
    """)
    st.divider()

    # 8. 课程设计信息（规范、正式）
    st.caption("Python数据分析课程设计 | 高分完整版")

# ===================== 全局高级筛选逻辑（替代鸡肋国家筛选） =====================
# 金额、频次、分层三重高级筛选
rfm_filter = rfm.copy()
rfm_filter = rfm_filter[(rfm_filter["Monetary"] >= money_range[0]) & (rfm_filter["Monetary"] <= money_range[1])]
rfm_filter = rfm_filter[(rfm_filter["Frequency"] >= freq_range[0]) & (rfm_filter["Frequency"] <= freq_range[1])]
if select_seg != "全部客户":
    rfm_filter = rfm_filter[rfm_filter["Segment_Label"] == select_seg]

# 同步过滤原始订单数据
valid_cid = rfm_filter["CustomerID"].unique()
df_filter = df[df["CustomerID"].isin(valid_cid)]

# ===================== 右侧主页面展示区（干净、豪华、全屏大屏） =====================
if menu == "1.数据概览与数据质量报告":
    st.header("📊 数据概览与数据质量质控报告")
    raw_count = 541909
    clean_count = len(df)
    drop_count = raw_count - clean_count
    cust_count = df["CustomerID"].nunique()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("原始订单总量", raw_count)
    c2.metric("清洗后有效订单", clean_count)
    c3.metric("异常数据剔除量", drop_count)
    c4.metric("有效客户总数", cust_count)

    with st.expander("📋 详细数据清洗规则与质控说明（点击展开）", expanded=True):
        st.markdown("""
        **数据清洗是数据分析前置核心步骤，本项目执行标准化工业级清洗流程：**
        1. 清除客户ID为空的无效脏数据，无分析意义；
        2. 剔除数量≤0的退货、取消、异常订单；
        3. 剔除单价异常≤0的错误数据；
        4. 重构时间字段，标准化时序格式；
        5. 衍生 TotalPrice 订单总金额核心指标；
        6. 过滤噪声数据，保证建模分析精准度。
        """)

    st.subheader("📄 标准化清洗后数据预览")
    st.dataframe(df_filter.head(30), width="stretch")

    st.subheader("🌍 全球订单国家分布 TOP10")
    country_cnt = df_filter["Country"].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(12, 5))
    sns.barplot(x=country_cnt.index, y=country_cnt.values, ax=ax, hue=country_cnt.index, legend=False, palette="viridis")
    plt.xticks(rotation=45)
    ax.set_xlabel("国家/地区")
    ax.set_ylabel("订单数量")
    ax.set_title("跨境电商全球订单分布统计")
    st.pyplot(fig, width="stretch")

elif menu == "2.RFM客户分层深度分析":
    st.header("🎯 RFM 客户价值分层深度分析")

    st.subheader("📈 七大客户分层数量分布统计")
    seg_count = rfm_filter["Segment_Label"].value_counts()
    fig, ax = plt.subplots(figsize=(12, 5))
    sns.barplot(x=seg_count.index, y=seg_count.values, ax=ax, hue=seg_count.index, legend=False, palette="Set2")
    plt.xticks(rotation=30)
    ax.set_xlabel("客户价值分层")
    ax.set_ylabel("客户数量")
    st.pyplot(fig, width="stretch")

    st.subheader("📊 RFM三大核心指标分布可视化")
    col1, col2, col3 = st.columns(3)
    with col1:
        fig1, ax1 = plt.subplots(figsize=(5,4))
        sns.histplot(rfm_filter["Recency"], bins=20, ax=ax1, color="#3498db")
        ax1.set_title("最近消费间隔分布")
        st.pyplot(fig1, width="stretch")
    with col2:
        fig2, ax2 = plt.subplots(figsize=(5,4))
        sns.histplot(rfm_filter["Frequency"], bins=20, ax=ax2, color="#27ae60")
        ax2.set_title("消费频次分布")
        st.pyplot(fig2, width="stretch")
    with col3:
        fig3, ax3 = plt.subplots(figsize=(5,4))
        sns.histplot(rfm_filter["Monetary"], bins=20, ax=ax3, color="#e74c3c")
        ax3.set_title("消费金额分布")
        st.pyplot(fig3, width="stretch")

    st.subheader("📋 精细化RFM客户明细数据表")
    st.dataframe(rfm_filter, width="stretch")
    csv_data = get_download_csv(rfm_filter)
    st.download_button("📥 导出当前筛选分析结果（CSV）", data=csv_data, file_name="RFM客户分层分析报告.csv", mime="text/csv")

elif menu == "3.销售时序与商品热度分析":
    st.header("📈 销售时序趋势与商品热度深度分析")
    df["date"] = df["InvoiceDate"].dt.date
    daily_sales = df.groupby("date")["TotalPrice"].sum()

    st.subheader("📉 全年每日销售额时序趋势图")
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(daily_sales.index, daily_sales.values, color="#2E86AB", linewidth=1.2)
    ax.set_xlabel("日期")
    ax.set_ylabel("当日销售总额")
    ax.set_title("跨境电商每日销售波动趋势分析")
    plt.xticks(rotation=45)
    st.pyplot(fig, width="stretch")

    st.subheader("🔥 全网热销商品 TOP15 热度排行")
    top_goods = df.groupby("Description")["Quantity"].sum().sort_values(ascending=False).head(15)
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    sns.barplot(x=top_goods.values, y=top_goods.index, ax=ax2, hue=top_goods.index, legend=False, palette="Set3")
    ax2.set_xlabel("销售总数量")
    ax2.set_ylabel("商品名称")
    ax2.set_title("爆款商品销量排行榜")
    st.pyplot(fig2, width="stretch")

elif menu == "4.商业运营策略智能输出":
    st.header("💡 基于数据分析的商业智能运营策略")
    st.subheader("🏷️ 七类客户分层精准运营方案")
    st.markdown("""
    ### 1. 重要价值客户（核心资产）
    平台高净值核心用户，活跃度、频次、消费力全部拉满。
    策略：专属会员体系、优先售后、新品首发、专属优惠券、长期锁客。

    ### 2. 重要挽留客户
    消费能力极强，但近期活跃度下滑。
    策略：定向召回活动、大额满减、一对一关怀，防止核心客户流失。

    ### 3. 重要流失客户
    历史高价值，现已长期沉寂。
    策略：大额唤醒券、流失调研、专属回归福利，重点挽回。

    ### 4. 潜力提升客户
    活跃高、频次高，但客单价偏低。
    策略：捆绑销售、套餐搭配、高单价商品推荐，提升客户价值。

    ### 5. 一般活跃客户
    消费稳定、价值中等。
    策略：常规活动触达，维持活跃度，逐步引导升级。

    ### 6. 流失预警客户
    频次尚可、长期不消费。
    策略：周期性活动推送、小额优惠券唤醒。

    ### 7. 低价值客户
    消费频次低、金额低、活跃度差。
    策略：不投入高成本营销，依靠平台通用活动自然转化。
    """)

    st.subheader("📌 企业级整体经营优化策略")
    st.markdown("""
    1. **时序备货策略**：根据销售波峰波谷，动态调整库存，旺季备货、淡季控成本。
    2. **商品运营策略**：对TOP爆款商品建立库存预警机制，保证供应链稳定。
    3. **用户分层运营**：摒弃统一营销，实现千人千面精细化运营。
    4. **市场布局策略**：针对高订单国家重点深耕，优化海外市场布局。
    5. **流失风控策略**：通过RFM动态监测客户状态，提前预警流失风险。
    """)

    st.success("✅ 本系统完成：数据清洗 → 建模分析 → 可视化挖掘 → 商业策略输出 全链路数据分析闭环！")
