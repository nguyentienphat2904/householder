# 🐧Pseudocode: QR Decomposition using Householder & Low-Rank Approximation

## Algorithm 1: Householder QR Decomposition
```bash
Input: Matrix A ∈ R^(m×n)  
Output: Q, R such that A = QR  

R ← A  
Q ← I_m  

for k = 1 to min(m, n) do:

    x ← R[k:m, k]              # extract column vector

    e1 ← [1, 0, 0, ..., 0]^T

    α ← ||x||₂  
    if x[1] ≥ 0:
        α ← -α

    u ← x - α e1  
    v ← u / ||u||

    # Apply Householder reflection to R
    R[k:m, k:n] ← R[k:m, k:n] - 2 v (v^T R[k:m, k:n])

    # Accumulate transformation into Q
    Q[:, k:m] ← Q[:, k:m] - 2 (Q[:, k:m] v) v^T

end for

return Q, R
```

## Algorithm 2: Low-Rank Approximation
```bash
Input: Q, R, rank k  
Output: Approximated matrix A_k  

Q_k ← first k columns of Q  
R_k ← first k rows of R  

A_k ← Q_k × R_k  

return A_k  
```

## Algorithm 3: Relative Error
```bash
Input: A, A_k  
Output: error ε_k  

ε_k ← ||A - A_k||_F / ||A||_F  

return ε_k  
```

## Algorithm 4: Compression Ratio
```bash
Input: m, n, k  
Output: compression ratio CR  

original_size ← m × n  
compressed_size ← k × (m + n)  

CR ← compressed_size / original_size  

return CR  
```

# 🎯Overall Workflow
```bash
Read input A (matrix or image)

Step 1: QR decomposition using Householder  
A → Q, R  

Step 2: For each k:  
    Compute A_k = Q_k R_k  
    Compute error ε_k  
    Compute compression ratio CR  

Step 3: Save results:  
- A_k matrices / images  
- Q, R  
- error plot  
- compression ratio plot  
```