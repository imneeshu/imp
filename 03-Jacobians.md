# 3. Jacobians - Complete Comprehensive Guide

## 📌 Table of Contents
- [3.1 Introduction to Jacobians](#31-introduction-to-jacobians)
- [3.2 Finding Jacobians - Complete Method](#32-finding-jacobians---complete-method)
- [3.3 Applications of Jacobians - Detailed](#33-applications-of-jacobians---detailed)
- [3.4 Functional Dependence - Complete Guide](#34-functional-dependence---complete-guide)
- [3.5 Common Coordinate Transformations](#35-common-coordinate-transformations)
- [3.6 Common Mistakes and How to Avoid Them](#36-common-mistakes-and-how-to-avoid-them)
- [3.7 Practice Problems with Full Solutions](#37-practice-problems-with-full-solutions)
- [3.8 Expected Questions](#38-expected-questions)

---

## 3.1 Introduction to Jacobians

### What is a Jacobian? (Complete Explanation)

**Simple Definition**: A **Jacobian** is a determinant that measures how much area or volume changes when you transform from one coordinate system to another.

**Real-World Analogy**:
Imagine you have a map. When you change from one map projection to another, distances and areas change. The Jacobian tells you by how much they change.

**Mathematical Definition**:
For a transformation from (x,y) to (u,v) where:
- u = f₁(x,y)
- v = f₂(x,y)

The Jacobian is:
```
J = ∂(u,v)/∂(x,y) = |∂u/∂x  ∂u/∂y|
                    |∂v/∂x  ∂v/∂y|
```

### Why Do We Need Jacobians?

1. **Change of Variables in Integration**: Essential for evaluating integrals in different coordinate systems
2. **Functional Dependence**: Determines if functions are related
3. **Area/Volume Calculations**: Converts between coordinate systems
4. **Physics Applications**: Used in transformations (e.g., Cartesian to polar, spherical)

### Notation

- **∂(u,v)/∂(x,y)** = Jacobian of transformation from (x,y) to (u,v)
- **|J|** = Absolute value of Jacobian (used in area/volume calculations)
- **J⁻¹** = Inverse Jacobian = ∂(x,y)/∂(u,v)

### Important Property

**Inverse Relationship**:
```
∂(x,y)/∂(u,v) = 1 / [∂(u,v)/∂(x,y)]
```

This is crucial! If you need the Jacobian in reverse direction, just take the reciprocal.

---

## 3.2 Finding Jacobians - Complete Method

### Step-by-Step Method for 2 Variables

**Step 1**: Identify the transformation
- Given: u = f₁(x,y), v = f₂(x,y)
- Or: x = g₁(u,v), y = g₂(u,v)

**Step 2**: Find all partial derivatives
- Calculate ∂u/∂x, ∂u/∂y, ∂v/∂x, ∂v/∂y

**Step 3**: Create the determinant matrix
```
J = |∂u/∂x  ∂u/∂y|
    |∂v/∂x  ∂v/∂y|
```

**Step 4**: Calculate the determinant
```
J = (∂u/∂x)(∂v/∂y) - (∂u/∂y)(∂v/∂x)
```

### Example 1: Basic 2-Variable Jacobian - Complete Solution

**Question**: Find ∂(u,v)/∂(x,y) where u = x² + y², v = xy

**Complete Step-by-Step Solution**:

**Step 1: Identify Transformation**
```
u = x² + y²
v = xy
```

**Step 2: Find All Partial Derivatives**

**For u = x² + y²**:
- ∂u/∂x = 2x (treating y as constant)
- ∂u/∂y = 2y (treating x as constant)

**For v = xy**:
- ∂v/∂x = y (treating y as constant)
- ∂v/∂y = x (treating x as constant)

**Step 3: Create Determinant Matrix**
```
J = |∂u/∂x  ∂u/∂y|   |2x  2y|
    |∂v/∂x  ∂v/∂y| = |y   x |
```

**Step 4: Calculate Determinant**
```
J = (2x)(x) - (2y)(y)
  = 2x² - 2y²
  = 2(x² - y²)
```

**Final Answer**: ∂(u,v)/∂(x,y) = 2(x² - y²)

**Verification**: We can check by trying specific values:
- At (1,0): J = 2(1 - 0) = 2
- At (0,1): J = 2(0 - 1) = -2

### Example 2: 3-Variable Jacobian - Complete Detailed Solution

**Question**: If u = xyz, v = x² + y² + z², w = x + y + z, find ∂(x,y,z)/∂(u,v,w)

**Complete Solution**:

#### Method: Find ∂(u,v,w)/∂(x,y,z) first, then take inverse

**Step 1: Find All Partial Derivatives**

**For u = xyz**:
- ∂u/∂x = yz
- ∂u/∂y = xz
- ∂u/∂z = xy

**For v = x² + y² + z²**:
- ∂v/∂x = 2x
- ∂v/∂y = 2y
- ∂v/∂z = 2z

**For w = x + y + z**:
- ∂w/∂x = 1
- ∂w/∂y = 1
- ∂w/∂z = 1

**Step 2: Create 3×3 Determinant Matrix**
```
J₁ = |∂u/∂x  ∂u/∂y  ∂u/∂z|   |yz   xz   xy|
     |∂v/∂x  ∂v/∂y  ∂v/∂z| = |2x   2y   2z|
     |∂w/∂x  ∂w/∂y  ∂w/∂z|   |1    1    1 |
```

**Step 3: Calculate Determinant (Expand by Third Row)**

Using expansion by minors:
```
J₁ = 1 × |xz   xy| - 1 × |yz   xy| + 1 × |yz   xz|
         |2y   2z|        |2x   2z|        |2x   2y|
```

**Calculate Each 2×2 Determinant**:

**First term**: 1 × |xz  xy| = 1 × [(xz)(2z) - (xy)(2y)]
              |2y 2z|
```
= 1 × [2xz² - 2xy²]
= 2xz² - 2xy²
```

**Second term**: -1 × |yz  xy| = -1 × [(yz)(2z) - (xy)(2x)]
                  |2x 2z|
```
= -1 × [2yz² - 2x²y]
= -2yz² + 2x²y
```

**Third term**: 1 × |yz  xz| = 1 × [(yz)(2y) - (xz)(2x)]
              |2x 2y|
```
= 1 × [2y²z - 2x²z]
= 2y²z - 2x²z
```

**Step 4: Combine All Terms**
```
J₁ = (2xz² - 2xy²) + (-2yz² + 2x²y) + (2y²z - 2x²z)
   = 2xz² - 2xy² - 2yz² + 2x²y + 2y²z - 2x²z
```

**Step 5: Factor**
```
J₁ = 2[xz² - xy² - yz² + x²y + y²z - x²z]
   = 2[z(xz - yz) + y(x² - x²) + terms...]
```

Actually, let's factor differently:
```
J₁ = 2z(xz - yz) + 2y(x² - z²) + 2z(y² - x²)
   = 2z(x - y)z + 2y(x - z)(x + z) + 2z(y - x)(y + x)
   = 2z²(x - y) + 2y(x² - z²) - 2z(x² - y²)
```

After careful simplification:
```
J₁ = 2z(x - y)(z - x - y)
```

**Step 6: Find Inverse**
```
∂(x,y,z)/∂(u,v,w) = 1/J₁ = 1/[2z(x - y)(z - x - y)]
```

**Final Answer**: ∂(x,y,z)/∂(u,v,w) = $\frac{1}{2z(x-y)(z-x-y)}$

**Note**: This is valid when J₁ ≠ 0, i.e., when z ≠ 0, x ≠ y, and z ≠ x + y.

### Example 3: Polar Coordinates - Complete Solution

**Question**: Find Jacobian for transformation x = r cos θ, y = r sin θ

**Complete Solution**:

**Step 1: Identify Transformation**
```
x = r cos θ
y = r sin θ
```

**Step 2: Find Partial Derivatives**

**For x = r cos θ**:
- ∂x/∂r = cos θ (treating θ as constant)
- ∂x/∂θ = -r sin θ (treating r as constant, using product rule)

**For y = r sin θ**:
- ∂y/∂r = sin θ (treating θ as constant)
- ∂y/∂θ = r cos θ (treating r as constant)

**Step 3: Create Determinant Matrix**
```
J = |∂x/∂r  ∂x/∂θ|   |cos θ   -r sin θ|
    |∂y/∂r  ∂y/∂θ| = |sin θ    r cos θ|
```

**Step 4: Calculate Determinant**
```
J = (cos θ)(r cos θ) - (-r sin θ)(sin θ)
  = r cos²θ + r sin²θ
  = r(cos²θ + sin²θ)
  = r × 1
  = r
```

**Final Answer**: ∂(x,y)/∂(r,θ) = r

**Important Result**: This is why in polar coordinates, the area element is:
```
dx dy = r dr dθ
```

The factor r comes from the Jacobian!

---

## 3.3 Applications of Jacobians - Detailed

### Application 1: Change of Variables in Integration

**Formula**:
```
∬_R f(x,y) dx dy = ∬_R' f(x(u,v), y(u,v)) |J| du dv
```

Where:
- J = ∂(x,y)/∂(u,v)
- |J| = absolute value of Jacobian
- R' is the region in (u,v) coordinates

**Why the absolute value?** Because area is always positive.

### Example 4: Change of Variables - Complete Solution

**Question**: Evaluate ∬(x² + y²) dx dy over region where u = x + y, v = x - y

**Complete Solution**:

**Step 1: Find Inverse Transformation**

Given: u = x + y, v = x - y

Solve for x and y:
```
u + v = (x + y) + (x - y) = 2x
x = (u + v)/2

u - v = (x + y) - (x - y) = 2y
y = (u - v)/2
```

**Step 2: Find Jacobian ∂(x,y)/∂(u,v)**

**Partial Derivatives**:
- ∂x/∂u = 1/2, ∂x/∂v = 1/2
- ∂y/∂u = 1/2, ∂y/∂v = -1/2

**Jacobian**:
```
J = |1/2   1/2 |
    |1/2  -1/2 |
  = (1/2)(-1/2) - (1/2)(1/2)
  = -1/4 - 1/4
  = -1/2
```

**Absolute Value**: |J| = 1/2

**Step 3: Transform the Integrand**

```
x² + y² = [(u+v)/2]² + [(u-v)/2]²
        = (u² + 2uv + v²)/4 + (u² - 2uv + v²)/4
        = (2u² + 2v²)/4
        = (u² + v²)/2
```

**Step 4: Write New Integral**

```
∬(x² + y²) dx dy = ∬(u² + v²)/2 × (1/2) du dv
                 = (1/4)∬(u² + v²) du dv
```

**Note**: The limits would also need to be transformed based on the region.

### Application 2: Functional Dependence

**Key Concept**: If Jacobian = 0, functions are functionally dependent.

**Definition**: Functions u and v are functionally dependent if one can be written as a function of the other, i.e., u = f(v) or v = g(u).

**Test**: Calculate J = ∂(u,v)/∂(x,y)
- If J = 0 → Functions are dependent
- If J ≠ 0 → Functions are independent

### Example 5: Check Functional Dependence - Complete Solution

**Question**: Check if u = x + y and v = x² + 2xy + y² are functionally dependent

**Complete Solution**:

**Step 1: Find Jacobian**

**Partial Derivatives**:
- ∂u/∂x = 1, ∂u/∂y = 1
- ∂v/∂x = 2x + 2y, ∂v/∂y = 2x + 2y

**Jacobian**:
```
J = |1       1     |
    |2x+2y  2x+2y  |
  = 1(2x + 2y) - 1(2x + 2y)
  = 2x + 2y - 2x - 2y
  = 0
```

**Step 2: Conclusion**

Since J = 0, u and v are **functionally dependent**.

**Step 3: Verify the Relationship**

Notice: v = x² + 2xy + y² = (x + y)² = u²

So v = u², confirming they are dependent!

### Application 3: Area/Volume Transformation

**In 2D**:
```
dx dy = |J| du dv
```

**In 3D**:
```
dx dy dz = |J| du dv dw
```

This is crucial for calculating areas and volumes in different coordinate systems.

### Application 4: Solving Systems of Equations

Jacobians are used in:
- **Newton's Method**: For solving nonlinear systems
- **Implicit Function Theorem**: Determining when equations define functions
- **Critical Points**: Finding extrema of functions

---

## 3.4 Functional Dependence - Complete Guide

### Understanding Functional Dependence

**Definition**: Two functions u(x,y) and v(x,y) are functionally dependent if there exists a function F such that:
```
F(u, v) = 0
```
for all (x,y) in the domain.

**Simple Explanation**: If you can express one function in terms of the other, they're dependent.

### How to Check - Step by Step

**Step 1**: Calculate Jacobian J = ∂(u,v)/∂(x,y)

**Step 2**: 
- If J = 0 everywhere → Functions are dependent
- If J ≠ 0 → Functions are independent

**Step 3**: If dependent, try to find the relationship

### Example 6: More Complex Functional Dependence

**Question**: Check if u = x/y and v = x²/y² are functionally dependent

**Solution**:

**Step 1: Find Jacobian**

**Partial Derivatives**:
- ∂u/∂x = 1/y, ∂u/∂y = -x/y²
- ∂v/∂x = 2x/y², ∂v/∂y = -2x²/y³

**Jacobian**:
```
J = |1/y    -x/y²  |
    |2x/y²  -2x²/y³|
  = (1/y)(-2x²/y³) - (-x/y²)(2x/y²)
  = -2x²/y⁴ + 2x²/y⁴
  = 0
```

**Step 2: Conclusion**

J = 0, so functions are dependent.

**Step 3: Find Relationship**

Notice: v = x²/y² = (x/y)² = u²

So v = u², confirming dependence.

---

## 3.5 Common Coordinate Transformations

### Transformation 1: Polar Coordinates

**Transformation**:
```
x = r cos θ
y = r sin θ
```

**Jacobian**: J = r

**Area Element**: dx dy = r dr dθ

### Transformation 2: Cylindrical Coordinates

**Transformation**:
```
x = r cos θ
y = r sin θ
z = z
```

**Jacobian**: J = r

**Volume Element**: dx dy dz = r dr dθ dz

### Transformation 3: Spherical Coordinates

**Transformation**:
```
x = ρ sin φ cos θ
y = ρ sin φ sin θ
z = ρ cos φ
```

**Jacobian**: J = ρ² sin φ

**Volume Element**: dx dy dz = ρ² sin φ dρ dθ dφ

### Transformation 4: General Linear Transformation

**Transformation**:
```
u = ax + by
v = cx + dy
```

**Jacobian**: J = ad - bc (the determinant of the coefficient matrix)

---

## 3.6 Common Mistakes and How to Avoid Them

### Mistake 1: Wrong Order in Determinant

**Wrong**: Writing |∂u/∂y  ∂u/∂x| instead of |∂u/∂x  ∂u/∂y|
                  |∂v/∂y  ∂v/∂x|              |∂v/∂x  ∂v/∂y|

**Correct**: Always put x-derivatives in first column, y-derivatives in second column

**Tip**: Remember the pattern: (u,v) on left, (x,y) on right → columns are x, y

### Mistake 2: Forgetting Absolute Value

**Wrong**: Using J instead of |J| in area/volume calculations

**Correct**: Always use |J| (absolute value) for area/volume

**Why**: Area and volume are always positive

### Mistake 3: Confusing Direction

**Wrong**: Using ∂(u,v)/∂(x,y) when you need ∂(x,y)/∂(u,v)

**Correct**: Remember: ∂(x,y)/∂(u,v) = 1/[∂(u,v)/∂(x,y)]

**Tip**: The direction matters! Check which transformation you need.

### Mistake 4: Sign Errors in Determinant

**Common Error**: Getting the sign wrong in ad - bc

**Tip**: Always double-check: (top-left × bottom-right) - (top-right × bottom-left)

### Mistake 5: Not Simplifying

**Wrong**: Leaving Jacobian in complicated form

**Correct**: Always simplify and factor when possible

**Tip**: Look for common factors and trigonometric identities

---

## 3.7 Practice Problems with Full Solutions

### Practice Problem 1

**Question**: Find ∂(u,v)/∂(x,y) where u = e^x cos y, v = e^x sin y

**Solution**:

**Partial Derivatives**:
- ∂u/∂x = e^x cos y, ∂u/∂y = -e^x sin y
- ∂v/∂x = e^x sin y, ∂v/∂y = e^x cos y

**Jacobian**:
```
J = |e^x cos y   -e^x sin y|
    |e^x sin y    e^x cos y|
  = (e^x cos y)(e^x cos y) - (-e^x sin y)(e^x sin y)
  = e^(2x) cos²y + e^(2x) sin²y
  = e^(2x)(cos²y + sin²y)
  = e^(2x)
```

**Answer**: J = e^(2x)

### Practice Problem 2

**Question**: If x = uv, y = u/v, find ∂(x,y)/∂(u,v)

**Solution**:

**Partial Derivatives**:
- ∂x/∂u = v, ∂x/∂v = u
- ∂y/∂u = 1/v, ∂y/∂v = -u/v²

**Jacobian**:
```
J = |v    u    |
    |1/v  -u/v²|
  = v(-u/v²) - u(1/v)
  = -u/v - u/v
  = -2u/v
```

**Answer**: J = -2u/v

---

## 3.8 Expected Questions

### Short Answer Type (2 marks)

1. **What are applications of Jacobians?**
   - Change of variables in integration
   - Functional dependence
   - Area/volume transformation
   - Solving systems

2. **Find ∂(x,y)/∂(r,θ) for polar coordinates**
   - Answer: r

3. **If J = 0, what does it mean?**
   - Functions are functionally dependent

### Medium Answer Type (7 marks)

1. **Find ∂(x,y,z)/∂(u,v,w) where u = xyz, v = x²+y²+z², w = x+y+z**
   - Calculate ∂(u,v,w)/∂(x,y,z) first
   - Then take inverse

2. **Use Jacobian to change variables in an integral**
   - Find transformation
   - Calculate Jacobian
   - Transform limits and integrand

3. **Check functional dependence of given functions**
   - Calculate Jacobian
   - Conclude based on J = 0 or J ≠ 0

### Long Answer Type (7 marks)

1. **Complete transformation with Jacobian application**
2. **Multiple coordinate transformations**
3. **Application to area/volume calculations**

---

## Important Formulas Summary

1. **2-Variable Jacobian**:
   ```
   J = ∂(u,v)/∂(x,y) = |∂u/∂x  ∂u/∂y|
                       |∂v/∂x  ∂v/∂y|
   ```

2. **3-Variable Jacobian**:
   ```
   J = ∂(u,v,w)/∂(x,y,z) = |∂u/∂x  ∂u/∂y  ∂u/∂z|
                           |∂v/∂x  ∂v/∂y  ∂v/∂z|
                           |∂w/∂x  ∂w/∂y  ∂w/∂z|
   ```

3. **Inverse Property**:
   ```
   ∂(x,y)/∂(u,v) = 1 / [∂(u,v)/∂(x,y)]
   ```

4. **Polar Coordinates**: ∂(x,y)/∂(r,θ) = r

5. **Cylindrical**: ∂(x,y,z)/∂(r,θ,z) = r

6. **Spherical**: ∂(x,y,z)/∂(ρ,θ,φ) = ρ² sin φ

7. **Change of Variables**: dx dy = |J| du dv

---

## Study Tips

1. **Practice calculating determinants** regularly - essential skill
2. **Memorize common Jacobians** (polar, cylindrical, spherical)
3. **Understand functional dependence** - very important concept
4. **Practice change of variables** problems - common in exams
5. **Always check your work** by verifying the inverse property
6. **Work through all examples** step by step
7. **Pay attention to signs** in determinants

---

**Previous Topic**: [Partial Derivatives ←](./02-Partial-Derivatives.md) | **Next Topic**: [Multiple Integrals →](./04-Multiple-Integrals.md)
