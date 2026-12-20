import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import requests
import streamlit as st

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

@st.cache_data(show_spinner="正在加载并清洗数据集...")
def load_data():
    path = "data/Online Retail.xlsx"
    try:
        df = pd.read_excel(path)
    except Exception:
        url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"
        resp = requests.get(url, timeout=30)
        df = pd.read_excel(BytesIO(resp.content))

    df = df.dropna(subset=["CustomerID"])
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["Country"] = df["Country"].astype(str)
    return df

@st.cache_data(show_spinner="计算RFM指标与客户分层...")
def calc_rfm(df):
    max_date = df["InvoiceDate"].max()
    rfm = df.groupby("CustomerID").agg(
        Recency=("InvoiceDate", lambda x: (max_date - x.max()).days),
        Frequency=("InvoiceNo", "nunique"),
        Monetary=("TotalPrice", "sum")
    ).reset_index()

    rfm["R_score"] = pd.qcut(rfm["Recency"], 5, labels=[5, 4, 3, 2, 1])
    rfm["F_score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
    rfm["M_score"] = pd.qcut(rfm["Monetary"], 5, labels=[1, 2, 3, 4, 5])

    def get_segment_label(r, f, m):
        r, f, m = int(r), int(f), int(m)
        if r >= 4 and f >= 4 and m >= 4:
            return "重要价值客户"
        elif r >= 4 and f < 3 and m >= 4:
            return "重要挽留客户"
        elif r < 3 and f >= 4 and m >= 4:
            return "重要流失客户"
        elif r >= 4 and f >= 4 and m < 3:
            return "潜力客户"
        elif r < 3 and f < 3 and m < 3:
            return "低价值客户"
        elif r < 3 and f >= 3:
            return "流失客户"
        else:
            return "一般客户"

    rfm["RFM_Segment"] = rfm["R_score"].astype(str) + rfm["F_score"].astype(str) + rfm["M_score"].astype(str)
    rfm["Segment_Label"] = rfm.apply(lambda row: get_segment_label(row["R_score"], row["F_score"], row["M_score"]), axis=1)
    return rfm

def get_download_csv(df):
    return df.to_csv(index=False, encoding="utf-8-sig")
