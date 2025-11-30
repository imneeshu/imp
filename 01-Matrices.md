# 1. Matrices - Complete Comprehensive Guide

## 📌 Table of Contents
- [1.1 Introduction to Matrices](#11-introduction-to-matrices)
- [1.2 Eigenvalues and Eigenvectors - Complete Guide](#12-eigenvalues-and-eigenvectors---complete-guide)
- [1.3 Normal Form (PAQ Form) - Detailed Method](#13-normal-form-paq-form---detailed-method)
- [1.4 System of Linear Equations - Complete Analysis](#14-system-of-linear-equations---complete-analysis)
- [1.5 Properties and Theorems](#15-properties-and-theorems)
- [1.6 Common Mistakes and How to Avoid Them](#16-common-mistakes-and-how-to-avoid-them)
- [1.7 Practice Problems with Full Solutions](#17-practice-problems-with-full-solutions)
- [1.8 Expected Questions](#18-expected-questions)

---

## 1.1 Introduction to Matrices

### What is a Matrix?

**Simple Definition**: A matrix is a rectangular array of numbers arranged in rows and columns. Think of it as a table of numbers.

**Example**:
```
A = [2  5  1]
    [3  0  4]
```

This is a 2×3 matrix (2 rows, 3 columns).

### Basic Matrix Operations (Quick Review)

**1. Matrix Addition**: Add corresponding elements
```
[2  3]   [1  4]   [3  7]
[5  1] + [2  3] = [7  4]
```

**2. Matrix Multiplication**: Row × Column
```
[2  3]   [1]   [2×1 + 3×2]   [8]
[5  1] × [2] = [5×1 + 1×2] = [7]
```

**3. Determinant of 2×2 Matrix**:
```
|a  b| = ad - bc
|c  d|
```

**4. Identity Matrix (I)**: Diagonal is 1, rest is 0
```
I₂ = [1  0]
     [0  1]
```

---

## 1.2 Eigenvalues and Eigenvectors - Complete Guide

### What are Eigenvalues and Eigenvectors? (Detailed Explanation)

**Real-World Analogy**: 
Imagine you're stretching a rubber sheet. Some directions stretch more than others. The eigenvalues tell you HOW MUCH each direction stretches, and eigenvectors tell you WHICH directions don't change.

**Mathematical Definition**:
For a square matrix **A**, if there exists a non-zero vector **v** and a scalar **λ** such that:
```
Av = λv
```
Then:
- **λ** (lambda) is called an **eigenvalue** of A
- **v** is called an **eigenvector** of A corresponding to λ

**Why is this important?**
- Eigenvalues tell us about the "nature" of the matrix
- They're used in solving differential equations
- They help in understanding matrix transformations
- They're essential in many engineering applications

### Key Formula and Concept

**The Fundamental Equation**:
```
Av = λv
```

This means: "When we multiply matrix A by vector v, we get the same direction (v), just scaled by λ."

**Rearranging**:
```
Av - λv = 0
(A - λI)v = 0
```

For this to have a non-zero solution, we need:
```
|A - λI| = 0
```

This is called the **characteristic equation**.

### How to Find Eigenvalues - Complete Step-by-Step Method

**Method Overview**:
1. Write the characteristic equation |A - λI| = 0
2. Calculate the determinant
3. Solve the polynomial equation
4. The roots are eigenvalues

**Detailed Steps**:

#### Step 1: Write A - λI

For matrix A, subtract λ from diagonal elements:
```
If A = [a  b]
       [c  d]

Then A - λI = [a-λ  b  ]
              [c    d-λ]
```

#### Step 2: Calculate Determinant

Set the determinant equal to zero:
```
|A - λI| = 0
```

#### Step 3: Expand and Simplify

You'll get a polynomial in λ. For a 2×2 matrix, it's a quadratic. For 3×3, it's cubic.

#### Step 4: Solve for λ

Find the roots of the polynomial. These are your eigenvalues.

### Example 1: Finding Eigenvalues (2×2 Matrix) - Complete Solution

**Question**: Find all eigenvalues of A = $\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$

**Complete Step-by-Step Solution**:

**Step 1: Write A - λI**
```
A - λI = [2-λ  -1  ]
         [-1    2-λ]
```

**Step 2: Write Characteristic Equation**
```
|A - λI| = 0

|2-λ  -1  | = 0
|-1   2-λ|
```

**Step 3: Calculate Determinant**
```
(2-λ)(2-λ) - (-1)(-1) = 0
(2-λ)² - 1 = 0
```

**Step 4: Expand**
```
(2-λ)² = 4 - 4λ + λ²
So: 4 - 4λ + λ² - 1 = 0
λ² - 4λ + 3 = 0
```

**Step 5: Factor or Use Quadratic Formula**

**Method 1: Factoring**
```
λ² - 4λ + 3 = 0
(λ - 1)(λ - 3) = 0
```

**Method 2: Quadratic Formula**
```
λ = [4 ± √(16 - 12)]/2
λ = [4 ± 2]/2
λ = 3 or λ = 1
```

**Step 6: Final Answer**
```
Eigenvalues: λ₁ = 1, λ₂ = 3
```

**Verification**: 
- Sum of eigenvalues = 1 + 3 = 4
- Trace of A = 2 + 2 = 4 ✓
- Product of eigenvalues = 1 × 3 = 3
- Determinant of A = 4 - 1 = 3 ✓

### Example 2: From Your Exam Paper - Complete Solution

**Question**: Find eigenvalues of $\begin{bmatrix} \cos\theta & -\sin\theta \\ -\sin\theta & -\cos\theta \end{bmatrix}$

**Complete Solution**:

**Step 1: Write A - λI**
```
A - λI = [cosθ-λ    -sinθ   ]
         [-sinθ    -cosθ-λ  ]
```

**Step 2: Characteristic Equation**
```
|cosθ-λ    -sinθ   | = 0
|-sinθ    -cosθ-λ  |
```

**Step 3: Calculate Determinant**
```
(cosθ - λ)(-cosθ - λ) - (-sinθ)(-sinθ) = 0
```

**Step 4: Expand Carefully**
```
(cosθ - λ)(-cosθ - λ) = -cos²θ - λcosθ + λcosθ + λ² = -cos²θ + λ²

(-sinθ)(-sinθ) = sin²θ

So: -cos²θ + λ² - sin²θ = 0
λ² - (cos²θ + sin²θ) = 0
```

**Step 5: Use Trigonometric Identity**
```
cos²θ + sin²θ = 1 (fundamental identity)

So: λ² - 1 = 0
λ² = 1
```

**Step 6: Solve**
```
λ = ±1
```

**Final Answer**: Eigenvalues are **λ = 1** and **λ = -1**

**Note**: This is independent of θ! The eigenvalues are always 1 and -1 for this type of matrix.

### Example 3: 3×3 Matrix - Complete Detailed Solution

**Question**: Find eigenvalues of A = $\begin{bmatrix} 2 & -1 & 1 \\ -1 & 2 & -1 \\ 1 & -1 & 2 \end{bmatrix}$

**Complete Solution**:

**Step 1: Write A - λI**
```
A - λI = [2-λ  -1    1  ]
         [-1   2-λ  -1  ]
         [1   -1    2-λ]
```

**Step 2: Characteristic Equation**
```
|2-λ  -1    1  |
|-1   2-λ  -1  | = 0
|1   -1    2-λ|
```

**Step 3: Expand Determinant (Using First Row)**

We'll expand along the first row:
```
(2-λ) × |2-λ  -1 | - (-1) × |-1  -1| + 1 × |-1  2-λ|
        |-1   2-λ|           |1   2-λ|       |1   -1 |
```

**Step 4: Calculate Each 2×2 Determinant**

**First term**: (2-λ) × [(2-λ)(2-λ) - (-1)(-1)]
```
= (2-λ) × [(2-λ)² - 1]
= (2-λ) × [4 - 4λ + λ² - 1]
= (2-λ) × [λ² - 4λ + 3]
= (2-λ)(λ² - 4λ + 3)
```

**Second term**: -(-1) × [(-1)(2-λ) - (-1)(1)]
```
= 1 × [-2 + λ + 1]
= λ - 1
```

**Third term**: 1 × [(-1)(-1) - (2-λ)(1)]
```
= 1 × [1 - 2 + λ]
= λ - 1
```

**Step 5: Combine All Terms**
```
(2-λ)(λ² - 4λ + 3) + (λ - 1) + (λ - 1) = 0
```

**Step 6: Expand and Simplify**
```
(2-λ)(λ² - 4λ + 3) = 2λ² - 8λ + 6 - λ³ + 4λ² - 3λ
                    = -λ³ + 6λ² - 11λ + 6

Adding the other terms:
-λ³ + 6λ² - 11λ + 6 + 2λ - 2 = 0
-λ³ + 6λ² - 9λ + 4 = 0
```

**Step 7: Factor the Cubic**

Try λ = 1:
```
-1 + 6 - 9 + 4 = 0 ✓
```

So (λ - 1) is a factor. Divide:
```
-λ³ + 6λ² - 9λ + 4 = (λ - 1)(-λ² + 5λ - 4)
```

Factor the quadratic:
```
-λ² + 5λ - 4 = -(λ² - 5λ + 4) = -(λ - 1)(λ - 4)
```

**Step 8: Final Factorization**
```
(λ - 1)(λ - 1)(λ - 4) = 0
(λ - 1)²(λ - 4) = 0
```

**Final Answer**: 
- **λ = 1** (repeated eigenvalue, multiplicity 2)
- **λ = 4** (simple eigenvalue)

**Verification**:
- Sum = 1 + 1 + 4 = 6
- Trace = 2 + 2 + 2 = 6 ✓
- Product = 1 × 1 × 4 = 4
- Determinant = ? (we can verify later)

### How to Find Eigenvectors - Complete Detailed Method

**For each eigenvalue, follow these steps**:

#### Step 1: Substitute Eigenvalue

Substitute the eigenvalue λ into (A - λI)v = 0

#### Step 2: Write the System

You'll get a system of homogeneous equations

#### Step 3: Solve Using Row Operations

Use Gaussian elimination to solve

#### Step 4: Express in Terms of Free Variables

Write the solution with parameters

#### Step 5: Write the Eigenvector

Choose convenient values for parameters

### Example 4: Finding Eigenvectors - Complete Solution

**Question**: Find eigenvectors for A = $\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$
(We already found eigenvalues: λ = 1 and λ = 3)

**Complete Solution**:

#### For λ = 1:

**Step 1: Write (A - I)v = 0**
```
[2-1  -1  ] [x]   [0]
[-1   2-1] [y] = [0]

[1  -1] [x]   [0]
[-1  1] [y] = [0]
```

**Step 2: Write the System**
```
x - y = 0  ...(1)
-x + y = 0  ...(2)
```

**Step 3: Notice Both Equations are Equivalent**

Equation (2) is just -1 times equation (1). So we only need:
```
x - y = 0
x = y
```

**Step 4: Express with Parameter**

Let y = t (where t is any real number, t ≠ 0)
Then x = t

**Step 5: Write Eigenvector**
```
v = [x] = [t] = t[1]
    [y]   [t]     [1]
```

**Eigenvector for λ = 1**: Any multiple of $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$

**Standard form**: $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$ (choosing t = 1)

#### For λ = 3:

**Step 1: Write (A - 3I)v = 0**
```
[2-3  -1  ] [x]   [0]
[-1   2-3] [y] = [0]

[-1  -1] [x]   [0]
[-1  -1] [y] = [0]
```

**Step 2: Write the System**
```
-x - y = 0  ...(1)
-x - y = 0  ...(2)
```

Both equations are the same: x + y = 0, so y = -x

**Step 3: Express with Parameter**

Let x = t, then y = -t

**Step 4: Write Eigenvector**
```
v = [x] = [t ] = t[1 ]
    [y]   [-t]     [-1]
```

**Eigenvector for λ = 3**: Any multiple of $\begin{bmatrix} 1 \\ -1 \end{bmatrix}$

**Standard form**: $\begin{bmatrix} 1 \\ -1 \end{bmatrix}$

### Example 5: Finding Eigenvectors for 3×3 Matrix

**Question**: Find eigenvectors for A = $\begin{bmatrix} 2 & -1 & 1 \\ -1 & 2 & -1 \\ 1 & -1 & 2 \end{bmatrix}$
(We found eigenvalues: λ = 1 (repeated) and λ = 4)

**Complete Solution**:

#### For λ = 4:

**Step 1: Write (A - 4I)v = 0**
```
[2-4  -1    1  ] [x]   [0]
[-1   2-4  -1  ] [y] = [0]
[1   -1    2-4] [z]   [0]

[-2  -1   1 ] [x]   [0]
[-1  -2  -1 ] [y] = [0]
[1   -1  -2] [z]   [0]
```

**Step 2: Write the System**
```
-2x - y + z = 0  ...(1)
-x - 2y - z = 0  ...(2)
x - y - 2z = 0   ...(3)
```

**Step 3: Solve Using Row Operations**

From (1): z = 2x + y

Substitute into (2):
```
-x - 2y - (2x + y) = 0
-x - 2y - 2x - y = 0
-3x - 3y = 0
x + y = 0
y = -x
```

Substitute y = -x into z = 2x + y:
```
z = 2x + (-x) = x
```

**Step 4: Write Eigenvector**

Let x = t, then y = -t, z = t
```
v = [t ]     [1 ]
    [-t] = t [-1 ]
    [t ]     [1 ]
```

**Eigenvector for λ = 4**: $\begin{bmatrix} 1 \\ -1 \\ 1 \end{bmatrix}$

#### For λ = 1 (Repeated Eigenvalue):

**Step 1: Write (A - I)v = 0**
```
[1  -1   1 ] [x]   [0]
[-1  1  -1 ] [y] = [0]
[1  -1   1 ] [z]   [0]
```

**Step 2: Notice All Rows are Related**

All rows are multiples of each other. We get:
```
x - y + z = 0
```

**Step 3: Express with Two Parameters**

We have 1 equation, 3 unknowns, so 2 free variables.

Let y = s, z = t, then:
```
x - s + t = 0
x = s - t
```

**Step 4: Write General Solution**
```
v = [s-t] = s[1] + t[-1]
    [s  ]     [1]     [0 ]
    [t  ]     [0]     [1 ]
```

**Two Linearly Independent Eigenvectors**:
- v₁ = $\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}$ (taking s=1, t=0)
- v₂ = $\begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix}$ (taking s=0, t=1)

---

## 1.3 Normal Form (PAQ Form) - Detailed Method

### What is Normal Form? (Complete Explanation)

**Definition**: The normal form of a matrix A is a diagonal matrix of the form:
```
[I_r  0]
[0    0]
```
where I_r is the r×r identity matrix and r is the rank of A.

**Why is it useful?**
- Simplifies matrix operations
- Helps understand matrix structure
- Useful in solving systems
- Important in linear algebra theory

### Complete Step-by-Step Method

**Goal**: Find matrices P and Q such that PAQ is in normal form.

**Method**:

#### Step 1: Find the Rank

Use row operations to reduce to row-echelon form and count non-zero rows.

#### Step 2: Apply Row Operations

Transform A to have identity in top-left using elementary row operations.
Keep track of these operations to form matrix P.

#### Step 3: Apply Column Operations

Transform to normal form using elementary column operations.
Keep track to form matrix Q.

#### Step 4: Construct P and Q

P = product of inverse row operation matrices
Q = product of inverse column operation matrices

### Example 6: Normal Form - Complete Detailed Solution

**Question**: Find matrices P and Q such that PAQ is in normal form, where
A = $\begin{bmatrix} 1 & 3 & 6 & -1 \\ 1 & 4 & 5 & 1 \\ 1 & 5 & 4 & 3 \end{bmatrix}$

**Complete Solution**:

#### Step 1: Find Rank Using Row Operations

**Initial Matrix**:
```
A = [1  3   6  -1]
    [1  4   5   1 ]
    [1  5   4   3 ]
```

**Operation 1**: R₂ → R₂ - R₁
```
[1  3   6  -1]
[0  1  -1   2 ]
[1  5   4   3 ]
```

**Operation 2**: R₃ → R₃ - R₁
```
[1  3   6  -1]
[0  1  -1   2 ]
[0  2  -2   4 ]
```

**Operation 3**: R₃ → R₃ - 2R₂
```
[1  3   6  -1]
[0  1  -1   2 ]
[0  0   0   0 ]
```

**Rank = 2** (2 non-zero rows)

#### Step 2: Continue Row Operations to Get Identity

**Operation 4**: R₁ → R₁ - 3R₂
```
[1  0   9  -7]
[0  1  -1   2 ]
[0  0   0   0 ]
```

#### Step 3: Apply Column Operations

**Operation 5**: C₃ → C₃ - 9C₁
```
[1  0   0  -7]
[0  1  -1   2 ]
[0  0   0   0 ]
```

**Operation 6**: C₃ → C₃ + C₂
```
[1  0   0  -7]
[0  1   0   2 ]
[0  0   0   0 ]
```

**Operation 7**: C₄ → C₄ + 7C₁
```
[1  0   0   0]
[0  1   0   2 ]
[0  0   0   0 ]
```

**Operation 8**: C₄ → C₄ - 2C₂
```
[1  0   0   0]
[0  1   0   0 ]
[0  0   0   0 ]
```

**Normal Form Achieved!**

#### Step 4: Construct P and Q

**P** is the product of inverse row operations:
- R₂ → R₂ - R₁ (inverse: R₂ → R₂ + R₁)
- R₃ → R₃ - R₁ (inverse: R₃ → R₃ + R₁)
- R₃ → R₃ - 2R₂ (inverse: R₃ → R₃ + 2R₂)
- R₁ → R₁ - 3R₂ (inverse: R₁ → R₁ + 3R₂)

**Q** is the product of inverse column operations (similar process).

**Final Answer**: 
- Normal form: $\begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}$
- P and Q are the elementary matrices corresponding to the operations

---

## 1.4 System of Linear Equations - Complete Analysis

### Understanding Systems - Complete Guide

A system of linear equations can have:
1. **Unique Solution** - Exactly one solution
2. **Infinite Solutions** - Many solutions (free variables)
3. **No Solution** - Inconsistent system

### How to Determine the Case

**Key Concept**: Use the **Rank Theorem**

For system Ax = b:
- **rank(A) = rank([A|b]) = n** → Unique solution
- **rank(A) = rank([A|b]) < n** → Infinite solutions
- **rank(A) ≠ rank([A|b])** → No solution

Where n = number of variables.

### Example 7: Complete System Analysis

**Question**: Discuss for all values of k for the system:
```
x + y + 4z = 6
x + 2y - 2z = 6
kx + y + z = 6
```

**Complete Detailed Solution**:

#### Step 1: Write Augmented Matrix

```
[A|b] = [1  1   4 | 6]
        [1  2  -2 | 6]
        [k  1   1 | 6]
```

#### Step 2: Apply Row Operations

**Operation 1**: R₂ → R₂ - R₁
```
[1   1     4    | 6]
[0   1    -6    | 0]
[k   1     1    | 6]
```

**Operation 2**: R₃ → R₃ - kR₁
```
[1   1       4      | 6]
[0   1      -6      | 0]
[0   1-k    1-4k    | 6-6k]
```

**Operation 3**: R₃ → R₃ - (1-k)R₂
```
[1   1       4          | 6]
[0   1      -6          | 0]
[0   0   -6k+6          | 6-6k]
```

#### Step 3: Analyze Each Case

**Case 1: When -6k + 6 ≠ 0, i.e., k ≠ 1**

The last row gives: (-6k + 6)z = 6 - 6k

Since -6k + 6 ≠ 0, we can solve for z:
```
z = (6 - 6k)/(-6k + 6) = (6 - 6k)/6(1 - k) = 1
```

Then we can solve for y and x uniquely.

**Result**: 
- rank(A) = 3
- rank([A|b]) = 3
- Number of variables = 3
- **Unique solution exists**

**Case 2: When k = 1**

Check the last row:
```
(-6k + 6)z = 6 - 6k
(-6 + 6)z = 6 - 6
0z = 0
```

This is always true (0 = 0), so z is a free variable.

**Result**:
- rank(A) = 2
- rank([A|b]) = 2
- Number of variables = 3
- **Infinite solutions** (one free variable)

**Case 3: No Solution**

This would occur if:
- -6k + 6 = 0 (i.e., k = 1)
- AND 6 - 6k ≠ 0

But when k = 1, we have 6 - 6k = 0, so this case doesn't occur.

#### Step 4: Find Solutions When They Exist

**For k ≠ 1 (Unique Solution)**:

From the row-echelon form:
```
z = 1
y - 6z = 0  →  y = 6
x + y + 4z = 6  →  x + 6 + 4 = 6  →  x = -4
```

**Solution**: x = -4, y = 6, z = 1

**For k = 1 (Infinite Solutions)**:

From the row-echelon form:
```
y - 6z = 0  →  y = 6z
x + y + 4z = 6  →  x + 6z + 4z = 6  →  x = 6 - 10z
```

Let z = t (free parameter), then:
- x = 6 - 10t
- y = 6t
- z = t

**General Solution**: (6 - 10t, 6t, t) where t is any real number

#### Final Answer Summary:

- **k ≠ 1**: Unique solution (x, y, z) = (-4, 6, 1)
- **k = 1**: Infinite solutions (x, y, z) = (6 - 10t, 6t, t) for any t

---

## 1.5 Properties and Theorems

### Important Properties of Eigenvalues

1. **Sum of Eigenvalues = Trace**
   - For matrix A, sum of all eigenvalues = trace(A) = sum of diagonal elements

2. **Product of Eigenvalues = Determinant**
   - Product of all eigenvalues = det(A)

3. **Eigenvalues of A⁻¹**
   - If λ is eigenvalue of A, then 1/λ is eigenvalue of A⁻¹

4. **Eigenvalues of Aⁿ**
   - If λ is eigenvalue of A, then λⁿ is eigenvalue of Aⁿ

5. **Eigenvalues of kA**
   - If λ is eigenvalue of A, then kλ is eigenvalue of kA

### Important Theorems

**Theorem 1**: A square matrix is invertible if and only if 0 is not an eigenvalue.

**Theorem 2**: Eigenvectors corresponding to distinct eigenvalues are linearly independent.

**Theorem 3**: For a symmetric matrix, eigenvalues are always real.

---

## 1.6 Common Mistakes and How to Avoid Them

### Mistake 1: Forgetting the Identity Matrix

**Wrong**: |A - λ| = 0
**Correct**: |A - λI| = 0

**Why**: You must subtract λ from diagonal elements only, not from all elements.

### Mistake 2: Sign Errors in Determinant

**Common Error**: When calculating (a-λ)(d-λ) - bc, forgetting the minus sign.

**Tip**: Always write: (a-λ)(d-λ) - bc (note the minus)

### Mistake 3: Not Checking Your Answer

**Always Verify**:
- Sum of eigenvalues = trace
- Product of eigenvalues = determinant

### Mistake 4: Confusing Rank Conditions

**Remember**:
- rank(A) = rank([A|b]) = n → Unique solution
- rank(A) = rank([A|b]) < n → Infinite solutions
- rank(A) ≠ rank([A|b]) → No solution

### Mistake 5: Not Considering All Cases

When a parameter is involved, check ALL possible values:
- When parameter makes coefficient zero
- When parameter makes constant zero
- Special cases

---

## 1.7 Practice Problems with Full Solutions

### Practice Problem 1

**Question**: Find eigenvalues and eigenvectors of $\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$

**Solution**:

Characteristic equation:
```
|3-λ  1 | = 0
|1   3-λ|

(3-λ)² - 1 = 0
9 - 6λ + λ² - 1 = 0
λ² - 6λ + 8 = 0
(λ - 2)(λ - 4) = 0
```

Eigenvalues: λ = 2, λ = 4

For λ = 2:
```
[1  1] [x] = [0]
[1  1] [y]   [0]
x + y = 0, so y = -x
Eigenvector: [1, -1]ᵀ
```

For λ = 4:
```
[-1  1] [x] = [0]
[1  -1] [y]   [0]
-x + y = 0, so y = x
Eigenvector: [1, 1]ᵀ
```

### Practice Problem 2

**Question**: For what values of k does the system have a unique solution?
```
x + 2y = 3
2x + ky = 6
```

**Solution**:

Augmented matrix:
```
[1  2 | 3]
[2  k | 6]
```

Row operation: R₂ → R₂ - 2R₁
```
[1   2    | 3]
[0  k-4   | 0]
```

For unique solution, we need k - 4 ≠ 0, so **k ≠ 4**.

---

## 1.8 Expected Questions

### Short Answer Type (2 marks)

1. **Find eigenvalues of** $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$
2. **What is the relationship between eigenvalues and trace?**
3. **Define eigenvector**
4. **When does a system have unique solution?**

### Medium Answer Type (7 marks)

1. **Find eigenvalues and eigenvectors of a 3×3 matrix**
2. **Find normal form PAQ for a given matrix**
3. **Analyze system of equations for different parameter values**

### Long Answer Type (7 marks)

1. **Complete solution of system with parameter**
2. **Diagonalization of matrix**
3. **Application problems**

---

## Important Formulas Summary

1. **Characteristic Equation**: |A - λI| = 0
2. **Sum of Eigenvalues** = Trace(A)
3. **Product of Eigenvalues** = det(A)
4. **For 2×2 matrix**: λ = $\frac{(a+d) ± \sqrt{(a+d)² - 4(ad-bc)}}{2}$
5. **Rank Theorem**: rank(A) determines solution type

---

## Study Tips

1. **Practice finding eigenvalues** for 2×2 and 3×3 matrices regularly
2. **Memorize the characteristic equation** method
3. **Understand rank concept** thoroughly - it's crucial
4. **Practice row/column operations** until they become second nature
5. **Always verify** your eigenvalues using trace and determinant
6. **Work through examples** step by step, don't skip steps
7. **Practice parameter problems** - they're common in exams

---

**Next Topic**: [Partial Derivatives →](./02-Partial-Derivatives.md)
