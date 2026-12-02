---
layout: page
title: "Lab 13: Determinants and Eigenvectors"
description: "Lab 13: Determinants and Eigenvectors activities."
nav_exclude: true
hide_footer_hr: true
---

{% raw %}

<script>
window.MathJax = {
  loader: {load: ['[tex]/html']},
  tex: {packages: {'[+]': ['html']}, inlineMath: [['$', '$'], ['\\(', '\\)']]},
  options: {ignoreHtmlClass: 'tex2jax_ignore'}
};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js" async></script>

<style>
.main-content p {
  margin-bottom: 1.15em;
}
.assignment-pdf-button {
  font-size: 0.95rem;
  padding: 0.35rem 0.65rem;
}
.assignment-actions {
  align-items: center;
  display: flex;
  flex-wrap: wrap;
  gap: 0.55rem;
  margin: 0 0 1rem;
}
.assignment-vector-plot {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 1rem auto;
}
.math-display,
mjx-container[jax="CHTML"][display="true"] {
  max-width: 100%;
  overflow-x: auto;
  overflow-y: hidden;
}
.math-display {
  padding-bottom: 0.2rem;
}
.math-display mjx-container[jax="CHTML"][display="true"] {
  padding-bottom: 0.2rem;
}
.answer-blank {
  border-bottom: 1px solid currentColor;
  display: inline-block;
  min-width: 8rem;
  height: 1em;
  vertical-align: baseline;
}
.assignment-parts {
  margin: 1rem 0;
}
.assignment-part {
  align-items: baseline;
  column-gap: 0.55rem;
  display: grid;
  grid-template-columns: 1.4rem minmax(0, 1fr);
  margin-bottom: 1.05rem;
}
.assignment-part-label {
  font-weight: 600;
  text-align: right;
}
.assignment-part-content > :first-child {
  margin-top: 0;
}
.main-content ol.assignment-enumeration {
  padding-left: 0;
  list-style: none;
}
.main-content ol.assignment-enumeration > li {
  display: grid;
  grid-template-columns: 2.5em minmax(0, 1fr);
  align-items: baseline;
  column-gap: 0.5em;
  padding-left: 0;
  margin: 0.8em 0;
}
.main-content ol.assignment-enumeration > li::before {
  content: none;
}
.main-content ol.assignment-enumeration > li.assignment-task {
  grid-template-columns: 4.3em minmax(0, 1fr);
}
.assignment-enumeration-label {
  text-align: right;
}
.assignment-enumeration-content > :first-child {
  margin-top: 0;
}
.assignment-enumeration-content > :last-child {
  margin-bottom: 0;
}
.mc-options {
  display: flex;
  flex-wrap: wrap;
  gap: 0.9rem 1.6rem;
  margin: 0.9rem 0 1.1rem;
}
.mc-option {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  white-space: nowrap;
}
.mc-bubble,
.mc-square {
  display: inline-block;
  flex: 0 0 auto;
  height: 0.95em;
  width: 0.95em;
  vertical-align: -0.12em;
}
.mc-bubble {
  border: 1.5px solid currentColor;
  border-radius: 50%;
}
.mc-square {
  border: 1.5px solid currentColor;
}
.mc-correct {
  background: currentColor;
}
.main-content table {
  font-size: 0.9rem;
  width: auto;
  max-width: 100%;
}
.main-content table th,
.main-content table td {
  padding: 0.35rem 0.5rem;
  white-space: nowrap;
}
.crossnumber-grid {
  display: grid;
  grid-template-columns: repeat(3, 2.4rem);
  grid-template-rows: repeat(3, 2.4rem);
  margin: 1rem auto;
  width: max-content;
}
.crossnumber-cell {
  align-items: center;
  border: 1.5px solid currentColor;
  display: flex;
  font-size: 1.1rem;
  justify-content: center;
  position: relative;
}
.crossnumber-label {
  font-size: 0.55rem;
  left: 0.15rem;
  line-height: 1;
  position: absolute;
  top: 0.15rem;
}
.crossnumber-missing {
  border: 0;
}
</style>

# Lab 13: Determinants and Eigenvectors

**due** by the end of class on Wednesday, December 2, 2026

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/labs/lab13/lab13.pdf" target="_blank">View as PDF ✏️</a>
<a class="btn btn-info assignment-pdf-button" href="/resources/labs/lab13/lab13-solutions.pdf" target="_blank">Solutions PDF ✅</a>
</div>

{: .yellow }
<div markdown="1">
Each lab worksheet will contain several activities, most of which will involve writing math on paper, and some of which will involve running code in a Jupyter Notebook. Lab activities are meant to last an hour, and the second hour of lab is dedicated to starting the homework assignment. To receive credit for a lab, you must show your lab TA your work on both the lab worksheet and homework assignment.

While you must get checked off by your lab TA **individually**, we encourage you to form groups with 1-2 other students to complete the activities together.
</div>

---

## Activities

- [Activity 1: Changing one entry](#activity-1-changing-one-entry)
- [Activity 2: Find the missing eigenvalue](#activity-2-find-the-missing-eigenvalue)
- [Activity 3: Three eigenvectors of one matrix](#activity-3-three-eigenvectors-of-one-matrix)

---

## Activity 1: Changing one entry

The entries <span class="math-inline">\\(a,b,c\\)</span> are fixed, but you don't know their values. Only <span class="math-inline">\\(t\\)</span> varies in the matrix

<div class="math-display">
$$
A_t=\begin{bmatrix}a&t&b\\2&c&1\\0&2&1\end{bmatrix}.\qquad\text{For example, } A_{15}=\begin{bmatrix}a&15&b\\2&c&1\\0&2&1\end{bmatrix}.
$$
</div>

 You are told that <span class="math-inline">\\(\det(A&#95;0)=6\\)</span>.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
What is the cofactor of the entry <span class="math-inline">\\(t\\)</span>?

<details markdown="1"><summary>Solution</summary>

Cross out the first row and the second column. The <span class="math-inline">\\(2\times2\\)</span> matrix left behind has determinant <span class="math-inline">\\(2\cdot1-1\cdot0=2\\)</span>. The signs across the first row are <span class="math-inline">\\(+,-,+\\)</span>, so the cofactor of <span class="math-inline">\\(t\\)</span> is <span class="math-inline">\\(-2\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
Use a cofactor expansion along the first row to find <span class="math-inline">\\(\det(A&#95;t)\\)</span> in terms of <span class="math-inline">\\(t\\)</span>. For which value of <span class="math-inline">\\(t\\)</span> is <span class="math-inline">\\(A&#95;t\\)</span> non-invertible?

<details markdown="1"><summary>Solution</summary>

Expand along the first row:

<div class="math-display">
$$
\det(A_t)=a(c-2)-2t+b(2\cdot2-0\cdot c)=a(c-2)-2t+4b.
$$
</div>

 What can we do with the unknown entries? At <span class="math-inline">\\(t=0\\)</span> this same formula gives <span class="math-inline">\\(a(c-2)+4b=\det(A&#95;0)=6\\)</span>. Substituting gives <span class="math-inline">\\(\det(A&#95;t)=6-2t\\)</span>. The matrix is non-invertible when its determinant is zero, so <span class="math-inline">\\(t=3\\)</span>.
</details>

<div class="math-display">
$$
A_t=\begin{bmatrix}a&t&b\\2&c&1\\0&2&1\end{bmatrix},\qquad \det(A_0)=6.
$$
</div>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
For which two values of <span class="math-inline">\\(t\\)</span> do the columns of <span class="math-inline">\\(A&#95;t\\)</span> span a parallelepiped of volume <span class="math-inline">\\(12\\)</span>? Which value gives a right-handed basis?

<details markdown="1"><summary>Solution</summary>

The volume is the absolute value of the determinant. There are two ways to get volume <span class="math-inline">\\(12\\)</span>:

<div class="math-display">
$$
6-2t=12\quad\Longrightarrow\quad t=-3,\qquad
6-2t=-12\quad\Longrightarrow\quad t=9.
$$
</div>

 The columns form a right-handed basis at <span class="math-inline">\\(t=-3\\)</span>, since the determinant is positive there.
</details>

</div>
</div>

</div>

---

## Activity 2: Find the missing eigenvalue

Consider the matrix

<div class="math-display">
$$
D=\begin{bmatrix}1&4\\2&-1\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
One eigenvalue of <span class="math-inline">\\(D\\)</span> is <span class="math-inline">\\(3\\)</span>. Find one corresponding eigenvector.

<details markdown="1"><summary>Solution</summary>

Write <span class="math-inline">\\(\vec v=\begin{bmatrix}x\\\\y\end{bmatrix}\\)</span>. We want <span class="math-inline">\\(D\vec v=3\vec v\\)</span>, so the first coordinate gives <span class="math-inline">\\(x+4y=3x\\)</span>, or <span class="math-inline">\\(x=2y\\)</span>. Let's try <span class="math-inline">\\(y=1\\)</span> and <span class="math-inline">\\(x=2\\)</span>. Checking both coordinates gives

<div class="math-display">
$$
D\begin{bmatrix}2\\1\end{bmatrix}=\begin{bmatrix}6\\3\end{bmatrix}
=3\begin{bmatrix}2\\1\end{bmatrix}.
$$
</div>

 So <span class="math-inline">\\(\begin{bmatrix}2\\\\1\end{bmatrix}\\)</span> is one corresponding eigenvector.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
What is the second eigenvalue? Find one corresponding eigenvector.

<em>Hint: In yesterday's lecture, what did we say the eigenvalues add up to? What do they multiply to?</em>

<details markdown="1"><summary>Solution</summary>

The eigenvalues add up to the trace, <span class="math-inline">\\(1+(-1)=0\\)</span>. Since one is <span class="math-inline">\\(3\\)</span>, the other must be <span class="math-inline">\\(-3\\)</span>. Their product is <span class="math-inline">\\(-9\\)</span>, which agrees with <span class="math-inline">\\(\det(D)=1(-1)-4(2)\\)</span>.

For the eigenvector, the first coordinate of <span class="math-inline">\\(D\vec v=-3\vec v\\)</span> gives <span class="math-inline">\\(x+4y=-3x\\)</span>, so <span class="math-inline">\\(y=-x\\)</span>. Taking <span class="math-inline">\\(x=1\\)</span> works:

<div class="math-display">
$$
D\begin{bmatrix}1\\-1\end{bmatrix}=\begin{bmatrix}-3\\3\end{bmatrix}
=-3\begin{bmatrix}1\\-1\end{bmatrix}.
$$
</div>

</details>

<div class="math-display">
$$
D=\begin{bmatrix}1&4\\2&-1\end{bmatrix}.
$$
</div>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
What are the eigenvalues of <span class="math-inline">\\(D^2\\)</span>?

<details markdown="1"><summary>Solution</summary>

Applying <span class="math-inline">\\(D\\)</span> twice squares the scale factor: if <span class="math-inline">\\(D\vec v=\lambda\vec v\\)</span>, then <span class="math-inline">\\(D^2\vec v=D(\lambda\vec v)=\lambda^2\vec v\\)</span>. Both <span class="math-inline">\\(3\\)</span> and <span class="math-inline">\\(-3\\)</span> square to <span class="math-inline">\\(9\\)</span>. Could there be any other eigenvalue? Multiplying out settles it:

<div class="math-display">
$$
D^2=
\begin{bmatrix}1&4\\2&-1\end{bmatrix}
\begin{bmatrix}1&4\\2&-1\end{bmatrix}
=\begin{bmatrix}9&0\\0&9\end{bmatrix}=9I.
$$
</div>

 Every nonzero vector gets multiplied by <span class="math-inline">\\(9\\)</span>, so <span class="math-inline">\\(9\\)</span> is the only eigenvalue. It appears twice on the diagonal.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
A classmate claims that every eigenvector of <span class="math-inline">\\(D^2\\)</span> must also be an eigenvector of <span class="math-inline">\\(D\\)</span>. Test the claim using <span class="math-inline">\\(\vec e&#95;1=\begin{bmatrix}1\\\\0\end{bmatrix}\\)</span>.

<details markdown="1"><summary>Solution</summary>

From part (c), <span class="math-inline">\\(D^2\vec e&#95;1=9\vec e&#95;1\\)</span>, so <span class="math-inline">\\(\vec e&#95;1\\)</span> is an eigenvector of <span class="math-inline">\\(D^2\\)</span>. Now apply <span class="math-inline">\\(D\\)</span> just once:

<div class="math-display">
$$
D\vec e_1=\begin{bmatrix}1\\2\end{bmatrix}.
$$
</div>

 Every multiple of <span class="math-inline">\\(\vec e&#95;1\\)</span> has second coordinate zero, but the second coordinate of <span class="math-inline">\\(D\vec e&#95;1\\)</span> is <span class="math-inline">\\(2\\)</span>, not <span class="math-inline">\\(0\\)</span>. So just because <span class="math-inline">\\(\vec e&#95;1\\)</span> is an eigenvector of <span class="math-inline">\\(D^2\\)</span> doesn't mean it's an eigenvector of <span class="math-inline">\\(D\\)</span>.

The converse, however, is true. Every eigenvector of a square matrix <span class="math-inline">\\(A\\)</span> is also an eigenvector of <span class="math-inline">\\(A^2\\)</span>. Suppose <span class="math-inline">\\(A\vec v=\lambda\vec v\\)</span> for a nonzero vector <span class="math-inline">\\(\vec v\\)</span>. Then

<div class="math-display">
$$
A^2\vec v=A(A\vec v)=A(\lambda\vec v)=\lambda(A\vec v)
=\lambda(\lambda\vec v)=\lambda^2\vec v.
$$
</div>

 The same vector <span class="math-inline">\\(\vec v\\)</span> is therefore an eigenvector of <span class="math-inline">\\(A^2\\)</span> with eigenvalue <span class="math-inline">\\(\lambda^2\\)</span>.
</details>

</div>
</div>

</div>

---

## Activity 3: Three eigenvectors of one matrix

Consider the matrix

<div class="math-display">
$$
M=\begin{bmatrix}4&-1&-2\\-1&4&-2\\-2&-2&1\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
You are given that <span class="math-inline">\\(\vec v=\begin{bmatrix}1\\\\1\\\\2\end{bmatrix}\\)</span> is an eigenvector of <span class="math-inline">\\(M\\)</span>. Find its eigenvalue.

<details markdown="1"><summary>Solution</summary>

Multiply by the given vector and look for the scale factor:

<div class="math-display">
$$
M\begin{bmatrix}1\\1\\2\end{bmatrix}
=\begin{bmatrix}4-1-4\\-1+4-4\\-2-2+2\end{bmatrix}
=\begin{bmatrix}-1\\-1\\-2\end{bmatrix}
=-\begin{bmatrix}1\\1\\2\end{bmatrix}.
$$
</div>

 The vector reverses direction and keeps its length. Its eigenvalue is <span class="math-inline">\\(-1\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
You are given that <span class="math-inline">\\(5\\)</span> is an eigenvalue of <span class="math-inline">\\(M\\)</span>. Find one corresponding eigenvector <span class="math-inline">\\(\vec u\\)</span>.

<details markdown="1"><summary>Solution</summary>

We want <span class="math-inline">\\(M\vec u=5\vec u\\)</span>. Write <span class="math-inline">\\(\vec u=\begin{bmatrix}x\\\\y\\\\z\end{bmatrix}\\)</span> and set the corresponding coordinates equal:

<div class="math-display">
$$
\begin{aligned}
4x-y-2z &= 5x,\\
-x+4y-2z &= 5y,\\
-2x-2y+z &= 5z.
\end{aligned}
$$
</div>

 The first two equations each simplify to <span class="math-inline">\\(x+y+2z=0\\)</span>. The third gives <span class="math-inline">\\(-2x-2y-4z=0\\)</span>, which says the same thing. Let's choose <span class="math-inline">\\(z=0\\)</span>. Then <span class="math-inline">\\(x+y=0\\)</span>, so taking <span class="math-inline">\\(x=1\\)</span> gives <span class="math-inline">\\(y=-1\\)</span>. One eigenvector is <span class="math-inline">\\(\vec u=\begin{bmatrix}1\\\\-1\\\\0\end{bmatrix}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
Find a second eigenvector for <span class="math-inline">\\(5\\)</span> that is linearly independent of your <span class="math-inline">\\(\vec u\\)</span> from part (b).

<details markdown="1"><summary>Solution</summary>

We still need <span class="math-inline">\\(x+y+2z=0\\)</span>. Every multiple of our vector from part (b) has <span class="math-inline">\\(z=0\\)</span>, so let's try <span class="math-inline">\\(z=1\\)</span> instead. Now the equation becomes <span class="math-inline">\\(x+y+2=0\\)</span>. Choosing <span class="math-inline">\\(y=0\\)</span> gives <span class="math-inline">\\(x=-2\\)</span>, so a second eigenvector for <span class="math-inline">\\(5\\)</span> is <span class="math-inline">\\(\begin{bmatrix}-2\\\\0\\\\1\end{bmatrix}\\)</span>. Its third coordinate is <span class="math-inline">\\(1\\)</span>, so it is linearly independent of the vector we found in part (b).
</details>
</div>
</div>

</div>

{% endraw %}
