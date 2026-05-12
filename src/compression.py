import os

import numpy as np
import matplotlib.pyplot as plt

from PIL import Image

from qr import householder_qr


# =========================================================
# LOW-RANK APPROXIMATION
# =========================================================

def low_rank_approximation(Q, R, k):
    """
    A_k = Q_k R_k
    """

    Q_k = Q[:, :k]

    R_k = R[:k, :]

    return Q_k @ R_k


# =========================================================
# FROBENIUS RELATIVE ERROR
# =========================================================

def relative_error(A, A_k):
    """
    Relative Frobenius error
    """

    return (
        np.linalg.norm(A - A_k, ord='fro')
        /
        np.linalg.norm(A, ord='fro')
    )


# =========================================================
# COMPRESSION RATIO
# =========================================================

def compression_ratio(m, n, k):
    """
    Compression ratio

    Original:
        m*n

    Compressed:
        k(m+n)
    """

    original_size = m * n

    compressed_size = k * (m + n)

    return compressed_size / original_size


# =========================================================
# MATRIX COMPRESSION
# =========================================================

def compress_matrix(
        A,
        k_values,
        output_dir
):
    """
    Compress matrix using QR low-rank approximation
    """

    os.makedirs(output_dir, exist_ok=True)

    m, n = A.shape

    # =====================================================
    # QR decomposition
    # =====================================================

    print("=" * 60)
    print("QR decomposition using Householder")

    Q, R = householder_qr(A)

    # =====================================================
    # SAVE A, Q, R
    # =====================================================

    np.savetxt(
        f"{output_dir}/A.txt",
        A,
        fmt="%.6f"
    )

    np.savetxt(
        f"{output_dir}/Q.txt",
        Q,
        fmt="%.6f"
    )

    np.savetxt(
        f"{output_dir}/R.txt",
        R,
        fmt="%.6f"
    )

    print("Check A ≈ QR :",
          np.allclose(A, Q @ R))

    print("Check Q^TQ = I :",
          np.allclose(Q.T @ Q, np.eye(m)))

    errors = []

    ratios = []

    # =====================================================
    # COMPRESSION LOOP
    # =====================================================

    for k in k_values:

        if k > min(m, n):

            print(f"Skip k={k} (invalid)")

            continue

        A_k = low_rank_approximation(Q, R, k)

        error = relative_error(A, A_k)

        ratio = compression_ratio(m, n, k)

        errors.append(error)

        ratios.append(ratio)

        print("=" * 60)
        print(f"k = {k}")

        print(f"Relative Error = {error:.8f}")

        print(f"Compression Ratio = {ratio:.4f}")

        # -------------------------------------------------
        # SAVE APPROXIMATED MATRIX
        # -------------------------------------------------

        np.savetxt(
            f"{output_dir}/A_k_{k}.txt",
            A_k,
            fmt="%.6f"
        )

    # =====================================================
    # ERROR PLOT
    # =====================================================

    plt.figure(figsize=(8, 5))

    plt.plot(k_values[:len(errors)], errors, marker='o')

    for i in range(len(errors)):

        plt.text(
            k_values[i],
            errors[i],
            f"{errors[i]:.4f}"
        )

    plt.xlabel("k")

    plt.ylabel("Relative Frobenius Error")

    plt.title("Matrix Compression Error")

    plt.grid(True)

    plt.savefig(
        f"{output_dir}/error_plot.png",
        dpi=300,
        bbox_inches='tight'
    )

    plt.close()

    # =====================================================
    # COMPRESSION RATIO PLOT
    # =====================================================

    plt.figure(figsize=(8, 5))

    plt.plot(k_values[:len(ratios)], ratios, marker='o')

    for i in range(len(ratios)):

        plt.text(
            k_values[i],
            ratios[i],
            f"{ratios[i]:.2f}"
        )

    plt.xlabel("k")

    plt.ylabel("Compression Ratio")

    plt.title("Matrix Compression Ratio")

    plt.grid(True)

    plt.savefig(
        f"{output_dir}/compression_ratio.png",
        dpi=300,
        bbox_inches='tight'
    )

    plt.close()

    print("=" * 60)
    print("Matrix compression completed.")


# =========================================================
# IMAGE COMPRESSION
# =========================================================

def compress_image(
        image_path,
        k_values,
        output_dir
):
    """
    Compress grayscale image using QR approximation
    """

    os.makedirs(output_dir, exist_ok=True)

    # =====================================================
    # LOAD IMAGE
    # =====================================================

    image = Image.open(image_path).convert("L")

    A = np.array(image, dtype=float)

    m, n = A.shape

    print("=" * 60)
    print("Image loaded successfully")

    print("Image shape:", A.shape)

    # =====================================================
    # QR DECOMPOSITION
    # =====================================================

    Q, R = householder_qr(A)

    # =====================================================
    # SAVE Q, R
    # =====================================================

    np.savetxt(
        f"{output_dir}/Q.txt",
        Q,
        fmt="%.6f"
    )

    np.savetxt(
        f"{output_dir}/R.txt",
        R,
        fmt="%.6f"
    )

    errors = []

    ratios = []

    # =====================================================
    # SAVE ORIGINAL IMAGE
    # =====================================================

    Image.fromarray(
        A.astype(np.uint8)
    ).save(
        f"{output_dir}/original.png"
    )

    # =====================================================
    # COMPRESSION LOOP
    # =====================================================

    for k in k_values:

        if k > min(m, n):

            print(f"Skip k={k} (invalid)")

            continue

        A_k = low_rank_approximation(Q, R, k)

        error = relative_error(A, A_k)

        ratio = compression_ratio(m, n, k)

        errors.append(error)

        ratios.append(ratio)

        print("=" * 60)
        print(f"k = {k}")

        print(f"Relative Error = {error:.8f}")

        print(f"Compression Ratio = {ratio:.4f}")

        # -------------------------------------------------
        # CLIP PIXEL VALUES
        # -------------------------------------------------

        A_k = np.clip(A_k, 0, 255)

        # -------------------------------------------------
        # SAVE COMPRESSED IMAGE
        # -------------------------------------------------

        Image.fromarray(
            A_k.astype(np.uint8)
        ).save(
            f"{output_dir}/compressed_k_{k}.png"
        )

    # =====================================================
    # ERROR PLOT
    # =====================================================

    plt.figure(figsize=(8, 5))

    plt.plot(k_values[:len(errors)], errors, marker='o')

    for i in range(len(errors)):

        plt.text(
            k_values[i],
            errors[i],
            f"{errors[i]:.4f}"
        )

    plt.xlabel("k")

    plt.ylabel("Relative Frobenius Error")

    plt.title("Image Compression Error")

    plt.grid(True)

    plt.savefig(
        f"{output_dir}/error_plot.png",
        dpi=300,
        bbox_inches='tight'
    )

    plt.close()

    # =====================================================
    # COMPRESSION RATIO PLOT
    # =====================================================

    plt.figure(figsize=(8, 5))

    plt.plot(k_values[:len(ratios)], ratios, marker='o')

    for i in range(len(ratios)):

        plt.text(
            k_values[i],
            ratios[i],
            f"{ratios[i]:.2f}"
        )

    plt.xlabel("k")

    plt.ylabel("Compression Ratio")

    plt.title("Image Compression Ratio")

    plt.grid(True)

    plt.savefig(
        f"{output_dir}/compression_ratio.png",
        dpi=300,
        bbox_inches='tight'
    )

    plt.close()

    print("=" * 60)
    print("Image compression completed.")