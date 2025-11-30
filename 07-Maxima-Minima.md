# 7. Maxima & Minima - Complete Guide

## 📌 Table of Contents
- [7.1 Finding Critical Points](#71-finding-critical-points)
- [7.2 Second Derivative Test](#72-second-derivative-test)
- [7.3 Constrained Optimization](#73-constrained-optimization)
- [7.4 Lagrange Multipliers](#74-lagrange-multipliers)
- [Expected Questions](#expected-questions)

---

## 7.1 Finding Critical Points

### Simple Explanation

**Critical points** are where a function might have:
- **Maximum** (highest point)
- **Minimum** (lowest point)
- **Saddle point** (neither max nor min)

### How to Find Critical Points

For a function f(x,y):

**Step 1**: Find partial derivatives
```
∂f/∂x = 0
∂f/∂y = 0
```

**Step 2**: Solve the system to find (x, y) values

**Step 3**: These are the critical points

### Example 1: Finding Critical Points

**Question**: Find critical points of f(x,y) = x² + y² - 2x - 4y + 5

**Solution**:

Step 1: Find partial derivatives
```
∂f/∂x = 2x - 2 = 0  →  x = 1
∂f/∂y = 2y - 4 = 0  →  y = 2
```

Step 2: Critical point
**(1, 2)** is the only critical point

Step 3: Check what type (we'll learn this next)
This turns out to be a **minimum** point.

---

## 7.2 Second Derivative Test

### The Test

For a critical point (a, b), calculate:

```
r = ∂²f/∂x² at (a,b)
s = ∂²f/∂x∂y at (a,b)
t = ∂²f/∂y² at (a,b)
```

Then check:

| Condition | Result |
|-----------|--------|
| rt - s² > 0 and r < 0 | **Maximum** |
| rt - s² > 0 and r > 0 | **Minimum** |
| rt - s² < 0 | **Saddle Point** |
| rt - s² = 0 | **Test Fails** (use other methods) |

### Simple Memory Trick

- **rt - s² > 0**: "Definite" (either max or min)
  - r < 0 → Maximum (think: negative = going down)
  - r > 0 → Minimum (think: positive = going up)
- **rt - s² < 0**: Saddle point (like a horse saddle)

### Example 2: Complete Solution (From Exam Paper)

**Question**: Find maxima and minima of f(x,y) = sin x + sin y + sin(x + y)

**Solution**:

**Step 1: Find critical points**
```
∂f/∂x = cos x + cos(x + y) = 0  ...(1)
∂f/∂y = cos y + cos(x + y) = 0  ...(2)
```

From (1) and (2):
```
cos x = cos y
```

This gives: **x = y** or **x = -y**

**Case 1: x = y**
From (1): cos x + cos(2x) = 0
Using identity: cos(2x) = 2cos²x - 1
```
cos x + 2cos²x - 1 = 0
2cos²x + cos x - 1 = 0
(2cos x - 1)(cos x + 1) = 0
```

So: cos x = 1/2 or cos x = -1
- cos x = 1/2 → x = ±π/3 + 2nπ
- cos x = -1 → x = π + 2nπ

**Case 2: x = -y**
Similar analysis...

**Step 2: Find second derivatives**
```
r = ∂²f/∂x² = -sin x - sin(x + y)
s = ∂²f/∂x∂y = -sin(x + y)
t = ∂²f/∂y² = -sin y - sin(x + y)
```

**Step 3: Apply test at each critical point**

For example, at x = y = π/3:
```
r = -sin(π/3) - sin(2π/3) = -√3/2 - √3/2 = -√3
s = -sin(2π/3) = -√3/2
t = -sin(π/3) - sin(2π/3) = -√3

rt - s² = (-√3)(-√3) - (-√3/2)² = 3 - 3/4 = 9/4 > 0
r < 0
```

**Result**: **Maximum** at (π/3, π/3)

Continue for other critical points...

---

## 7.3 Constrained Optimization

### Simple Explanation

Sometimes you need to find max/min of a function **subject to a constraint**.

**Example**: 
- Maximize volume of a box
- Subject to: surface area is fixed

### Method: Lagrange Multipliers

This is the standard method for constrained optimization.

---

## 7.4 Lagrange Multipliers

### The Method

To find max/min of f(x,y,z) subject to g(x,y,z) = 0:

**Step 1**: Form the function
```
L(x,y,z,λ) = f(x,y,z) - λ[g(x,y,z)]
```

**Step 2**: Set all partial derivatives = 0
```
∂L/∂x = 0
∂L/∂y = 0
∂L/∂z = 0
∂L/∂λ = 0  (this gives g = 0, the constraint)
```

**Step 3**: Solve the system

**Step 4**: Check which gives max/min

### Example 3: Optimization Problem (From Exam Paper)

**Question**: Find the volume of the largest rectangular parallelepiped that can be inscribed in the ellipsoid:
$\frac{x²}{a²} + \frac{y²}{b²} + \frac{z²}{c²} = 1$

**Solution**:

**Step 1: Set up the problem**

A rectangular parallelepiped with one vertex at (x, y, z) in first octant has:
- Dimensions: 2x, 2y, 2z
- Volume: V = (2x)(2y)(2z) = 8xyz

We want to **maximize V = 8xyz**

Subject to constraint: $\frac{x²}{a²} + \frac{y²}{b²} + \frac{z²}{c²} = 1$

**Step 2: Use Lagrange Multipliers**

Form:
```
L = 8xyz - λ(x²/a² + y²/b² + z²/c² - 1)
```

**Step 3: Find partial derivatives**
```
∂L/∂x = 8yz - 2λx/a² = 0  ...(1)
∂L/∂y = 8xz - 2λy/b² = 0  ...(2)
∂L/∂z = 8xy - 2λz/c² = 0  ...(3)
∂L/∂λ = -(x²/a² + y²/b² + z²/c² - 1) = 0  ...(4)
```

**Step 4: Solve the system**

From (1): λ = 4a²yz/x
From (2): λ = 4b²xz/y
From (3): λ = 4c²xy/z

Equating:
```
4a²yz/x = 4b²xz/y
a²y² = b²x²
y = (b/a)x
```

Similarly:
```
4a²yz/x = 4c²xy/z
a²z² = c²x²
z = (c/a)x
```

**Step 5: Use constraint**

Substitute into (4):
```
x²/a² + (b²x²/a²)/b² + (c²x²/a²)/c² = 1
x²/a² + x²/a² + x²/a² = 1
3x²/a² = 1
x = a/√3
```

Therefore:
```
y = b/√3
z = c/√3
```

**Step 6: Maximum Volume**
```
V_max = 8 × (a/√3) × (b/√3) × (c/√3)
      = 8abc/(3√3)
```

**Answer**: Maximum volume = $\frac{8abc}{3\sqrt{3}}$

---

## Expected Questions

### Short Answer Type (2 marks)

1. **What is a critical point?**
   - Point where partial derivatives are zero

2. **State second derivative test**
   - Conditions for max/min/saddle

3. **What is Lagrange multiplier method?**
   - Method for constrained optimization

### Medium Answer Type (7 marks)

1. **Find maxima and minima of f(x,y) = sin x + sin y + sin(x+y)**
   - Find critical points
   - Apply second derivative test

2. **Find critical points and classify them**
   - Calculate derivatives
   - Use test

3. **Optimization problem with constraint**
   - Set up Lagrange function
   - Solve system

### Long Answer Type (7 marks)

1. **Complete optimization problem**
   - Largest/smallest volume/area
   - Using Lagrange multipliers

2. **Multiple critical points analysis**
   - Find all points
   - Classify each

3. **Application problems**
   - Real-world optimization

---

## Important Formulas

1. **Critical Points**:
   ```
   ∂f/∂x = 0, ∂f/∂y = 0
   ```

2. **Second Derivative Test**:
   ```
   r = ∂²f/∂x²
   s = ∂²f/∂x∂y
   t = ∂²f/∂y²
   
   rt - s² > 0, r < 0 → Maximum
   rt - s² > 0, r > 0 → Minimum
   rt - s² < 0 → Saddle Point
   ```

3. **Lagrange Multipliers**:
   ```
   L = f - λg
   ∂L/∂x = 0, ∂L/∂y = 0, ∂L/∂z = 0, ∂L/∂λ = 0
   ```

---

## 7.5 Common Mistakes and How to Avoid Them

### Mistake 1: Not Finding All Critical Points

**Wrong**: Missing some solutions when solving ∂f/∂x = 0, ∂f/∂y = 0

**Correct**: Solve systematically, check all cases

**Tip**: Factor equations completely

### Mistake 2: Wrong Second Derivative Test

**Wrong**: Confusing the conditions (rt - s² > 0, r < 0 vs r > 0)

**Correct**: 
- rt - s² > 0, r < 0 → Maximum
- rt - s² > 0, r > 0 → Minimum
- rt - s² < 0 → Saddle point

**Tip**: Remember: negative r = maximum (going down), positive r = minimum (going up)

### Mistake 3: Sign Errors in Lagrange Multipliers

**Wrong**: Getting sign wrong in L = f - λg

**Correct**: L = f - λg (standard form)

**Tip**: The constraint should be g = 0

### Mistake 4: Not Checking All Solutions

**Wrong**: Only finding one solution from Lagrange system

**Correct**: Find all solutions, check which gives max/min

**Tip**: Substitute back to verify

### Mistake 5: Forgetting to Use Constraint

**Wrong**: Not using the constraint equation

**Correct**: Always use ∂L/∂λ = 0 to get constraint

**Tip**: The constraint is essential!

---

## 7.6 Practice Problems with Full Solutions

### Practice Problem 1

**Question**: Find critical points of f(x,y) = x³ + y³ - 3xy

**Solution**:

**First Derivatives**:
```
∂f/∂x = 3x² - 3y = 0  →  x² = y
∂f/∂y = 3y² - 3x = 0  →  y² = x
```

**Substitute**: x = y² into x² = y:
```
(y²)² = y
y⁴ = y
y(y³ - 1) = 0
y = 0 or y = 1
```

**Critical Points**:
- y = 0 → x = 0: (0, 0)
- y = 1 → x = 1: (1, 1)

**Second Derivatives**:
```
r = ∂²f/∂x² = 6x
s = ∂²f/∂x∂y = -3
t = ∂²f/∂y² = 6y
```

**At (0,0)**: r=0, s=-3, t=0 → rt - s² = 0 - 9 = -9 < 0 → Saddle point

**At (1,1)**: r=6, s=-3, t=6 → rt - s² = 36 - 9 = 27 > 0, r > 0 → Minimum

---

## Study Tips

1. **Practice finding partial derivatives** - essential skill
2. **Memorize second derivative test** - very important
3. **Understand Lagrange method** - step by step
4. **Practice optimization problems** - common in exams
5. **Work through all examples** carefully
6. **Always verify your critical points** - substitute back
7. **Check all cases** - don't miss solutions

---

**Previous Topic**: [Curve Tracing ←](./06-Curve-Tracing.md) | **Next Topic**: [Expected Questions →](./08-Expected-Questions.md)

