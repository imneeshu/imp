# 5. Vector Calculus - Complete Guide

## 📌 Table of Contents
- [5.1 Gradient (grad)](#51-gradient-grad)
- [5.2 Divergence (div)](#52-divergence-div)
- [5.3 Curl](#53-curl)
- [5.4 Irrotational Vector](#54-irrotational-vector)
- [5.5 Stokes' Theorem](#55-stokes-theorem)
- [5.6 Liouville's Theorem](#56-liouvilles-theorem)
- [Expected Questions](#expected-questions)

---

## 5.1 Gradient (grad)

### Simple Explanation

**Gradient** points in the direction of **steepest increase** of a function. It's like the "slope" but in multiple dimensions.

Think of it like this:
- In 2D: Gradient shows the direction of steepest uphill
- In 3D: Gradient is a vector pointing where the function increases fastest

### Formula

For a scalar function φ(x,y,z):
```
grad φ = ∇φ = (∂φ/∂x)î + (∂φ/∂y)ĵ + (∂φ/∂z)k̂
```

Where:
- ∇ (del/nabla) is the gradient operator
- î, ĵ, k̂ are unit vectors in x, y, z directions

### Properties

1. **Direction**: Points in direction of maximum increase
2. **Magnitude**: Rate of maximum increase
3. **Perpendicular**: To level surfaces (surfaces where φ = constant)

### Example 1: Finding Gradient

**Question**: Find grad φ where φ = x² + y² + z²

**Solution**:
```
∂φ/∂x = 2x
∂φ/∂y = 2y
∂φ/∂z = 2z

grad φ = 2x î + 2y ĵ + 2z k̂
       = 2(x î + y ĵ + z k̂)
       = 2r⃗
```

Where r⃗ = xî + yĵ + zk̂ is the position vector.

---

## 5.2 Divergence (div)

### Simple Explanation

**Divergence** measures how much a vector field "spreads out" or "converges" at a point.

Think of it like this:
- **Positive divergence**: Vector field is "spreading out" (like water flowing from a source)
- **Negative divergence**: Vector field is "converging" (like water going into a sink)
- **Zero divergence**: Vector field is "incompressible" (like water in steady flow)

### Formula

For a vector field F⃗ = Fₓî + Fᵧĵ + Fᵢk̂:
```
div F⃗ = ∇·F⃗ = ∂Fₓ/∂x + ∂Fᵧ/∂y + ∂Fᵢ/∂z
```

### Example 2: Finding Divergence

**Question**: Find div F⃗ where F⃗ = x²î + y²ĵ + z²k̂

**Solution**:
```
div F⃗ = ∂(x²)/∂x + ∂(y²)/∂y + ∂(z²)/∂z
       = 2x + 2y + 2z
       = 2(x + y + z)
```

### Example 3: Important Result (From Exam Paper)

**Question**: Show that div(grad rⁿ) = n(n+1)rⁿ⁻²
Where r = |r⃗| = √(x² + y² + z²)

**Solution**:

Step 1: Find grad rⁿ
```
r = √(x² + y² + z²)
rⁿ = (x² + y² + z²)^(n/2)

∂(rⁿ)/∂x = n rⁿ⁻¹ × (∂r/∂x)
         = n rⁿ⁻¹ × (x/r)
         = n rⁿ⁻² x

Similarly:
∂(rⁿ)/∂y = n rⁿ⁻² y
∂(rⁿ)/∂z = n rⁿ⁻² z

grad rⁿ = n rⁿ⁻² (x î + y ĵ + z k̂)
        = n rⁿ⁻² r⃗
```

Step 2: Find div(grad rⁿ)
```
div(grad rⁿ) = div[n rⁿ⁻² r⃗]
             = n div[rⁿ⁻² r⃗]
```

Now, r⃗ = xî + yĵ + zk̂, so rⁿ⁻² r⃗ = rⁿ⁻² x î + rⁿ⁻² y ĵ + rⁿ⁻² z k̂

```
div[rⁿ⁻² r⃗] = ∂(rⁿ⁻² x)/∂x + ∂(rⁿ⁻² y)/∂y + ∂(rⁿ⁻² z)/∂z
```

Let's calculate first term:
```
∂(rⁿ⁻² x)/∂x = (n-2)rⁿ⁻³ (x/r) × x + rⁿ⁻² × 1
             = (n-2)rⁿ⁻⁴ x² + rⁿ⁻²
```

Similarly:
```
∂(rⁿ⁻² y)/∂y = (n-2)rⁿ⁻⁴ y² + rⁿ⁻²
∂(rⁿ⁻² z)/∂z = (n-2)rⁿ⁻⁴ z² + rⁿ⁻²
```

Adding:
```
div[rⁿ⁻² r⃗] = (n-2)rⁿ⁻⁴ (x² + y² + z²) + 3rⁿ⁻²
             = (n-2)rⁿ⁻⁴ r² + 3rⁿ⁻²
             = (n-2)rⁿ⁻² + 3rⁿ⁻²
             = (n+1)rⁿ⁻²
```

Therefore:
```
div(grad rⁿ) = n × (n+1)rⁿ⁻²
             = n(n+1)rⁿ⁻²
```

**Proved!**

---

## 5.3 Curl

### Simple Explanation

**Curl** measures the "rotation" or "twist" of a vector field.

Think of it like this:
- **Non-zero curl**: Vector field has rotation (like a whirlpool)
- **Zero curl**: Vector field is "irrotational" (no rotation)

### Formula

For a vector field F⃗ = Fₓî + Fᵧĵ + Fᵢk̂:
```
curl F⃗ = ∇ × F⃗ = |î     ĵ     k̂    |
                  |∂/∂x  ∂/∂y  ∂/∂z |
                  |Fₓ    Fᵧ    Fᵢ   |

= î(∂Fᵢ/∂y - ∂Fᵧ/∂z) - ĵ(∂Fᵢ/∂x - ∂Fₓ/∂z) + k̂(∂Fᵧ/∂x - ∂Fₓ/∂y)
```

### Example 4: Finding Curl (From Exam Paper)

**Question**: Prove that curl r⃗ = 0
Where r⃗ = xî + yĵ + zk̂

**Solution**:

Step 1: Write curl r⃗
```
curl r⃗ = |î     ĵ     k̂    |
         |∂/∂x  ∂/∂y  ∂/∂z |
         |x     y     z    |
```

Step 2: Calculate
```
= î(∂z/∂y - ∂y/∂z) - ĵ(∂z/∂x - ∂x/∂z) + k̂(∂y/∂x - ∂x/∂y)
= î(0 - 0) - ĵ(0 - 0) + k̂(0 - 0)
= 0
```

**Proved!**

### Example 5: General Curl

**Question**: Find curl F⃗ where F⃗ = (x² + y²)î - 2xyĵ

**Solution**:

Step 1: Identify components
- Fₓ = x² + y²
- Fᵧ = -2xy
- Fᵢ = 0

Step 2: Calculate curl
```
curl F⃗ = |î     ĵ     k̂        |
         |∂/∂x  ∂/∂y  ∂/∂z     |
         |x²+y² -2xy  0        |

= î(∂(0)/∂y - ∂(-2xy)/∂z) - ĵ(∂(0)/∂x - ∂(x²+y²)/∂z) + k̂(∂(-2xy)/∂x - ∂(x²+y²)/∂y)
= î(0 - 0) - ĵ(0 - 0) + k̂(-2y - 2y)
= -4y k̂
```

**Answer**: curl F⃗ = -4y k̂

---

## 5.4 Irrotational Vector

### Definition

A vector field is **irrotational** if **curl = 0**.

### Important Property

If F⃗ = grad φ (i.e., F⃗ is a gradient field), then:
```
curl F⃗ = curl(grad φ) = 0
```

This is always true! **Gradient fields are always irrotational**.

### Example 6: Irrotational Vector (From Exam Paper)

**Question**: Show that f(r)r⃗ is irrotational
Where r⃗ = xî + yĵ + zk̂ and r = |r⃗|

**Solution**:

Step 1: Find curl[f(r)r⃗]

Using product rule for curl:
```
curl[f(r)r⃗] = f(r) curl(r⃗) + grad f(r) × r⃗
```

Step 2: We know curl(r⃗) = 0 (from Example 4)

Step 3: Find grad f(r)
```
grad f(r) = f'(r) × grad r
          = f'(r) × (r⃗/r)
          = (f'(r)/r) r⃗
```

Step 4: Calculate grad f(r) × r⃗
```
grad f(r) × r⃗ = [(f'(r)/r) r⃗] × r⃗
               = (f'(r)/r) (r⃗ × r⃗)
               = (f'(r)/r) × 0
               = 0
```

(Because r⃗ × r⃗ = 0 - any vector cross itself is zero)

Step 5: Therefore
```
curl[f(r)r⃗] = f(r) × 0 + 0 = 0
```

**Proved!** f(r)r⃗ is irrotational.

---

## 5.5 Stokes' Theorem

### Statement

**Stokes' Theorem** relates a **line integral** around a closed curve to a **surface integral** over a surface bounded by that curve.

```
∮_C F⃗ · dr⃗ = ∬_S (curl F⃗) · n̂ dS
```

Where:
- C is a closed curve
- S is any surface bounded by C
- n̂ is the unit normal to S

### Simple Explanation

The "circulation" around a closed curve equals the "total rotation" through any surface bounded by that curve.

### Example 7: Verify Stokes' Theorem (From Exam Paper)

**Question**: Verify Stokes' theorem for F⃗ = (x² + y²)î - 2xyĵ taken round the rectangle bounded by x = 0, x = a, y = 0, y = b.

**Solution**:

**Step 1: Calculate curl F⃗**

From Example 5, we found:
```
curl F⃗ = -4y k̂
```

**Step 2: Evaluate Surface Integral (Right Side)**

The rectangle is in xy-plane, so n̂ = k̂

```
∬_S (curl F⃗) · n̂ dS = ∬_S (-4y k̂) · k̂ dS
                     = ∬_S -4y dS
                     = ∫₀ᵃ ∫₀ᵇ -4y dy dx
                     = ∫₀ᵃ [-2y²]₀ᵇ dx
                     = ∫₀ᵃ -2b² dx
                     = -2ab²
```

**Step 3: Evaluate Line Integral (Left Side)**

We need to integrate around the rectangle boundary:

**Path 1**: From (0,0) to (a,0) along x-axis (y=0, dy=0)
```
∫ F⃗ · dr⃗ = ∫₀ᵃ (x² + 0²) dx - 2(0)(0) dy
          = ∫₀ᵃ x² dx
          = [x³/3]₀ᵃ
          = a³/3
```

**Path 2**: From (a,0) to (a,b) along x=a (dx=0)
```
∫ F⃗ · dr⃗ = ∫₀ᵇ (a² + y²)(0) - 2a y dy
          = ∫₀ᵇ -2ay dy
          = [-ay²]₀ᵇ
          = -ab²
```

**Path 3**: From (a,b) to (0,b) along y=b (dy=0)
```
∫ F⃗ · dr⃗ = ∫₀ᵃ (x² + b²) dx - 2xb(0)
          = ∫₀ᵃ (x² + b²) dx
          = [x³/3 + b²x]₀ᵃ
          = a³/3 + ab²
```

**Path 4**: From (0,b) to (0,0) along x=0 (dx=0)
```
∫ F⃗ · dr⃗ = ∫₀ᵇ (0 + y²)(0) - 2(0)y dy
          = 0
```

**Total Line Integral**:
```
= a³/3 + (-ab²) + (a³/3 + ab²) + 0
= 2a³/3
```

Wait, this doesn't match! Let me recalculate...

Actually, for Path 3, we're going from (a,b) to (0,b), so x goes from a to 0:
```
∫ F⃗ · dr⃗ = ∫ₐ⁰ (x² + b²) dx
          = [x³/3 + b²x]ₐ⁰
          = 0 - (a³/3 + ab²)
          = -a³/3 - ab²
```

And Path 4, from (0,b) to (0,0), y goes from b to 0:
```
∫ F⃗ · dr⃗ = ∫ᵇ⁰ -2(0)y dy = 0
```

**Recalculating Total**:
```
= a³/3 + (-ab²) + (-a³/3 - ab²) + 0
= -2ab²
```

**Step 4: Compare**

- Surface integral: -2ab² ✓
- Line integral: -2ab² ✓

**Stokes' theorem verified!**

---

## 5.6 Liouville's Theorem

### Statement

If f(z) is an **entire function** (analytic everywhere) and **bounded** (|f(z)| ≤ M for all z), then f(z) is **constant**.

### Simple Explanation

A function that:
- Is defined everywhere (entire)
- Doesn't grow too fast (bounded)

Must be constant. It can't vary if it's bounded everywhere.

### Key Points

1. **Entire function**: Analytic (differentiable) at every point in complex plane
2. **Bounded**: There exists M such that |f(z)| ≤ M for all z
3. **Conclusion**: f(z) = constant

### Application

Used in complex analysis to prove that certain functions must be constant.

---

## Expected Questions

### Short Answer Type (2 marks)

1. **Prove that curl r⃗ = 0**
   - Calculate curl of position vector

2. **What is divergence?**
   - Measure of how vector field spreads out

3. **State Stokes' theorem**
   - Statement of the theorem

4. **State Liouville's theorem**
   - Statement

### Medium Answer Type (7 marks)

1. **Show that div(grad rⁿ) = n(n+1)rⁿ⁻²**
   - Step by step calculation

2. **Show that f(r)r⃗ is irrotational**
   - Use curl properties

3. **Find curl of given vector field**
   - Calculate using determinant

### Long Answer Type (7 marks)

1. **Verify Stokes' theorem for given vector field**
   - Calculate both sides
   - Show they're equal

2. **Prove various vector identities**
   - Using definitions

---

## Important Formulas

1. **Gradient**:
   ```
   grad φ = ∇φ = (∂φ/∂x)î + (∂φ/∂y)ĵ + (∂φ/∂z)k̂
   ```

2. **Divergence**:
   ```
   div F⃗ = ∇·F⃗ = ∂Fₓ/∂x + ∂Fᵧ/∂y + ∂Fᵢ/∂z
   ```

3. **Curl**:
   ```
   curl F⃗ = ∇ × F⃗ = |î     ĵ     k̂    |
                    |∂/∂x  ∂/∂y  ∂/∂z |
                    |Fₓ    Fᵧ    Fᵢ   |
   ```

4. **Important Results**:
   - curl r⃗ = 0
   - div(grad rⁿ) = n(n+1)rⁿ⁻²
   - curl(grad φ) = 0 (always)
   - div(curl F⃗) = 0 (always)

5. **Stokes' Theorem**:
   ```
   ∮_C F⃗ · dr⃗ = ∬_S (curl F⃗) · n̂ dS
   ```

---

## 5.7 Common Mistakes and How to Avoid Them

### Mistake 1: Wrong Order in Cross Product

**Wrong**: Calculating curl with wrong determinant expansion

**Correct**: Always use the standard determinant formula:
```
curl F⃗ = î(∂Fᵢ/∂y - ∂Fᵧ/∂z) - ĵ(∂Fᵢ/∂x - ∂Fₓ/∂z) + k̂(∂Fᵧ/∂x - ∂Fₓ/∂y)
```

**Tip**: Note the minus sign before the ĵ term!

### Mistake 2: Forgetting Chain Rule in grad rⁿ

**Wrong**: Writing grad rⁿ = n rⁿ⁻¹ directly

**Correct**: grad rⁿ = n rⁿ⁻² r⃗ (need to find grad r first)

**Tip**: Remember r = √(x² + y² + z²), so ∂r/∂x = x/r

### Mistake 3: Sign Errors in Stokes' Theorem

**Wrong**: Wrong direction when integrating around closed curve

**Correct**: Always go counterclockwise (right-hand rule)

**Tip**: Check that your normal vector and curve direction are consistent

### Mistake 4: Confusing div and curl

**Wrong**: Using divergence formula for curl

**Correct**: 
- div = dot product (scalar result)
- curl = cross product (vector result)

**Tip**: div uses · (dot), curl uses × (cross)

### Mistake 5: Not Simplifying Results

**Wrong**: Leaving answers in complicated form

**Correct**: Always simplify using r² = x² + y² + z² when possible

**Tip**: Look for opportunities to factor and simplify

---

## 5.8 Practice Problems with Full Solutions

### Practice Problem 1

**Question**: Find grad φ where φ = x²y + y²z + z²x

**Solution**:
```
∂φ/∂x = 2xy + z²
∂φ/∂y = x² + 2yz
∂φ/∂z = y² + 2zx

grad φ = (2xy + z²)î + (x² + 2yz)ĵ + (y² + 2zx)k̂
```

### Practice Problem 2

**Question**: Find div F⃗ where F⃗ = (x² + yz)î + (y² + zx)ĵ + (z² + xy)k̂

**Solution**:
```
div F⃗ = ∂(x² + yz)/∂x + ∂(y² + zx)/∂y + ∂(z² + xy)/∂z
       = 2x + 2y + 2z
       = 2(x + y + z)
```

---

## Study Tips

1. **Memorize the formulas** for grad, div, curl
2. **Practice calculating** each one regularly
3. **Understand the physical meaning** of each operation
4. **Learn important results** like curl r⃗ = 0, div(grad rⁿ) = n(n+1)rⁿ⁻²
5. **Practice Stokes' theorem** verification problems
6. **Always check your work** by verifying identities
7. **Work through examples** step by step

---

**Previous Topic**: [Multiple Integrals ←](./04-Multiple-Integrals.md) | **Next Topic**: [Curve Tracing →](./06-Curve-Tracing.md)

