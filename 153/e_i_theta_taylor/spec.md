# Specification: Taylor Series Animation for $e^{ix}$

This document outlines the animation requirements and step-by-step plan for the Manim scene `TaylorSeriesEIX`.

## Scene Overview

- **Title**: "Taylor Series for $e^{ix}$" displayed at the top of the scene.
- **Corner note**: a small text in the upper–right corner: `i=\sqrt{-1}, i^2=-1`.
- **Goal**: Start with the real Taylor series for $e^x$ (eight terms) and manipulate it through a sequence of transformations to arrive at the separation into cosine and sine components.

## Animation Steps

1. **First line**:
   - Animate the equation for $e^x$ with eight terms:
     $e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!} + \frac{x^5}{5!} + \frac{x^6}{6!} + \frac{x^7}{7!} \cdots$.

2. **Duplicate and move**:
   - Every new line should be generated from the immediately previous line, not by returning to the first line.
   - Duplicate the current line, translate it downward, and transform every occurrence of $x$ into $ix$ (with parentheses where necessary).
   - The line should begin with generous horizontal spacing between terms so that when $x$ changes to $ix$, the animation looks like only the letters are changing rather than the whole equation shifting.
   - The $ix$ terms should be blue.

3. **Clean the expression**:
   - This should **not** be a new line. Instead, transform the second line in place so that each $(ix)^n$ becomes $i^n x^n$ while preserving the factorial denominators.
   - During this cleanup, the relevant $i$ and $x$ symbols should remain blue.

4. **Simplify powers of $i$**:
   - Below that, replace each $i^n$ with its value ($1,-1,i,-i$ as appropriate) to produce alternating signs.

5. **Separate odd and even terms**:
   - Before the split, recolor the odd terms blue and the even terms orange.
   - Only the current simplified line should split.
   - At first, preserve the horizontal positions of the terms: the odd-powered terms shift upward while the even-powered terms shift downward.
   - After that initial split, animate the odd and even terms clustering into their respective series. Be sure that the equations don't overlap existing lines.

6. **Identify cosine and sine**:
   - Once clustered, label the upper group as $\cos x$ and the lower group as $i\sin x$ (or equivalently show how the clusters correspond to the real and imaginary parts).
7. **Final identity**:
   - On a new line, write the compact result
     $$e^{ix}=\\cos x + i\\sin x$$
     and draw a box around this equation to emphasize it.

8. **Special case $x=\\pi$**:
   - Below the boxed identity, substitute $x=\\pi$ to obtain
     $$e^{i\\pi}=-1$$
     and animate the substitution explicitly, perhaps fading out terms that cancel or simplify.
## Notes

- The transformations should use Manim’s `TransformMatchingTex` or similar to maintain continuity between equations.
- All new lines should originate from the immediately previous line by copying and translating downward.
- Preserve the color convention: blue for the introduced $ix$ structure until the powers of $i$ are simplified away; then recolor odd terms blue and even terms orange before splitting.

---

This spec sheet will accompany the animation file and can serve as a reference while tweaking timings and visual effects.