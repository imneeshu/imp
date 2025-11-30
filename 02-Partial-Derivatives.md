# 2. Partial Derivatives - Complete Comprehensive Guide

## 📌 Table of Contents
- [2.1 Introduction to Partial Derivatives](#21-introduction-to-partial-derivatives)
- [2.2 Finding Partial Derivatives - Complete Method](#22-finding-partial-derivatives---complete-method)
- [2.3 Total Derivative vs Partial Derivative - Detailed Comparison](#23-total-derivative-vs-partial-derivative---detailed-comparison)
- [2.4 Euler's Theorem - Complete Guide](#24-eulers-theorem---complete-guide)
- [2.5 Higher Order Partial Derivatives](#25-higher-order-partial-derivatives)
- [2.6 Chain Rule for Partial Derivatives](#26-chain-rule-for-partial-derivatives)
- [2.7 Applications and Real-World Examples](#27-applications-and-real-world-examples)
- [2.8 Common Mistakes and How to Avoid Them](#28-common-mistakes-and-how-to-avoid-them)
- [2.9 Practice Problems with Full Solutions](#29-practice-problems-with-full-solutions)
- [2.10 Expected Questions](#210-expected-questions)

---

## 2.1 Introduction to Partial Derivatives

### What is a Partial Derivative? (Complete Explanation)

**Simple Definition**: When you have a function with **multiple variables** (like f(x,y) or f(x,y,z)), a **partial derivative** tells you how the function changes when you change **ONE variable** while keeping **all other variables constant**.

**Real-World Analogy**:
Imagine you're in a room with a temperature that depends on both your position (x,y) and time (t). 
- The partial derivative with respect to x tells you: "If I move east, how does temperature change (assuming I stay at the same y and same time)?"
- The partial derivative with respect to t tells you: "If time passes, how does temperature change (assuming I don't move)?"

**Mathematical Definition**:
For a function f(x,y), the partial derivative with respect to x is:
```
∂f/∂x = lim(h→0) [f(x+h, y) - f(x,y)]/h
```

This is like a regular derivative, but we only let x change, keeping y fixed.

### Why Do We Need Partial Derivatives?

1. **Multivariable Functions**: Most real-world functions depend on multiple variables
2. **Optimization**: Finding maximum/minimum of functions with multiple variables
3. **Physics**: Describing how quantities change in space and time
4. **Engineering**: Analyzing systems with multiple inputs

### Notation

- $\frac{\partial f}{\partial x}$ = partial derivative with respect to x (treat y as constant)
- $\frac{\partial f}{\partial y}$ = partial derivative with respect to y (treat x as constant)
- $f_x$ = alternative notation for $\frac{\partial f}{\partial x}$
- $f_y$ = alternative notation for $\frac{\partial f}{\partial y}$
- $\frac{\partial^2 f}{\partial x^2}$ = second partial derivative with respect to x
- $\frac{\partial^2 f}{\partial x \partial y}$ = mixed partial derivative (differentiate with respect to y, then x)

---

## 2.2 Finding Partial Derivatives - Complete Method

### Step-by-Step Method

**Step 1**: Identify which variable you're differentiating with respect to

**Step 2**: **Treat all other variables as constants** (this is the key!)

**Step 3**: Use normal differentiation rules (power rule, product rule, quotient rule, chain rule)

**Step 4**: Simplify the result

### Example 1: Basic Partial Derivatives - Complete Solution

**Question**: Find $\frac{\partial f}{\partial x}$ and $\frac{\partial f}{\partial y}$ for f(x,y) = x²y + 3xy²

**Complete Solution**:

#### Finding ∂f/∂x (treat y as constant):

**Step 1**: Identify terms
```
f(x,y) = x²y + 3xy²
```

**Step 2**: Treat y as constant
- In x²y: y is constant, so derivative of x²y = 2x × y = 2xy
- In 3xy²: y² is constant, so derivative of 3xy² = 3 × 1 × y² = 3y²

**Step 3**: Combine
```
∂f/∂x = 2xy + 3y²
```

**Verification**: Think of it as: f(x,y) = y·x² + 3y²·x, so derivative with respect to x is 2yx + 3y²

#### Finding ∂f/∂y (treat x as constant):

**Step 1**: Identify terms
```
f(x,y) = x²y + 3xy²
```

**Step 2**: Treat x as constant
- In x²y: x² is constant, so derivative of x²y = x² × 1 = x²
- In 3xy²: 3x is constant, so derivative of 3xy² = 3x × 2y = 6xy

**Step 3**: Combine
```
∂f/∂y = x² + 6xy
```

**Final Answer**:
- $\frac{\partial f}{\partial x} = 2xy + 3y²$
- $\frac{\partial f}{\partial y} = x² + 6xy$

### Example 2: Using Quotient Rule

**Question**: Find $\frac{\partial u}{\partial x}$ and $\frac{\partial u}{\partial y}$ for u = $\frac{xy}{x² + y²}$

**Complete Solution**:

#### Finding ∂u/∂x:

**Using Quotient Rule**: $\frac{d}{dx}\left(\frac{f}{g}\right) = \frac{f'g - fg'}{g²}$

Here: f = xy, g = x² + y²

**Step 1**: Find derivatives (treating y as constant)
- f' = $\frac{\partial}{\partial x}(xy) = y$ (since y is constant)
- g' = $\frac{\partial}{\partial x}(x² + y²) = 2x$ (y² is constant)

**Step 2**: Apply quotient rule
```
∂u/∂x = [y(x² + y²) - xy(2x)]/(x² + y²)²
      = [yx² + y³ - 2x²y]/(x² + y²)²
      = [y³ - x²y]/(x² + y²)²
      = y(y² - x²)/(x² + y²)²
```

#### Finding ∂u/∂y:

**Step 1**: Find derivatives (treating x as constant)
- f' = $\frac{\partial}{\partial y}(xy) = x$ (since x is constant)
- g' = $\frac{\partial}{\partial y}(x² + y²) = 2y$ (x² is constant)

**Step 2**: Apply quotient rule
```
∂u/∂y = [x(x² + y²) - xy(2y)]/(x² + y²)²
      = [x³ + xy² - 2xy²]/(x² + y²)²
      = [x³ - xy²]/(x² + y²)²
      = x(x² - y²)/(x² + y²)²
```

**Final Answer**:
- $\frac{\partial u}{\partial x} = \frac{y(y² - x²)}{(x² + y²)²}$
- $\frac{\partial u}{\partial y} = \frac{x(x² - y²)}{(x² + y²)²}$

### Example 3: From Your Exam Paper - Complete Detailed Solution

**Question**: If u = $\frac{x² + y²}{x + y}$, find the value of $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y}$

**Complete Solution**:

#### Method 1: Direct Calculation (Step by Step)

**Step 1: Find $\frac{\partial u}{\partial x}$**

Using quotient rule where f = x² + y², g = x + y:

**Treating y as constant**:
- f' = $\frac{\partial}{\partial x}(x² + y²) = 2x$
- g' = $\frac{\partial}{\partial x}(x + y) = 1$

```
∂u/∂x = [(2x)(x+y) - (x²+y²)(1)]/(x+y)²
      = [2x² + 2xy - x² - y²]/(x+y)²
      = [x² + 2xy - y²]/(x+y)²
```

**Step 2: Find $\frac{\partial u}{\partial y}$**

**Treating x as constant**:
- f' = $\frac{\partial}{\partial y}(x² + y²) = 2y$
- g' = $\frac{\partial}{\partial y}(x + y) = 1$

```
∂u/∂y = [(2y)(x+y) - (x²+y²)(1)]/(x+y)²
      = [2xy + 2y² - x² - y²]/(x+y)²
      = [2xy + y² - x²]/(x+y)²
```

**Step 3: Calculate $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y}$**

```
= x[x² + 2xy - y²]/(x+y)² + y[2xy + y² - x²]/(x+y)²
= [x³ + 2x²y - xy² + 2xy² + y³ - x²y]/(x+y)²
= [x³ + x²y + xy² + y³]/(x+y)²
```

**Step 4: Factor the numerator**

Notice: x³ + x²y + xy² + y³ = x²(x+y) + y²(x+y) = (x+y)(x² + y²)

```
= (x+y)(x² + y²)/(x+y)²
= (x² + y²)/(x + y)
= u
```

**Answer**: $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y} = u = \frac{x² + y²}{x + y}$

#### Method 2: Using Euler's Theorem (Much Easier!)

**Step 1: Check if u is homogeneous**

Replace x → tx, y → ty:
```
u(tx, ty) = [(tx)² + (ty)²]/[(tx) + (ty)]
          = [t²x² + t²y²]/[t(x + y)]
          = t²(x² + y²)/[t(x + y)]
          = t × [(x² + y²)/(x + y)]
          = t¹ × u(x,y)
```

So u is **homogeneous of degree 1**.

**Step 2: Apply Euler's Theorem**

For a function homogeneous of degree n:
```
x(∂u/∂x) + y(∂u/∂y) = n × u
```

Since n = 1:
```
x(∂u/∂x) + y(∂u/∂y) = 1 × u = u
```

**Answer**: $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y} = u$

**Much simpler!** This is why Euler's theorem is so useful.

---

## 2.3 Total Derivative vs Partial Derivative - Detailed Comparison

### Understanding the Fundamental Difference

**Partial Derivative**:
- Only ONE variable changes
- All other variables are held CONSTANT
- Shows "local" change in one direction

**Total Derivative**:
- ALL variables can change
- Considers how variables depend on each other
- Shows "total" change considering all dependencies

### Visual Analogy

Imagine you're walking on a hill:
- **Partial derivative**: "If I only move east (x changes), how does height change?" (y stays same)
- **Total derivative**: "If I walk along a path where both x and y change, how does height change?"

### Formula for Total Derivative

**For 2 variables**: If u = f(x,y) and y = g(x), then:
```
du/dx = (∂u/∂x) + (∂u/∂y)(dy/dx)
```

**General Case**: If u = f(x₁, x₂, ..., xₙ) and each xᵢ = gᵢ(t), then:
```
du/dt = (∂u/∂x₁)(dx₁/dt) + (∂u/∂x₂)(dx₂/dt) + ... + (∂u/∂xₙ)(dxₙ/dt)
```

This is called the **chain rule** for total derivatives.

### Example 4: Total vs Partial - Complete Comparison

**Question**: If u = x² + y² and y = x², find:
(a) $\frac{\partial u}{\partial x}$ (partial derivative)
(b) $\frac{du}{dx}$ (total derivative)

**Complete Solution**:

#### (a) Partial Derivative

**Step 1**: Treat y as constant
```
u = x² + y²
```

**Step 2**: Differentiate with respect to x (y is constant)
```
∂u/∂x = 2x + 0 = 2x
```

**Note**: We ignore that y = x². We treat y as if it's just a constant number.

**Answer (a)**: $\frac{\partial u}{\partial x} = 2x$

#### (b) Total Derivative

**Method 1: Using the Formula**

**Step 1**: Find partial derivatives
```
∂u/∂x = 2x
∂u/∂y = 2y
```

**Step 2**: Find dy/dx (since y = x²)
```
dy/dx = 2x
```

**Step 3**: Apply total derivative formula
```
du/dx = (∂u/∂x) + (∂u/∂y)(dy/dx)
      = 2x + (2y)(2x)
      = 2x + 4xy
```

**Step 4**: Substitute y = x²
```
du/dx = 2x + 4x(x²)
      = 2x + 4x³
```

**Method 2: Direct Substitution**

Since y = x², substitute directly:
```
u = x² + (x²)² = x² + x⁴
```

Now differentiate:
```
du/dx = 2x + 4x³
```

**Answer (b)**: $\frac{du}{dx} = 2x + 4x³$

#### Comparison

- **Partial**: $\frac{\partial u}{\partial x} = 2x$ (ignores y = x² relationship)
- **Total**: $\frac{du}{dx} = 2x + 4x³$ (considers y = x² relationship)

The total derivative is larger because it accounts for how y changes with x.

---

## 2.4 Euler's Theorem - Complete Guide

### What is a Homogeneous Function?

**Definition**: A function f(x,y) is **homogeneous of degree n** if:
```
f(tx, ty) = tⁿ f(x,y)
```
for all t > 0.

**Simple Explanation**: If you multiply all variables by t, the function value gets multiplied by tⁿ.

### Examples of Homogeneous Functions

**Example 1**: f(x,y) = x² + y²
```
f(tx, ty) = (tx)² + (ty)² = t²x² + t²y² = t²(x² + y²) = t²f(x,y)
```
So f is homogeneous of **degree 2**.

**Example 2**: f(x,y) = $\frac{x² + y²}{x + y}$
```
f(tx, ty) = [(tx)² + (ty)²]/[(tx) + (ty)]
          = [t²(x² + y²)]/[t(x + y)]
          = t × [(x² + y²)/(x + y)]
          = t¹ × f(x,y)
```
So f is homogeneous of **degree 1**.

**Example 3**: f(x,y) = $\frac{x}{y}$
```
f(tx, ty) = (tx)/(ty) = x/y = t⁰ × f(x,y)
```
So f is homogeneous of **degree 0**.

### How to Check if Function is Homogeneous - Step by Step

**Step 1**: Replace x → tx and y → ty in the function

**Step 2**: Factor out powers of t

**Step 3**: If you can write it as tⁿ × original function, it's homogeneous of degree n

### Euler's Theorem - Statement and Proof

**Theorem**: If u = f(x,y) is a homogeneous function of degree n, then:
```
x(∂u/∂x) + y(∂u/∂y) = nu
```

**Proof Outline**:

Since f(tx, ty) = tⁿ f(x,y), differentiate both sides with respect to t:

Left side (using chain rule):
```
∂/∂t[f(tx, ty)] = (∂f/∂(tx)) × x + (∂f/∂(ty)) × y
                = (1/t)(∂f/∂x) × x + (1/t)(∂f/∂y) × y
                = (1/t)[x(∂f/∂x) + y(∂f/∂y)]
```

Right side:
```
∂/∂t[tⁿ f(x,y)] = ntⁿ⁻¹ f(x,y)
```

Setting t = 1 and equating:
```
x(∂f/∂x) + y(∂f/∂y) = n f(x,y)
```

**Proved!**

### Example 5: Applying Euler's Theorem

**Question**: If u = $\frac{x² + y²}{x + y}$, prove that $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y} = u$

**Complete Solution**:

**Step 1: Verify Homogeneity**

Replace x → tx, y → ty:
```
u(tx, ty) = [(tx)² + (ty)²]/[(tx) + (ty)]
          = [t²(x² + y²)]/[t(x + y)]
          = t × [(x² + y²)/(x + y)]
          = t¹ × u(x,y)
```

So u is homogeneous of **degree 1**.

**Step 2: Apply Euler's Theorem**

For degree 1:
```
x(∂u/∂x) + y(∂u/∂y) = 1 × u = u
```

**Proved!**

### Example 6: General Case with 3 Variables

**Question**: If u = $\frac{x³ + y³ + z³}{xyz}$ is homogeneous, find $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y} + z\frac{\partial u}{\partial z}$

**Solution**:

**Step 1: Find Degree**

```
u(tx, ty, tz) = [(tx)³ + (ty)³ + (tz)³]/[(tx)(ty)(tz)]
              = [t³(x³ + y³ + z³)]/[t³xyz]
              = (x³ + y³ + z³)/xyz
              = t⁰ × u(x,y,z)
```

So u is homogeneous of **degree 0**.

**Step 2: Apply Euler's Theorem (3 variables)**

For 3 variables, Euler's theorem is:
```
x(∂u/∂x) + y(∂u/∂y) + z(∂u/∂z) = n × u
```

Since n = 0:
```
x(∂u/∂x) + y(∂u/∂y) + z(∂u/∂z) = 0 × u = 0
```

**Answer**: The expression equals **0**.

---

## 2.5 Higher Order Partial Derivatives

### Second Order Partial Derivatives

For a function f(x,y), we can take partial derivatives of partial derivatives:

1. **$\frac{\partial² f}{\partial x²}$** = differentiate twice with respect to x
2. **$\frac{\partial² f}{\partial y²}$** = differentiate twice with respect to y
3. **$\frac{\partial² f}{\partial x \partial y}$** = differentiate with respect to y, then x
4. **$\frac{\partial² f}{\partial y \partial x}$** = differentiate with respect to x, then y

### Important Theorem: Mixed Partial Derivatives

**Theorem**: If f and its partial derivatives are continuous, then:
```
∂²f/∂x∂y = ∂²f/∂y∂x
```

The order of differentiation doesn't matter!

### Example 7: Higher Order Derivatives

**Question**: Find all second order partial derivatives of f(x,y) = x³y + xy³

**Complete Solution**:

**Step 1: Find first order partials**
```
∂f/∂x = 3x²y + y³
∂f/∂y = x³ + 3xy²
```

**Step 2: Find second order partials**

**∂²f/∂x²** (differentiate ∂f/∂x with respect to x):
```
∂²f/∂x² = ∂/∂x(3x²y + y³) = 6xy
```

**∂²f/∂y²** (differentiate ∂f/∂y with respect to y):
```
∂²f/∂y² = ∂/∂y(x³ + 3xy²) = 6xy
```

**∂²f/∂x∂y** (differentiate ∂f/∂y with respect to x):
```
∂²f/∂x∂y = ∂/∂x(x³ + 3xy²) = 3x² + 3y²
```

**∂²f/∂y∂x** (differentiate ∂f/∂x with respect to y):
```
∂²f/∂y∂x = ∂/∂y(3x²y + y³) = 3x² + 3y²
```

**Verification**: ∂²f/∂x∂y = ∂²f/∂y∂x = 3x² + 3y² ✓

### Example 8: Important Result from Exam Paper

**Question**: If u = f(r) where r² = x² + y², prove that:
$\frac{\partial² u}{\partial x²} + \frac{\partial² u}{\partial y²} = f''(r) + \frac{1}{r}f'(r)$

**Complete Step-by-Step Proof**:

**Step 1: Find ∂r/∂x and ∂r/∂y**

From r² = x² + y², differentiate implicitly:
```
2r(∂r/∂x) = 2x
∂r/∂x = x/r
```

Similarly:
```
∂r/∂y = y/r
```

**Step 2: Find ∂u/∂x**

Since u = f(r):
```
∂u/∂x = f'(r) × (∂r/∂x) = f'(r) × (x/r)
```

**Step 3: Find ∂²u/∂x²**

This requires the product rule:
```
∂²u/∂x² = ∂/∂x[f'(r) × (x/r)]
```

Using product rule: (uv)' = u'v + uv'
- u = f'(r), v = x/r
- u' = f''(r) × (∂r/∂x) = f''(r) × (x/r)
- v' = ∂/∂x(x/r) = 1/r - x(∂r/∂x)/r² = 1/r - x²/r³ = (r² - x²)/r³ = y²/r³

So:
```
∂²u/∂x² = f''(r)(x/r)(x/r) + f'(r)(y²/r³)
        = f''(r)(x²/r²) + f'(r)(y²/r³)
```

**Step 4: Find ∂²u/∂y² (Similar Process)**

```
∂u/∂y = f'(r) × (y/r)

∂²u/∂y² = f''(r)(y/r)(y/r) + f'(r)(x²/r³)
        = f''(r)(y²/r²) + f'(r)(x²/r³)
```

**Step 5: Add Both**

```
∂²u/∂x² + ∂²u/∂y² = f''(r)(x²/r²) + f'(r)(y²/r³) + f''(r)(y²/r²) + f'(r)(x²/r³)
                  = f''(r)[(x² + y²)/r²] + f'(r)[(x² + y²)/r³]
                  = f''(r)(r²/r²) + f'(r)(r²/r³)
                  = f''(r) + f'(r)/r
```

**Proved!**

---

## 2.6 Chain Rule for Partial Derivatives

### Chain Rule - Statement

If u = f(x,y) and x = g(t), y = h(t), then:
```
du/dt = (∂u/∂x)(dx/dt) + (∂u/∂y)(dy/dt)
```

### Example 9: Chain Rule Application

**Question**: If u = x²y, x = t², y = t³, find du/dt

**Solution**:

**Method 1: Using Chain Rule**

```
∂u/∂x = 2xy
∂u/∂y = x²
dx/dt = 2t
dy/dt = 3t²

du/dt = (2xy)(2t) + (x²)(3t²)
      = 4xyt + 3x²t²
      = 4(t²)(t³)t + 3(t²)²t²
      = 4t⁶ + 3t⁶
      = 7t⁶
```

**Method 2: Direct Substitution**

```
u = x²y = (t²)²(t³) = t⁴ × t³ = t⁷
du/dt = 7t⁶
```

Both methods give the same answer! ✓

---

## 2.7 Applications and Real-World Examples

### Application 1: Optimization

Partial derivatives are used to find maximum/minimum of functions with multiple variables.

### Application 2: Physics - Heat Equation

The heat equation uses partial derivatives:
```
∂u/∂t = k(∂²u/∂x² + ∂²u/∂y²)
```

### Application 3: Economics - Marginal Analysis

In economics, partial derivatives represent marginal rates (e.g., marginal cost, marginal utility).

---

## 2.8 Common Mistakes and How to Avoid Them

### Mistake 1: Not Treating Other Variables as Constants

**Wrong**: When finding ∂f/∂x for f(x,y) = x²y, writing: ∂f/∂x = 2x (forgetting y)

**Correct**: ∂f/∂x = 2xy (y is constant, so it stays)

**Tip**: Always ask: "What am I treating as constant?"

### Mistake 2: Confusing Partial and Total Derivatives

**Wrong**: Using partial derivative when you need total derivative

**Correct**: Use total derivative when variables depend on each other

**Tip**: Check if there's a relationship between variables (like y = g(x))

### Mistake 3: Forgetting Chain Rule

**Wrong**: When u = f(x,y) and x = g(t), writing du/dt = ∂u/∂x only

**Correct**: du/dt = (∂u/∂x)(dx/dt) + (∂u/∂y)(dy/dt)

**Tip**: Remember the chain rule formula!

### Mistake 4: Sign Errors in Quotient Rule

**Common Error**: Getting the sign wrong in (f'g - fg')

**Tip**: Memorize: "derivative of top times bottom MINUS top times derivative of bottom"

### Mistake 5: Not Checking Homogeneity Before Using Euler's Theorem

**Wrong**: Using Euler's theorem without checking if function is homogeneous

**Correct**: Always verify homogeneity first

**Tip**: Test with f(tx, ty) = tⁿ f(x,y)

---

## 2.9 Practice Problems with Full Solutions

### Practice Problem 1

**Question**: Find all first and second order partial derivatives of f(x,y) = e^(xy)

**Solution**:

**First Order**:
```
∂f/∂x = e^(xy) × y = ye^(xy)
∂f/∂y = e^(xy) × x = xe^(xy)
```

**Second Order**:
```
∂²f/∂x² = ∂/∂x(ye^(xy)) = y × ye^(xy) = y²e^(xy)
∂²f/∂y² = ∂/∂y(xe^(xy)) = x × xe^(xy) = x²e^(xy)
∂²f/∂x∂y = ∂/∂x(xe^(xy)) = e^(xy) + x × ye^(xy) = e^(xy)(1 + xy)
∂²f/∂y∂x = ∂/∂y(ye^(xy)) = e^(xy) + y × xe^(xy) = e^(xy)(1 + xy)
```

### Practice Problem 2

**Question**: If u = x² + y² + z² and x = r sin θ cos φ, y = r sin θ sin φ, z = r cos θ, find ∂u/∂r

**Solution**:

Using chain rule:
```
∂u/∂r = (∂u/∂x)(∂x/∂r) + (∂u/∂y)(∂y/∂r) + (∂u/∂z)(∂z/∂r)
      = (2x)(sin θ cos φ) + (2y)(sin θ sin φ) + (2z)(cos θ)
      = 2r sin²θ cos²φ + 2r sin²θ sin²φ + 2r cos²θ
      = 2r(sin²θ(cos²φ + sin²φ) + cos²θ)
      = 2r(sin²θ + cos²θ)
      = 2r
```

---

## 2.10 Expected Questions

### Short Answer Type (2 marks)

1. **What is the difference between total and partial derivatives?**
2. **If u = f(x,y) is homogeneous of degree n, what is $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y}$?**
3. **Find $\frac{\partial}{\partial x}(x²y + xy²)$**

### Medium Answer Type (7 marks)

1. **If u = $\frac{x² + y²}{x + y}$, find $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y}$**
2. **Find nth derivative of tan⁻¹(x/a)**
3. **If u = f(r) where r² = x² + y², prove that $\frac{\partial² u}{\partial x²} + \frac{\partial² u}{\partial y²} = f''(r) + \frac{1}{r}f'(r)$**

### Long Answer Type (7 marks)

1. **Complete proof of Euler's theorem**
2. **Higher order partial derivatives with applications**
3. **Chain rule for partial derivatives**

---

## Important Formulas Summary

1. **Partial Derivative**: $\frac{\partial f}{\partial x}$ (treat other variables as constants)

2. **Total Derivative**: $\frac{du}{dx} = \frac{\partial u}{\partial x} + \frac{\partial u}{\partial y}\frac{dy}{dx}$

3. **Euler's Theorem**: If u is homogeneous of degree n:
   ```
   x(∂u/∂x) + y(∂u/∂y) = nu
   ```

4. **For 3 variables**: 
   ```
   x(∂u/∂x) + y(∂u/∂y) + z(∂u/∂z) = nu
   ```

5. **Mixed Partials**: $\frac{\partial² f}{\partial x \partial y} = \frac{\partial² f}{\partial y \partial x}$ (if continuous)

6. **Chain Rule**: $\frac{du}{dt} = \frac{\partial u}{\partial x}\frac{dx}{dt} + \frac{\partial u}{\partial y}\frac{dy}{dt}$

---

## Study Tips

1. **Practice finding partial derivatives** of various functions regularly
2. **Memorize Euler's theorem** - it saves a lot of calculation!
3. **Understand the difference** between partial and total derivatives thoroughly
4. **Practice chain rule** problems - very common
5. **Work through all examples** step by step
6. **Always verify** your answers when possible
7. **Practice higher order derivatives** - they appear frequently

---

**Previous Topic**: [Matrices ←](./01-Matrices.md) | **Next Topic**: [Jacobians →](./03-Jacobians.md)
