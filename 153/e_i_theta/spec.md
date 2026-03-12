# e_i_theta_series_to_euler

# One-sentence purpose
Show that \(e^{ix}\) separates into real and imaginary Taylor-series parts, giving \(e^{ix}=\cos x+i\sin x\), then apply \(x=\pi\) to recover Euler’s identity.

# Audience
First-year college calculus students comfortable with Taylor series for \(e^x\), \(\sin x\), and \(\cos x\).

# Final learning outcome
By the end, the viewer can match even/odd power terms in the expansion of \(e^{ix}\) to \(\cos x\) and \(\sin x\), and verify \(e^{i\pi}=-1\).

# Runtime target
Target length: 45-60 seconds
Pacing: steady algebraic reveal; brief pauses after each identification.

# Visual style
General style:
- clean
- minimal clutter
- lecture-friendly

Readability notes:
- One main equation block centered at a time
- Keep font large; no more than 3 lines of math simultaneously
- Color only for structural meaning (real vs imaginary parts)

Highlighting notes:
- Use one color for real-part terms (cos candidate)
- Use one color for imaginary-part terms (sin candidate)
- Final identity \(e^{i\pi}+1=0\) highlighted at end

# Mathematical content
Must appear:
- \(e^{ix}=\sum_{n=0}^{\infty}\frac{(ix)^n}{n!}\)
- First several expanded terms: \(1+ix+\frac{(ix)^2}{2!}+\frac{(ix)^3}{3!}+\frac{(ix)^4}{4!}+\cdots\)
- Powers of \(i\): \(i^2=-1,\ i^3=-i,\ i^4=1\)
- Rearranged split:
  - real: \(1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots\)
  - imaginary: \(i\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\right)\)
- Identification:
  - \(\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots\)
  - \(\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\)
- Conclusion: \(e^{ix}=\cos x+i\sin x\)
- Example: substitute \(x=\pi\): \(e^{i\pi}=\cos\pi+i\sin\pi=-1+0i=-1\)

Optional:
- Final restatement: \(e^{i\pi}+1=0\)

Avoid:
- Geometric unit-circle derivation
- Convergence proofs
- Any content beyond series manipulation and substitution

# Scene storyboard

## Beat 1: Opening frame
Title and base series appear:
- “From Taylor Series to Euler’s Formula”
- \(e^{ix}=\sum_{n=0}^{\infty}\frac{(ix)^n}{n!}\)

## Beat 2: First change
Expand first few terms and simplify powers of \(i\) directly underneath, term by term, so signs and imaginary factors are visible.

## Beat 3: Main development
Re-group into real and imaginary parts on separate colored lines; then morph each line into labeled \(\cos x\) and \(\sin x\) series forms; combine to \(e^{ix}=\cos x+i\sin x\).

## Beat 4: Emphasis / conclusion
Substitute \(x=\pi\) in one clean transformation chain:
\(e^{i\pi}=\cos\pi+i\sin\pi=-1+0=-1\), then show \(e^{i\pi}+1=0\).

## Final resting frame
Centered large equation: \(e^{i\pi}+1=0\).
Smaller line above: \(e^{ix}=\cos x+i\sin x\).
No moving objects; hold for narration pause.

# On-screen objects
Static objects:
- Title text (top)
- Main equation area (center)

Animated objects:
- MathTex blocks for each algebra step
- Subtle surrounding rectangle or underline to mark real vs imaginary groups

Labels / text:
- “real part” label near cosine series
- “imaginary part” label near sine series
- “set \(x=\pi\)” label before final substitution

# Preferred Manim tools
Prefer:
- MathTex
- VGroup
- Text
- SurroundingRectangle
- TransformMatchingTex
- Write
- FadeIn
- FadeOut

Avoid unless necessary:
- complicated updater chains
- excessive camera motion
- decorative effects

# Animation sequence
1. Fade in title and \(e^{ix}=\sum_{n=0}^{\infty}\frac{(ix)^n}{n!}\).
2. Transform to first few explicit terms.
3. Transform/simplify using \(i^2,i^3,i^4\), then split into real and imaginary grouped lines.
4. Replace grouped lines with \(\cos x\) and \(i\sin x\) labels, yielding \(e^{ix}=\cos x+i\sin x\).
5. Substitute \(x=\pi\), show \(e^{i\pi}=-1\), then final hold on \(e^{i\pi}+1=0\).

# Timing notes
Beat 1: 6-8s
Beat 2: 12-15s
Beat 3: 18-22s
Beat 4: 10-12s
Final pause: 4-6s

# Camera / framing
Fixed camera only. Keep all math centered with top margin reserved for short labels. No zoom/pan.

# Narration alignment
Pause briefly after:
- splitting into real/imaginary parts
- identifying cosine and sine series
- final substitution \(x=\pi\)

# Implementation constraints
- Use Manim Community Edition
- Write clean, editable code
- Prefer one Scene class
- Add comments for setup / animation / final hold
- Avoid unnecessary abstractions
- Store important values in variables
- Do not invent extra content

# Revision priorities
Highest priority:
- Correct algebraic manipulation of series terms
- Clear visual mapping from grouped terms to \(\cos x\), \(\sin x\)

Secondary priority:
- Smooth equation transforms with minimal clutter
- Balanced pacing for lecture narration

Lowest priority:
- Title styling polish

# Deliverable
Scene class name: EIXSeriesToEulerIdentity
Filename: e_i_theta.py
