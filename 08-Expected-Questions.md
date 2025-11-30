# 8. Expected Questions - Based on Exam Pattern

## 📌 Overview

This document contains **all expected questions** based on the pattern from previous 4 years of Engineering Mathematics 1 (BAS103) exam papers.

**Exam Pattern**:
- **Total Marks**: 70
- **Time**: 3 Hours
- **Section A**: 7 questions (2 marks each) - Attempt all
- **Section B**: 5 questions (attempt any 3) - 7 marks each  
- **Section C**: Long questions (attempt any 1 from each) - 7 marks each

---

## SECTION A - Short Answer Questions (2 marks each)

### Topic 1: Matrices

**Q1. Find eigenvalues of** $\begin{bmatrix} \cos\theta & -\sin\theta \\ -\sin\theta & -\cos\theta \end{bmatrix}$

**Expected Answer**: 
- Characteristic equation: λ² - 1 = 0
- Eigenvalues: **λ = 1, λ = -1**

**Q2. What is the relationship between eigenvalues and trace of a matrix?**
- **Answer**: Sum of eigenvalues = Trace of matrix

**Q3. Define eigenvector.**
- **Answer**: Non-zero vector v such that Av = λv for some eigenvalue λ

**Q4. When does a system of linear equations have unique solution?**
- **Answer**: When rank(A) = rank([A|b]) = number of variables

---

### Topic 2: Partial Derivatives

**Q5. If u = $\frac{x² + y²}{x + y}$, find $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y}$**

**Expected Answer**:
- u is homogeneous of degree 1
- By Euler's theorem: $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y} = u = \frac{x² + y²}{x + y}$

**Q6. What is the difference between total and partial derivatives?**
- **Answer**: 
  - Partial: Only one variable changes, others constant
  - Total: All variables can change, considers dependencies

**Q7. If u = f(x,y) is homogeneous of degree n, what is $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y}$?**
- **Answer**: nu (by Euler's theorem)

---

### Topic 3: Jacobians

**Q8. What are applications of Jacobians?**
- **Answer**: 
  1. Change of variables in integration
  2. Functional dependence
  3. Area/volume transformation
  4. Solving systems of equations

**Q9. Find ∂(x,y)/∂(r,θ) for polar coordinates.**
- **Answer**: r

**Q10. If Jacobian = 0, what does it mean?**
- **Answer**: Functions are functionally dependent

---

### Topic 4: Multiple Integrals

**Q11. Evaluate** $\int_1^2 \int_1^3 x²y² \, dx \, dy$

**Expected Answer**:
- Inner: $\int_1^3 x²y² dx = y²[26/3]$
- Outer: $\int_1^2 (26y²/3) dy = 182/9$
- **Answer: 182/9**

**Q12. What is Dirichlet's theorem?**
- **Answer**: Formula for evaluating integrals over ellipsoid. If p, q, r all even → use formula; if any odd → integral = 0

**Q13. When does triple integral over ellipsoid equal zero?**
- **Answer**: When any of the powers (p, q, r) is odd

---

### Topic 5: Vector Calculus

**Q14. Prove that curl r⃗ = 0, where r⃗ = xî + yĵ + zk̂**

**Expected Answer**:
- curl r⃗ = |î ĵ k̂; ∂/∂x ∂/∂y ∂/∂z; x y z|
- = î(0-0) - ĵ(0-0) + k̂(0-0) = **0**

**Q15. State Stokes' theorem.**
- **Answer**: $\oint_C \vec{F} \cdot d\vec{r} = \iint_S (\nabla \times \vec{F}) \cdot \hat{n} \, dS$

**Q16. State Liouville's theorem.**
- **Answer**: If f(z) is entire and bounded, then f(z) is constant

**Q17. What is divergence?**
- **Answer**: Measure of how vector field spreads out: div F⃗ = ∂Fₓ/∂x + ∂Fᵧ/∂y + ∂Fᵢ/∂z

---

## SECTION B - Medium Answer Questions (7 marks each, attempt any 3)

### Topic 1: Matrices

**Q1. Find eigenvalues and eigenvectors of**
A = $\begin{bmatrix} 2 & -1 & 1 \\ -1 & 2 & -1 \\ 1 & -1 & 2 \end{bmatrix}$

**Expected Solution**:
1. Characteristic equation: |A - λI| = 0
2. Expand determinant: -λ³ + 6λ² - 9λ + 4 = 0
3. Factor: (λ - 1)²(λ - 4) = 0
4. Eigenvalues: λ = 1 (repeated), λ = 4
5. For each eigenvalue, solve (A - λI)v = 0 to find eigenvectors

---

**Q2. Find matrices P and Q such that PAQ is in normal form, where**
A = $\begin{bmatrix} 1 & 3 & 6 & -1 \\ 1 & 4 & 5 & 1 \\ 1 & 5 & 4 & 3 \end{bmatrix}$

**Expected Solution**:
1. Find rank using row operations
2. Use elementary row operations to get identity
3. Use elementary column operations
4. Keep track of operations to form P and Q
5. Result: PAQ = $\begin{bmatrix} I_2 & 0 \\ 0 & 0 \end{bmatrix}$ (rank = 2)

---

**Q3. Discuss for all values of k for the system:**
x + y + 4z = 6
x + 2y - 2z = 6  
kx + y + z = 6

**Expected Solution**:
1. Write augmented matrix
2. Use row operations
3. Analyze:
   - **k ≠ 1**: Unique solution (rank = 3)
   - **k = 1**: Infinite solutions (rank = 2 < 3)

---

### Topic 2: Partial Derivatives

**Q4. Find the nth derivative of** $\tan^{-1}\left(\frac{x}{a}\right)$

**Expected Solution**:
1. Find first few derivatives
2. Identify pattern
3. General formula: $(-1)^{n-1}(n-1)! \cdot \frac{\sin(n\theta)}{a^n \sin^n(\theta)}$
   where θ = tan⁻¹(x/a)

---

**Q5. If u = f(r) where r² = x² + y², prove that:**
$\frac{\partial² u}{\partial x²} + \frac{\partial² u}{\partial y²} = f''(r) + \frac{1}{r}f'(r)$

**Expected Solution**:
1. Find ∂r/∂x = x/r, ∂r/∂y = y/r
2. Find ∂u/∂x = f'(r)(x/r)
3. Find ∂²u/∂x²
4. Find ∂²u/∂y² similarly
5. Add both and simplify

---

### Topic 3: Jacobians

**Q6. If u = xyz, v = x² + y² + z², w = x + y + z, find** $\frac{\partial(x,y,z)}{\partial(u,v,w)}$

**Expected Solution**:
1. Find ∂(u,v,w)/∂(x,y,z) first
2. Calculate the 3×3 determinant
3. Take inverse: ∂(x,y,z)/∂(u,v,w) = 1/[∂(u,v,w)/∂(x,y,z)]

---

### Topic 4: Multiple Integrals

**Q7. Change the order of integration and evaluate:**
$\int_0^{2a} \int_{x²}^{3a-x} (x² + y²) \, dy \, dx$

**Expected Solution**:
1. Draw the region
2. Find intersection: x² = 3a - x
3. Split region if needed
4. Write new limits
5. Evaluate in new order

---

**Q8. Apply Dirichlet's theorem to evaluate:**
$\iiint xyz \, dx \, dy \, dz$ over ellipsoid $\frac{x²}{a²} + \frac{y²}{b²} + \frac{z²}{c²} \leq 1$

**Expected Solution**:
1. Identify p = 1, q = 1, r = 1 (all odd)
2. Since any power is odd, integral = **0**
3. Reason: Symmetry + odd function

---

### Topic 5: Vector Calculus

**Q9. Show that div(grad rⁿ) = n(n+1)rⁿ⁻²**

**Expected Solution**:
1. Find grad rⁿ = n rⁿ⁻² r⃗
2. Find div(grad rⁿ) = n div(rⁿ⁻² r⃗)
3. Calculate div(rⁿ⁻² r⃗) = (n+1)rⁿ⁻²
4. Result: n(n+1)rⁿ⁻²

---

**Q10. Show that f(r)r⃗ is irrotational**

**Expected Solution**:
1. curl[f(r)r⃗] = f(r)curl(r⃗) + grad f(r) × r⃗
2. curl(r⃗) = 0
3. grad f(r) × r⃗ = (f'(r)/r)(r⃗ × r⃗) = 0
4. Therefore curl = 0 → irrotational

---

## SECTION C - Long Answer Questions (7 marks each, attempt any 1 from each)

### Topic 1: Matrices

**Q1. Find eigenvalues and eigenvectors of**
A = $\begin{bmatrix} 2 & -1 & 1 \\ -1 & 2 & -1 \\ 1 & -1 & 2 \end{bmatrix}$

**Complete solution with all steps** (similar to Section B Q1, but more detailed)

---

**Q2. Discuss for all values of k for the system:**
x + y + 4z = 6
x + 2y - 2z = 6
kx + y + z = 6

**Complete analysis** (similar to Section B Q3, but more detailed)

---

### Topic 2: Partial Derivatives & Curve Tracing

**Q3. Trace the curve** y²(a + x) = x²(3a - x)

**Expected Solution**:
1. Check symmetry (symmetric about x-axis)
2. Check origin (passes through)
3. Find intercepts (x = 0, x = 3a)
4. Find asymptotes (x = -a is vertical asymptote)
5. Determine region of existence
6. Plot the curve

---

**Q4. If u = f(r) where r² = x² + y², prove that:**
$\frac{\partial² u}{\partial x²} + \frac{\partial² u}{\partial y²} = f''(r) + \frac{1}{r}f'(r)$

**Complete proof** (similar to Section B Q5, but more detailed)

---

### Topic 3: Jacobians & Optimization

**Q5. If u = xyz, v = x² + y² + z², w = x + y + z, find** $\frac{\partial(x,y,z)}{\partial(u,v,w)}$

**Complete solution** (similar to Section B Q6)

---

**Q6. Find maxima and minima of** f(x,y) = sin x + sin y + sin(x + y)

**Expected Solution**:
1. Find critical points: ∂f/∂x = 0, ∂f/∂y = 0
2. Solve: cos x + cos(x+y) = 0, cos y + cos(x+y) = 0
3. Get x = y, then solve for x
4. Find second derivatives: r, s, t
5. Apply test at each critical point
6. Classify as max/min/saddle

---

### Topic 4: Multiple Integrals

**Q7. Find area inside r = 2a cos θ and outside r = a**

**Expected Solution**:
1. Find intersection: 2a cos θ = a → θ = ±π/3
2. Area = (1/2)∫_{-π/3}^{π/3}[(2a cos θ)² - a²] dθ
3. Simplify: (1/2)a²∫[4cos²θ - 1] dθ
4. Use cos²θ = (1+cos2θ)/2
5. Integrate: a²(π/3 + √3/2)

---

**Q8. Change order of integration and evaluate:**
$\int_0^{2a} \int_{x²}^{3a-x} (x² + y²) \, dy \, dx$

**Complete solution** (similar to Section B Q7)

---

### Topic 5: Vector Calculus

**Q9. Show that div(grad rⁿ) = n(n+1)rⁿ⁻²**

**Complete proof** (similar to Section B Q9)

---

**Q10. Verify Stokes' theorem for:**
F⃗ = (x² + y²)î - 2xyĵ
over rectangle: x = 0, x = a, y = 0, y = b

**Expected Solution**:
1. Calculate curl F⃗ = -4y k̂
2. Evaluate surface integral: ∬(curl F⃗)·n̂ dS = -2ab²
3. Evaluate line integral around boundary:
   - Path 1: (0,0) to (a,0)
   - Path 2: (a,0) to (a,b)
   - Path 3: (a,b) to (0,b)
   - Path 4: (0,b) to (0,0)
4. Sum = -2ab²
5. Both sides equal → Verified!

---

## Study Strategy

### Week Before Exam

1. **Day 1-2**: Revise all formulas
2. **Day 3-4**: Solve Section A type questions (quick practice)
3. **Day 5-6**: Solve Section B type questions (medium practice)
4. **Day 7**: Solve Section C type questions (complete solutions)

### During Exam

1. **Read all questions first** - plan your time
2. **Start with Section A** - quick marks
3. **Choose Section B questions** you're most confident about
4. **Choose Section C questions** carefully
5. **Show all steps** - partial credit is important
6. **Check your work** if time permits

### Important Reminders

- ✅ **Show all steps** - even if final answer is wrong, you get partial credit
- ✅ **Write clearly** - presentation matters
- ✅ **Use proper notation** - mathematical symbols correctly
- ✅ **Check units** if applicable
- ✅ **Don't leave blanks** - attempt everything

---

## Formula Quick Reference

### Matrices
- Eigenvalues: |A - λI| = 0
- Sum of eigenvalues = Trace
- Product of eigenvalues = Determinant

### Partial Derivatives
- Euler's: $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y} = nu$ (if homogeneous degree n)

### Jacobians
- Polar: ∂(x,y)/∂(r,θ) = r
- Inverse: ∂(x,y)/∂(u,v) = 1/[∂(u,v)/∂(x,y)]

### Multiple Integrals
- Dirichlet: If p,q,r all even → use formula; any odd → 0
- Polar area: A = (1/2)∫[r₂² - r₁²]dθ

### Vector Calculus
- grad φ = ∇φ
- div F⃗ = ∇·F⃗
- curl F⃗ = ∇ × F⃗
- curl r⃗ = 0
- div(grad rⁿ) = n(n+1)rⁿ⁻²

### Maxima/Minima
- Critical: ∂f/∂x = 0, ∂f/∂y = 0
- Test: rt - s² > 0, r < 0 → Max; r > 0 → Min

---

**Good Luck with Your Exam! 🎯**

Remember: Understanding concepts > Memorizing. You've got this! 💪

---

**Back to**: [Main Guide →](./README.md)

