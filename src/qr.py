import numpy as np


def householder_qr(A):
    """
    QR decomposition using Householder reflections

    Goal:
        A = QR

    where:
        Q: orthogonal matrix (Q^T Q = I)
        R: upper triangular matrix
    """

    A = A.astype(float)

    m, n = A.shape

    # Initialize R as a working copy of A
    R = A.copy()

    # Q starts as identity
    Q = np.eye(m)

    # =====================================================
    # Apply at most min(m, n) Householder reflections
    # Each step zeroes elements below diagonal in a column
    # =====================================================
    for k in range(min(m, n)):

        # Step 1: Extract current column vector
        x = R[k:, k]

        # Step 2: Define unit vector e1
        e1 = np.zeros_like(x)
        e1[0] = 1.0

        # Step 3: Compute alpha
        alpha = np.linalg.norm(x)
        if x[0] >= 0:
            alpha = -alpha

        # Step 4: Construct Householder vector
        u = x - alpha * e1
        norm_u = np.linalg.norm(u)
        if norm_u == 0:
            continue
        v = u / norm_u

        # Step 5: Update R
        R_block = R[k:, k:]
        R[k:, k:] = (
            R_block
            -
            2 * np.outer(v, v @ R_block)
        )

        # Step 7: Update Q
        Q_block = Q[:, k:]
        Q[:, k:] = (
            Q_block
            -
            2 * np.outer(Q_block @ v, v)
        )

    return Q, R