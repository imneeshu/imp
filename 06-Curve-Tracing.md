# 6. Curve Tracing - Complete Guide

## 📌 Table of Contents
- [6.1 How to Trace a Curve](#61-how-to-trace-a-curve)
- [6.2 Step-by-Step Method](#62-step-by-step-method)
- [6.3 Example from Exam Paper](#63-example-from-exam-paper)
- [Expected Questions](#expected-questions)

---

## 6.1 How to Trace a Curve

### Simple Explanation

**Curve tracing** means drawing the graph of an equation by analyzing its properties. Instead of plotting many points, we use mathematical analysis to understand the curve's behavior.

### Why Trace Curves?

- Understand the shape of the curve
- Find important points (intersections, turning points)
- Identify asymptotes and behavior at infinity
- Essential for solving many calculus problems

---

## 6.2 Step-by-Step Method

Follow these steps in order:

### Step 1: Symmetry

Check if the curve is symmetric about:
- **x-axis**: Replace y by -y, equation remains same
- **y-axis**: Replace x by -x, equation remains same  
- **Origin**: Replace x by -x and y by -y, equation remains same
- **Line y = x**: Replace x by y and y by x, equation remains same

**Example**: y² = x is symmetric about x-axis (replacing y by -y gives same equation)

### Step 2: Origin

Check if curve passes through origin (0,0):
- Substitute x = 0, y = 0
- If equation is satisfied → passes through origin

### Step 3: Intercepts

**x-intercepts**: Put y = 0, solve for x
**y-intercepts**: Put x = 0, solve for y

### Step 4: Asymptotes

**Vertical Asymptotes**: 
- Find values of x where y → ±∞
- Usually where denominator = 0

**Horizontal Asymptotes**:
- Find lim(x→∞) y and lim(x→-∞) y

**Oblique Asymptotes**:
- If degree of numerator > degree of denominator by 1

### Step 5: Critical Points

Find:
- Points where dy/dx = 0 (maxima/minima)
- Points where dy/dx = ∞ (vertical tangents)

### Step 6: Region of Existence

Determine where the curve exists (real values):
- For y² = f(x), need f(x) ≥ 0
- For other forms, check domain restrictions

### Step 7: Behavior at Infinity

Check what happens as x → ±∞ and y → ±∞

### Step 8: Plot the Curve

Mark all important points and draw smooth curve

---

## 6.3 Example from Exam Paper

### Example: Trace the Curve y²(a + x) = x²(3a - x)

**Solution**:

#### Step 1: Symmetry

Replace y by -y:
```
(-y)²(a + x) = x²(3a - x)
y²(a + x) = x²(3a - x)
```

Equation remains same → **Symmetric about x-axis** ✓

Replace x by -x:
```
y²(a - x) = (-x)²(3a + x)
y²(a - x) = x²(3a + x)
```

Equation changes → **Not symmetric about y-axis**

#### Step 2: Origin

Put x = 0, y = 0:
```
0²(a + 0) = 0²(3a - 0)
0 = 0 ✓
```

**Curve passes through origin** ✓

#### Step 3: Intercepts

**x-intercepts** (y = 0):
```
0 = x²(3a - x)
x = 0 or x = 3a
```

So curve cuts x-axis at **(0, 0)** and **(3a, 0)**

**y-intercepts** (x = 0):
```
y²(a + 0) = 0²(3a - 0)
a y² = 0
y = 0
```

So curve cuts y-axis only at **(0, 0)**

#### Step 4: Asymptotes

**Vertical Asymptotes**:
Set denominator terms = 0
From equation: y²(a + x) = x²(3a - x)

For y to be real, we need the equation to be valid. Let's check:
- If a + x = 0, i.e., x = -a, then LHS = 0, RHS = (-a)²(3a + a) = 4a³
- This gives 0 = 4a³, which is false unless a = 0

But if we rearrange: y² = x²(3a - x)/(a + x)

For x = -a, denominator = 0 → **x = -a is a vertical asymptote**

**Horizontal Asymptotes**:
As x → ∞:
```
y² = x²(3a - x)/(a + x) ≈ x²(-x)/x = -x³
```

This doesn't approach a finite limit → **No horizontal asymptote**

#### Step 5: Critical Points

Differentiate implicitly:
```
2y(dy/dx)(a + x) + y²(1) = 2x(3a - x) + x²(-1)
2y(dy/dx)(a + x) + y² = 6ax - 2x² - x²
2y(dy/dx)(a + x) = 6ax - 3x² - y²
```

At turning points, dy/dx = 0 (if y ≠ 0):
```
y² = 6ax - 3x²
```

Substitute back into original equation to find points.

#### Step 6: Region of Existence

From y² = x²(3a - x)/(a + x)

For y to be real, we need:
```
x²(3a - x)/(a + x) ≥ 0
```

**Case 1**: If a > 0
- Need (3a - x) and (a + x) to have same sign
- x² is always ≥ 0

**Analysis**:
- If x > 3a: (3a - x) < 0, (a + x) > 0 → Negative
- If -a < x < 3a: (3a - x) > 0, (a + x) > 0 → Positive ✓
- If x < -a: (3a - x) > 0, (a + x) < 0 → Negative

**Region**: -a < x ≤ 3a (and x ≠ -a)

**Case 2**: If a < 0
- Similar analysis needed

#### Step 7: Behavior at Infinity

As x → 3a (from left):
```
y² → (3a)²(0)/(4a) = 0
y → 0
```

As x → -a (from right):
```
y² → a²(4a)/(small positive) → large
y → ±∞
```

#### Step 8: Plot the Curve

Based on analysis:
1. Curve passes through origin
2. Cuts x-axis at (3a, 0)
3. Has vertical asymptote at x = -a
4. Symmetric about x-axis
5. Exists in region -a < x ≤ 3a
6. As x → -a⁺, y → ±∞
7. As x → 3a⁻, y → 0

**Shape**: The curve looks like a loop starting from origin, going to infinity near x = -a, and coming back to cut x-axis at x = 3a.

---

## Expected Questions

### Short Answer Type (2 marks)

1. **What is curve tracing?**
   - Method to draw graph by analyzing properties

2. **How to check symmetry about x-axis?**
   - Replace y by -y, check if equation remains same

3. **What are asymptotes?**
   - Lines that curve approaches but never touches

### Medium Answer Type (7 marks)

1. **Trace the curve y²(a + x) = x²(3a - x)**
   - Follow all 8 steps
   - Draw the curve

2. **Trace the curve y² = x³/(a - x)**
   - Complete analysis
   - Plot

3. **Trace polar curves like r = a(1 + cos θ)**
   - Convert to Cartesian or trace in polar

### Long Answer Type (7 marks)

1. **Complete curve tracing with all details**
2. **Trace curves with parameters**
3. **Application to area/volume problems**

---

## Important Points to Remember

1. **Always check symmetry first** - saves time
2. **Find all intercepts** - important points
3. **Identify asymptotes** - shows behavior
4. **Determine region of existence** - where curve is real
5. **Mark critical points** - turning points
6. **Check behavior at boundaries** - as variables → ±∞
7. **Draw smooth curve** - connect all information

---

## Common Curve Types

### 1. Parabola: y² = 4ax
- Symmetric about x-axis
- Focus at (a, 0)

### 2. Ellipse: x²/a² + y²/b² = 1
- Symmetric about both axes
- Bounded curve

### 3. Hyperbola: x²/a² - y²/b² = 1
- Symmetric about both axes
- Has asymptotes

### 4. Cardioid: r = a(1 + cos θ)
- Heart-shaped curve
- In polar coordinates

---

## 6.4 Common Mistakes and How to Avoid Them

### Mistake 1: Not Checking All Types of Symmetry

**Wrong**: Only checking x-axis symmetry

**Correct**: Check x-axis, y-axis, origin, and line y = x

**Tip**: Systematic approach saves time

### Mistake 2: Missing Asymptotes

**Wrong**: Only finding vertical asymptotes

**Correct**: Check for vertical, horizontal, and oblique asymptotes

**Tip**: Check limits as x → ±∞

### Mistake 3: Incorrect Region of Existence

**Wrong**: Not checking where curve is real

**Correct**: Always determine where y² or similar expressions are ≥ 0

**Tip**: Factor and analyze sign of each factor

### Mistake 4: Not Finding All Intercepts

**Wrong**: Only finding x-intercepts

**Correct**: Find both x and y intercepts

**Tip**: Set each variable to 0 separately

### Mistake 5: Incomplete Curve Drawing

**Wrong**: Not showing all important features

**Correct**: Mark intercepts, asymptotes, critical points, and behavior

**Tip**: Follow all 8 steps systematically

---

## 6.5 Practice Problems with Full Solutions

### Practice Problem 1

**Question**: Trace the curve y² = x³/(a - x)

**Solution**:

**Symmetry**: Replace y by -y: y² = x³/(a-x) → Same equation → Symmetric about x-axis

**Intercepts**: 
- x-axis: y=0 → x³=0 → x=0
- y-axis: x=0 → y=0

**Asymptotes**:
- Vertical: x = a
- Horizontal: As x→∞, y²→∞ → No horizontal asymptote

**Region**: For real y, need x³/(a-x) ≥ 0
- If a > 0: x < 0 or 0 < x < a
- If a < 0: x < a or x > 0

**Plot**: Curve symmetric about x-axis, passes through origin, has vertical asymptote at x=a

---

## Study Tips

1. **Practice step-by-step method** - don't skip steps
2. **Memorize symmetry tests** - very useful
3. **Learn to find asymptotes** - important for shape
4. **Practice different curve types** - build experience
5. **Draw neatly** - presentation matters in exam
6. **Always check region of existence** - crucial step
7. **Mark all important points** - intercepts, asymptotes, etc.

---

**Previous Topic**: [Vector Calculus ←](./05-Vector-Calculus.md) | **Next Topic**: [Maxima & Minima →](./07-Maxima-Minima.md)

