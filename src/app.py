import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import plotly.graph_objects as go

from src.qr import householder_qr
from src.compression import (
    low_rank_approximation,
    relative_error,
    compression_ratio
)

# =====================================================
# UI 
# =====================================================

st.title("QR Householder Compression")

mode = st.radio("Choose mode", ["Image", "Matrix"])

k_values = st.text_input("Enter k values (space separated)", "1 2 3 5 10")
k_values = list(map(int, k_values.split()))

file = None
matrix_input = None

if mode == "Image":
    file = st.file_uploader("Upload image", type=["png", "jpg", "jpeg"])

elif mode == "Matrix":
    matrix_input = st.text_area("Enter matrix (rows separated by newline)")

run = st.button("Run")


# =====================================================
# PROCESS IMAGE
# =====================================================

if run and mode == "Image" and file:

    image = Image.open(file).convert("L")
    A = np.array(image, dtype=float)

    st.subheader("Original Image")
    st.image(A / 255.0, clamp=True)

    Q, R = householder_qr(A)
    m, n = A.shape

    errors = []
    ratios = []

    for k in k_values:

        A_k = low_rank_approximation(Q, R, k)

        err = relative_error(A, A_k)
        ratio = compression_ratio(m, n, k)

        errors.append(err)
        ratios.append(ratio)

        st.subheader(f"k = {k}")
        A_k_img = np.clip(A_k, 0, 255).astype(np.uint8)
        st.image(A_k_img)

    # =========================
    # ERROR PLOT 
    # =========================

    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(
        x=k_values,
        y=errors,
        mode="lines+markers",
        name="Error"
    ))

    fig1.update_layout(
        title="Relative Error",
        xaxis_title="k",
        yaxis_title="Error"
    )

    st.plotly_chart(fig1)

    # =========================
    # RATIO PLOT 
    # =========================

    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=k_values,
        y=ratios,
        mode="lines+markers",
        name="Compression Ratio"
    ))

    fig2.update_layout(
        title="Compression Ratio",
        xaxis_title="k",
        yaxis_title="Ratio"
    )

    st.plotly_chart(fig2)

# =====================================================
# PROCESS MATRIX
# =====================================================

if run and mode == "Matrix" and matrix_input:

    A = np.array(
        [list(map(float, row.split())) for row in matrix_input.strip().split("\n")]
    )

    st.subheader("Input Matrix")
    st.write(A)

    Q, R = householder_qr(A)
    m, n = A.shape

    errors = []
    ratios = []

    for k in k_values:

        A_k = low_rank_approximation(Q, R, k)

        err = relative_error(A, A_k)
        ratio = compression_ratio(m, n, k)

        errors.append(err)
        ratios.append(ratio)

        st.write(f"k = {k}")
        st.write(A_k)

    # =========================
    # ERROR PLOT
    # =========================

    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(
        x=k_values,
        y=errors,
        mode="lines+markers",
        name="Error"
    ))

    fig1.update_layout(
        title="Relative Error",
        xaxis_title="k",
        yaxis_title="Error"
    )

    st.plotly_chart(fig1)

    # =========================
    # RATIO PLOT
    # =========================

    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=k_values,
        y=ratios,
        mode="lines+markers",
        name="Compression Ratio"
    ))

    fig2.update_layout(
        title="Compression Ratio",
        xaxis_title="k",
        yaxis_title="Ratio"
    )

    st.plotly_chart(fig2)

    A = np.array(
        [list(map(float, row.split())) for row in matrix_input.strip().split("\n")]
    )