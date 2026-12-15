---
layout: page
title: "Homework 11: Eigenvalues and Eigenvectors"
description: "Homework 11: Eigenvalues and Eigenvectors problems."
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

# Homework 11: Eigenvalues and Eigenvectors

**due** Sunday, December 13th at 11:59PM

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/homeworks/hw11/hw11.pdf" target="_blank">View as PDF ✏️</a>
<a class="btn btn-info assignment-pdf-button" href="/resources/homeworks/hw11/hw11-solutions.pdf" target="_blank">Solutions PDF ✅</a>
</div>

{: .yellow }
<div markdown="1">
Write your solutions to the following problems either by writing them on a piece of paper or on a tablet and scanning your answers as a PDF. Note that you are not allowed to use LaTeX, Google Docs, or any other digital document creation software to type your answers. Homeworks are due to Pensive by 11:59PM on the due date. See the [syllabus](https://math124.org/syllabus/#homework) for details on the slip day policy.

Homework will be evaluated not only on the correctness of your answers, but on your ability to present your ideas clearly and logically. You should always explain and justify your conclusions, using sound reasoning. Your goal should be to convince the reader of your assertions. If a question does not require explanation, it will be explicitly stated.

Before proceeding, make sure you're familiar with the [collaboration policy](https://math124.org/syllabus/#collaboration-and-generative-ai-policy).
</div>

---

## Problems

- [Problem 1: Homework 10 Solutions Review](#problem-1-homework-10-solutions-review-6-pts)
- [Problem 2: Basics](#problem-2-basics-24-pts)
- [Problem 3: Finding eigenvalues efficiently](#problem-3-finding-eigenvalues-efficiently-15-pts)
- [Problem 4: Complex eigenvalues](#problem-4-complex-eigenvalues-15-pts)
- [Problem 5: Adjacency matrices](#problem-5-adjacency-matrices-16-pts)
- [Problem 6: Symmetric matrices](#problem-6-symmetric-matrices-24-pts)

---

Total Points: <span class="math-inline">\\(6+24+15+15+16+24=100\\)</span>.

---

## Problem 1: Homework 10 Solutions Review (6 pts)

Review [the solutions to Homework 10](https://math124.org/resources/homeworks/hw10/). Pick **two problem parts** (for example, Problem 3a and Problem 5b) from Homework 10 in which your solutions have the most room for improvement, i.e., where they have unsound reasoning, could be significantly more efficient or clearer, etc. **Include a screenshot of your solution to each problem part**, and in a few sentences, explain what was deficient and how it could be fixed.

Alternatively, if you think one of your solutions is significantly better than the posted one, copy it here and explain why you think it is better. If you didn't do Homework 10, choose two problem parts from it that look challenging to you, and in a few sentences, explain the key ideas behind their solutions in your own words.

---

## Problem 2: Basics (24 pts)

<em>Read: <a href="https://notes.math124.org/ch09/09-01/">Chapter 9.1</a>, <a href="https://notes.math124.org/ch09/09-02/">Chapter 9.2</a></em>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(9 pts) Find all eigenvalues of <span class="math-inline">\\(A=\begin{bmatrix}4&amp;-2\\\\1&amp;1\end{bmatrix}\\)</span>. For each eigenvalue, find one corresponding eigenvector.

<details markdown="1"><summary>Solution</summary>

**Using the characteristic polynomial.** First, let's find the values of <span class="math-inline">\\(\lambda\\)</span> for which <span class="math-inline">\\(\det(A-\lambda I)=0\\)</span>. Subtracting <span class="math-inline">\\(\lambda I\\)</span> from <span class="math-inline">\\(A\\)</span> gives

<div class="math-display">
$$
A-\lambda I
=\begin{bmatrix}4&-2\\1&1\end{bmatrix}
 -\begin{bmatrix}\lambda&0\\0&\lambda\end{bmatrix}
=\begin{bmatrix}4-\lambda&-2\\1&1-\lambda\end{bmatrix}.
$$
</div>

 Now take the determinant, multiply out, and factor:

<div class="math-display">
$$
\begin{aligned}
\det(A-\lambda I)
&=(4-\lambda)(1-\lambda)-(-2)(1)\\
&=4-4\lambda-\lambda+\lambda^2+2\\
&=\lambda^2-5\lambda+6=(\lambda-2)(\lambda-3).
\end{aligned}
$$
</div>

 Setting this equal to zero gives <span class="math-inline">\\(\boxed{\lambda=2,3}\\)</span>.

**Using the trace and determinant.** What two numbers add to the trace of <span class="math-inline">\\(A\\)</span> and multiply to its determinant? We need

<div class="math-display">
$$
\lambda_1+\lambda_2=\operatorname{tr}(A)=4+1=5,
\qquad
\lambda_1\lambda_2=\det(A)=4(1)-(-2)(1)=6.
$$
</div>

 The factor pairs of <span class="math-inline">\\(6\\)</span> are <span class="math-inline">\\(1\\)</span> and <span class="math-inline">\\(6\\)</span>, or <span class="math-inline">\\(2\\)</span> and <span class="math-inline">\\(3\\)</span>, if we try positive integers. The second pair works: <span class="math-inline">\\(2+3=5\\)</span> and <span class="math-inline">\\(2\cdot3=6\\)</span>. That gives us both eigenvalues.

**Finding the eigenvectors.** For each <span class="math-inline">\\(\lambda\\)</span>, we need a nonzero vector <span class="math-inline">\\(\vec v=\begin{bmatrix}a\\\\b\end{bmatrix}\\)</span> that solves <span class="math-inline">\\((A-\lambda I)\vec v=\vec 0\\)</span>.

-   For <span class="math-inline">\\(\lambda=2\\)</span>, plug in <span class="math-inline">\\(2\\)</span> for <span class="math-inline">\\(\lambda\\)</span>:

<div class="math-display">
$$
(A-2I)\vec v=\begin{bmatrix}2&-2\\1&-1\end{bmatrix}\begin{bmatrix}a\\b\end{bmatrix}
    =\begin{bmatrix}0\\0\end{bmatrix}.
$$
</div>

 The rows tell us <span class="math-inline">\\(2a-2b=0\\)</span> and <span class="math-inline">\\(a-b=0\\)</span>. Both say <span class="math-inline">\\(a=b\\)</span>, so we can choose any nonzero <span class="math-inline">\\(b\\)</span>. Taking <span class="math-inline">\\(b=1\\)</span> gives <span class="math-inline">\\(a=1\\)</span> and the eigenvector <span class="math-inline">\\(\boxed{\begin{bmatrix}1\\\\1\end{bmatrix}}\\)</span>.

-   For <span class="math-inline">\\(\lambda=3\\)</span>, we get

<div class="math-display">
$$
(A-3I)\vec v=\begin{bmatrix}1&-2\\1&-2\end{bmatrix}\begin{bmatrix}a\\b\end{bmatrix}
    =\begin{bmatrix}0\\0\end{bmatrix}.
$$
</div>

 This time both rows say <span class="math-inline">\\(a-2b=0\\)</span>, or <span class="math-inline">\\(a=2b\\)</span>. Taking <span class="math-inline">\\(b=1\\)</span> gives the eigenvector <span class="math-inline">\\(\boxed{\begin{bmatrix}2\\\\1\end{bmatrix}}\\)</span>. We can check it in the original equation: <span class="math-inline">\\(A\begin{bmatrix}2\\\\1\end{bmatrix}=\begin{bmatrix}8-2\\\\2+1\end{bmatrix}=3\begin{bmatrix}2\\\\1\end{bmatrix}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(15 pts) Find all eigenvalues of <span class="math-inline">\\(B=\begin{bmatrix}1&amp;3&amp;0\\\\3&amp;1&amp;4\\\\0&amp;4&amp;1\end{bmatrix}\\)</span>. **For the largest eigenvalue only**, find one eigenvector.

<em>Hint: One of <span class="math-inline">\\(B\\)</span>'s eigenvalues is <span class="math-inline">\\(1\\)</span>.</em>

<details markdown="1"><summary>Solution</summary>

**Using the characteristic polynomial.** Again, subtract <span class="math-inline">\\(\lambda\\)</span> from each diagonal entry. All three diagonal entries of <span class="math-inline">\\(B\\)</span> are <span class="math-inline">\\(1\\)</span>, so

<div class="math-display">
$$
B-\lambda I=
\begin{bmatrix}1-\lambda&3&0\\3&1-\lambda&4\\0&4&1-\lambda\end{bmatrix}.
$$
</div>

 Let's expand along the first row. The signs across that row are <span class="math-inline">\\(+,-,+\\)</span>, and the last entry is zero:

<div class="math-display">
$$
\begin{aligned}
\det(B-\lambda I)
&=(1-\lambda)\begin{vmatrix}1-\lambda&4\\4&1-\lambda\end{vmatrix}
-3\begin{vmatrix}3&4\\0&1-\lambda\end{vmatrix}\\
&=(1-\lambda)\big((1-\lambda)(1-\lambda)-16\big)-3\big(3(1-\lambda)-0\big)\\
&=(1-\lambda)(\lambda^2-2\lambda-15)-9(1-\lambda).
\end{aligned}
$$
</div>

 Both terms have the factor <span class="math-inline">\\(1-\lambda\\)</span> we expected from the hint. Factoring it out gives

<div class="math-display">
$$
(1-\lambda)(\lambda^2-2\lambda-15-9)
=(1-\lambda)(\lambda^2-2\lambda-24)
=(1-\lambda)(\lambda-6)(\lambda+4).
$$
</div>

 The determinant is zero when <span class="math-inline">\\(\boxed{\lambda=1,6,-4}\\)</span>.

**Using the trace and determinant.** The hint gives us one eigenvalue, <span class="math-inline">\\(1\\)</span>. Let's call the other two <span class="math-inline">\\(\lambda&#95;2\\)</span> and <span class="math-inline">\\(\lambda&#95;3\\)</span>. For the trace, add the three diagonal entries. For the determinant, expand along the first row of <span class="math-inline">\\(B\\)</span>:

<div class="math-display">
$$
\operatorname{tr}(B)=1+1+1=3,\qquad
\det(B)=1\big(1(1)-4(4)\big)-3\big(3(1)-4(0)\big)=-15-9=-24.
$$
</div>

 The three eigenvalues must add to <span class="math-inline">\\(3\\)</span> and multiply to <span class="math-inline">\\(-24\\)</span>. With the known eigenvalue plugged in, this gives

<div class="math-display">
$$
1+\lambda_2+\lambda_3=3\quad\Longrightarrow\quad \lambda_2+\lambda_3=2,
\qquad
1\cdot\lambda_2\lambda_3=-24\quad\Longrightarrow\quad\lambda_2\lambda_3=-24.
$$
</div>

 Use the sum to write <span class="math-inline">\\(\lambda&#95;3=2-\lambda&#95;2\\)</span>. Substituting into the product gives

<div class="math-display">
$$
\lambda_2(2-\lambda_2)=-24\quad\Longrightarrow\quad
\lambda_2^2-2\lambda_2-24=0\quad\Longrightarrow\quad
(\lambda_2-6)(\lambda_2+4)=0.
$$
</div>

 If <span class="math-inline">\\(\lambda&#95;2=6\\)</span>, then <span class="math-inline">\\(\lambda&#95;3=2-6=-4\\)</span>. If <span class="math-inline">\\(\lambda&#95;2=-4\\)</span>, then <span class="math-inline">\\(\lambda&#95;3=2-(-4)=6\\)</span>. Either way, the eigenvalues are <span class="math-inline">\\(\boxed{1,6,-4}\\)</span>.

**Finding an eigenvector for the largest eigenvalue.** The largest eigenvalue is <span class="math-inline">\\(6\\)</span>. Write <span class="math-inline">\\(a,b,c\\)</span> for the entries of <span class="math-inline">\\(\vec v\\)</span>. The equation <span class="math-inline">\\((B-6I)\vec v=\vec 0\\)</span> gives

<div class="math-display">
$$
\begin{bmatrix}-5&3&0\\3&-5&4\\0&4&-5\end{bmatrix}
\begin{bmatrix}a\\b\\c\end{bmatrix}=\begin{bmatrix}0\\0\\0\end{bmatrix}
\quad\Longrightarrow\quad
\begin{cases}-5a+3b=0,\\3a-5b+4c=0,\\4b-5c=0.\end{cases}
$$
</div>

 The first equation gives <span class="math-inline">\\(a=3b/5\\)</span>, and the third gives <span class="math-inline">\\(c=4b/5\\)</span>. Let's choose <span class="math-inline">\\(b=5\\)</span> to avoid fractions. Then <span class="math-inline">\\(a=3\\)</span> and <span class="math-inline">\\(c=4\\)</span>, and the second equation checks out: <span class="math-inline">\\(3(3)-5(5)+4(4)=0\\)</span>. One eigenvector is <span class="math-inline">\\(\boxed{\begin{bmatrix}3\\\\5\\\\4\end{bmatrix}}\\)</span>.
</details>

</div>
</div>

</div>

---

## Problem 3: Finding eigenvalues efficiently (15 pts)

<em>Read: <a href="https://notes.math124.org/ch09/09-01/">Chapter 9.1</a>, <a href="https://notes.math124.org/ch09/09-02/">Chapter 9.2</a></em>

Find the eigenvalues of each matrix, counting repeats. **You do not need to find any eigenvectors.**

<em>Hint: All of these can be done relatively quickly; try and spot patterns, rather than resorting to the characteristic polynomial.</em>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(3 pts)
<span class="math-inline">\\(\displaystyle A=\begin{bmatrix}3&amp;0&amp;0\\\\0&amp;4&amp;0\\\\0&amp;0&amp;4\end{bmatrix}\\)</span>

<details markdown="1"><summary>Solution</summary>

<span class="math-inline">\\(A-\lambda I\\)</span> is diagonal, so its determinant is the product of its diagonal entries, <span class="math-inline">\\((3-\lambda)(4-\lambda)^2\\)</span>. The factor <span class="math-inline">\\(4-\lambda\\)</span> appears twice, so our list is <span class="math-inline">\\(\boxed{3,4,4}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(3 pts)
<span class="math-inline">\\(\displaystyle A=\begin{bmatrix}3&amp;1\\\\0&amp;3\end{bmatrix}\\)</span>

<details markdown="1"><summary>Solution</summary>

The <span class="math-inline">\\(1\\)</span> above the diagonal gets multiplied by <span class="math-inline">\\(0\\)</span> when we take the determinant: <span class="math-inline">\\((3-\lambda)^2-1(0)=(3-\lambda)^2\\)</span>. So the eigenvalues are <span class="math-inline">\\(\boxed{3,3}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(3 pts)
<span class="math-inline">\\(\displaystyle A=\begin{bmatrix}2&amp;0&amp;0\\\\-1&amp;2&amp;0\\\\4&amp;1&amp;3\end{bmatrix}\\)</span>

<details markdown="1"><summary>Solution</summary>

Here <span class="math-inline">\\(A-\lambda I\\)</span> is lower triangular. Its determinant is still the product of the diagonal entries, <span class="math-inline">\\((2-\lambda)^2(3-\lambda)\\)</span>, so the eigenvalues are <span class="math-inline">\\(\boxed{2,2,3}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(6 pts)
<span class="math-inline">\\(\displaystyle A=\begin{bmatrix}2&amp;1&amp;0&amp;0\\\\1&amp;2&amp;0&amp;0\\\\0&amp;0&amp;3&amp;0\\\\0&amp;0&amp;0&amp;5\end{bmatrix}\\)</span>

<details markdown="1"><summary>Solution</summary>

Expand <span class="math-inline">\\(\det(A-\lambda I)\\)</span> along the last row to get a factor of <span class="math-inline">\\(5-\lambda\\)</span>. The last row of the remaining <span class="math-inline">\\(3\times3\\)</span> matrix gives a factor of <span class="math-inline">\\(3-\lambda\\)</span>. What's left is the top-left <span class="math-inline">\\(2\times2\\)</span> determinant:

<div class="math-display">
$$
\begin{vmatrix}2-\lambda&1\\1&2-\lambda\end{vmatrix}
=(2-\lambda)^2-1=\lambda^2-4\lambda+3=(\lambda-1)(\lambda-3).
$$
</div>

 So the four eigenvalues are <span class="math-inline">\\(\boxed{1,3,3,5}\\)</span>. One <span class="math-inline">\\(3\\)</span> came from the <span class="math-inline">\\(2\times2\\)</span> block and the other came from the third diagonal entry.
</details>

</div>
</div>

</div>

---

## Problem 4: Complex eigenvalues (15 pts)

<em>Read: <a href="https://notes.math124.org/ch09/09-02/">Chapter 9.2</a>, <a href="https://notes.math124.org/ch01/01-03/">Chapter 1.3</a></em>

Consider the matrix

<div class="math-display">
$$
A=\begin{bmatrix}3&-4\\4&3\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(6 pts) Find the characteristic polynomial, <span class="math-inline">\\(p(\lambda)\\)</span>, and find all eigenvalues of <span class="math-inline">\\(A\\)</span>. You may need to use the quadratic formula. Write each answer in the form <span class="math-inline">\\(a+bi\\)</span>, where <span class="math-inline">\\(i^2=-1\\)</span>. See Chapter 1.3 for a review of complex numbers.

<details markdown="1"><summary>Solution</summary>

Subtracting <span class="math-inline">\\(\lambda\\)</span> from each diagonal entry gives

<div class="math-display">
$$
p(\lambda)=\det\begin{bmatrix}3-\lambda&-4\\4&3-\lambda\end{bmatrix}
=(3-\lambda)^2-(-4)(4)=\boxed{\lambda^2-6\lambda+25}.
$$
</div>

 To find the eigenvalues, set this equal to zero. Applying the quadratic formula gives

<div class="math-display">
$$
\lambda=\frac{6\pm\sqrt{(-6)^2-4(1)(25)}}{2}
=\frac{6\pm\sqrt{-64}}{2}=\frac{6\pm 8i}{2}.
$$
</div>

 So the two eigenvalues are <span class="math-inline">\\(\boxed{3+4i}\\)</span> and <span class="math-inline">\\(\boxed{3-4i}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) We say the **complex conjugate** of <span class="math-inline">\\(z=a+bi\\)</span> is <span class="math-inline">\\(\overline z=a-bi\\)</span>. The **magnitude** of <span class="math-inline">\\(z\\)</span> is <span class="math-inline">\\(|z|=\sqrt{a^2+b^2}\\)</span>. Let <span class="math-inline">\\(\lambda&#95;1\\)</span> be the eigenvalue with positive imaginary part and <span class="math-inline">\\(\lambda&#95;2\\)</span> the other eigenvalue. Find <span class="math-inline">\\(\overline{\lambda&#95;1}\\)</span>, <span class="math-inline">\\(\overline{\lambda&#95;2}\\)</span>, <span class="math-inline">\\(|\lambda&#95;1|\\)</span>, and <span class="math-inline">\\(|\lambda&#95;2|\\)</span>.

<details markdown="1"><summary>Solution</summary>

From part (a), <span class="math-inline">\\(\lambda&#95;1=3+4i\\)</span> and <span class="math-inline">\\(\lambda&#95;2=3-4i\\)</span>. Taking the conjugate changes the sign of the imaginary part, so <span class="math-inline">\\(\boxed{\overline{\lambda&#95;1}=3-4i}\\)</span> and <span class="math-inline">\\(\boxed{\overline{\lambda&#95;2}=3+4i}\\)</span>. For the magnitudes, we get

<div class="math-display">
$$
|\lambda_1|=\sqrt{3^2+4^2}=\boxed{5},\qquad
|\lambda_2|=\sqrt{3^2+(-4)^2}=\boxed{5}.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) Now consider a different matrix, <span class="math-inline">\\(C=\begin{bmatrix}0&amp;0&amp;1\\\\1&amp;0&amp;0\\\\0&amp;1&amp;0\end{bmatrix}\\)</span>.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Write out <span class="math-inline">\\(C-\lambda I\\)</span> and expand its determinant along the first row. What equation does this give you for <span class="math-inline">\\(\lambda^3\\)</span> if <span class="math-inline">\\(\lambda\\)</span> is an eigenvalue?

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Multiply out <span class="math-inline">\\((\lambda-1)(\lambda^2+\lambda+1)\\)</span>. Use this to factor the equation from (i) and identify one real eigenvalue.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(iii)</div>
<div class="assignment-enumeration-content" markdown="1">

Use the quadratic formula to find the other two eigenvalues. The three numbers you found are called the **cube roots of unity** because cubing any one of them gives <span class="math-inline">\\(1\\)</span>.

</div></li>
</ol>

<details markdown="1"><summary>Solution</summary>

(i) The diagonal entries of <span class="math-inline">\\(C\\)</span> are all zero, so the diagonal entries of <span class="math-inline">\\(C-\lambda I\\)</span> are all <span class="math-inline">\\(-\lambda\\)</span>. The first and third terms in the first-row expansion both have a plus sign:

<div class="math-display">
$$
\det\begin{bmatrix}-\lambda&0&1\\1&-\lambda&0\\0&1&-\lambda\end{bmatrix}
=(-\lambda)\det\begin{bmatrix}-\lambda&0\\1&-\lambda\end{bmatrix}
+1\det\begin{bmatrix}1&-\lambda\\0&1\end{bmatrix}
=(-\lambda)(\lambda^2)+1.
$$
</div>

 Setting this equal to zero gives <span class="math-inline">\\(1-\lambda^3=0\\)</span>, so <span class="math-inline">\\(\boxed{\lambda^3=1}\\)</span>.

(ii) Multiplying out gives <span class="math-inline">\\(\lambda^3+\lambda^2+\lambda-\lambda^2-\lambda-1=\lambda^3-1\\)</span>. So we can write the equation as <span class="math-inline">\\((\lambda-1)(\lambda^2+\lambda+1)=0\\)</span>. The first factor gives <span class="math-inline">\\(\boxed{\lambda=1}\\)</span>.

(iii) For the second factor to be zero, we need <span class="math-inline">\\(\lambda^2+\lambda+1=0\\)</span>. The quadratic formula gives

<div class="math-display">
$$
\lambda=\frac{-1\pm\sqrt{1^2-4(1)(1)}}{2}
=\frac{-1\pm\sqrt{-3}}{2}
=\boxed{-\frac12\pm\frac{\sqrt{3}}{2}i}.
$$
</div>

</details>

</div>
</div>

</div>

---

## Problem 5: Adjacency matrices (16 pts)

<em>Read: <a href="https://notes.math124.org/ch09/09-03/">Chapter 9.3</a></em>

Each night, a Wolverine decides where to spend the next day: the Diag, Zingerman's, or the Big House. It can visit a different spot or stay where it is. Number the three spots 1, 2, and 3 in that order. The entry in row <span class="math-inline">\\(i\\)</span>, column <span class="math-inline">\\(j\\)</span> of the adjacency matrix <span class="math-inline">\\(T\\)</span> is the probability that the Wolverine goes from spot <span class="math-inline">\\(j\\)</span> to spot <span class="math-inline">\\(i\\)</span> overnight.

<div class="math-display">
$$
T=\begin{bmatrix}0.6&0.2&0.1\\0.3&0.7&0.3\\0.1&0.1&0.6\end{bmatrix},
\qquad \vec p_{k+1}=T\vec p_k.
$$
</div>

 For example, if the Wolverine is at Zingerman's today, there is a <span class="math-inline">\\(0.2\\)</span> chance it will be at the Diag tomorrow. The entries of <span class="math-inline">\\(\vec p&#95;k\\)</span> give the probabilities of being at the Diag, Zingerman's, and the Big House, respectively, after <span class="math-inline">\\(k\\)</span> nights.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(6 pts) Suppose the Wolverine starts at the Big House, meaning <span class="math-inline">\\(\vec p&#95;0=\begin{bmatrix}0\\\\0\\\\1\end{bmatrix}\\)</span>. Find <span class="math-inline">\\(\vec p&#95;1\\)</span> and <span class="math-inline">\\(\vec p&#95;2\\)</span> by hand.

<details markdown="1"><summary>Solution</summary>

Multiplying <span class="math-inline">\\(T\\)</span> by <span class="math-inline">\\(\vec p&#95;0\\)</span> picks out the third column of <span class="math-inline">\\(T\\)</span>. That column tells us where the Wolverine can go from the Big House.

<div class="math-display">
$$
\vec p_1=T\vec p_0=
\begin{bmatrix}0.6&0.2&0.1\\0.3&0.7&0.3\\0.1&0.1&0.6\end{bmatrix}
\begin{bmatrix}0\\0\\1\end{bmatrix}=\boxed{\begin{bmatrix}0.1\\0.3\\0.6\end{bmatrix}}.
$$
</div>

 After the first night, the Wolverine could be at any of the three spots. For example, to find the probability that it ends up at the Diag after two nights, we add up the contributions from all three possible starting spots on the second night. That's the first row of this product:

<div class="math-display">
$$
\vec p_2=T\vec p_1
=\begin{bmatrix}
0.6(0.1)+0.2(0.3)+0.1(0.6)\\
0.3(0.1)+0.7(0.3)+0.3(0.6)\\
0.1(0.1)+0.1(0.3)+0.6(0.6)
\end{bmatrix}=\boxed{\begin{bmatrix}0.18\\0.42\\0.40\end{bmatrix}}.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(10 pts) Find a probability vector <span class="math-inline">\\(\vec s\\)</span> that stays the same after one step. Use <span class="math-inline">\\(T\vec s=\vec s\\)</span> and the fact that its entries sum to one. Where does the Wolverine spend most of its time in the long run?

<details markdown="1"><summary>Solution</summary>

Let <span class="math-inline">\\(d\\)</span>, <span class="math-inline">\\(z\\)</span>, and <span class="math-inline">\\(h\\)</span> be the probabilities of being at the Diag, Zingerman's, and the Big House. We want these probabilities to be the same tomorrow as they are today. In other words,

<div class="math-display">
$$
\underbrace{\begin{bmatrix}0.6&0.2&0.1\\0.3&0.7&0.3\\0.1&0.1&0.6\end{bmatrix}}_{T}
\underbrace{\begin{bmatrix}d\\z\\h\end{bmatrix}}_{\vec s}
=\begin{bmatrix}d\\z\\h\end{bmatrix}.
$$
</div>

 Multiplying out gives the first three equations below. The fourth comes from the fact that the Wolverine has to be at one of the three spots.

<div class="math-display">
$$
\begin{aligned}
0.6d+0.2z+0.1h&=d,\\
0.3d+0.7z+0.3h&=z,\\
0.1d+0.1z+0.6h&=h,\\
d+z+h&=1.
\end{aligned}
$$
</div>

 Where should we start? In the second equation, <span class="math-inline">\\(d\\)</span> and <span class="math-inline">\\(h\\)</span> both have a coefficient of <span class="math-inline">\\(0.3\\)</span>. Subtract <span class="math-inline">\\(0.7z\\)</span> from both sides and divide by <span class="math-inline">\\(0.3\\)</span>:

<div class="math-display">
$$
0.3d+0.3h=0.3z \quad\Longrightarrow\quad d+h=z.
$$
</div>

 So the Wolverine is just as likely to be at Zingerman's as it is to be at the other two spots combined! Replace <span class="math-inline">\\(d+h\\)</span> with <span class="math-inline">\\(z\\)</span> in the equation <span class="math-inline">\\(d+h+z=1\\)</span>. This gives <span class="math-inline">\\(2z=1\\)</span>, so <span class="math-inline">\\(z=1/2\\)</span>.

Now look at the third equation. Subtracting <span class="math-inline">\\(0.6h\\)</span> from both sides gives

<div class="math-display">
$$
0.1d+0.1z=0.4h \quad\Longrightarrow\quad d+z=4h.
$$
</div>

 Putting this into <span class="math-inline">\\(d+z+h=1\\)</span> gives <span class="math-inline">\\(4h+h=1\\)</span>, so <span class="math-inline">\\(h=1/5\\)</span>. The remaining probability is

<div class="math-display">
$$
d=1-z-h=1-\frac12-\frac15=\frac{3}{10}.
$$
</div>

 We can check the unused first equation: <span class="math-inline">\\(0.6(0.3)+0.2(0.5)+0.1(0.2)=0.18+0.10+0.02=0.30\\)</span>, as required.

Putting the probabilities back in their original order gives

<div class="math-display">
$$
\boxed{\vec s=\begin{bmatrix}3/10\\1/2\\1/5\end{bmatrix}}.
$$
</div>

 Every entry of <span class="math-inline">\\(T\\)</span> is positive, so these are also the long-run fractions of time at each spot. The largest entry is the second one: the Wolverine spends half its days at **Zingerman's**.
</details>

</div>
</div>

</div>

---

## Problem 6: Symmetric matrices (24 pts)

<em>Review: <a href="{{ '/resources/worksheets/lec27-worksheet.pdf' | relative_url }}#page=3">Lecture 27 worksheet, Activity 2 (Symmetric matrices)</a></em>

Consider the symmetric matrix <span class="math-inline">\\(S=\begin{bmatrix}1&amp;3\\\\3&amp;1\end{bmatrix}\\)</span>. Below, we see what happens to the unit square when we multiply each of its corners by <span class="math-inline">\\(S\\)</span>. The arrows on the left are <span class="math-inline">\\(\vec e&#95;1=\begin{bmatrix}1\\\\0\end{bmatrix}\\)</span> and <span class="math-inline">\\(\vec e&#95;2=\begin{bmatrix}0\\\\1\end{bmatrix}\\)</span>.

<div style="text-align: center;">
<img src="imgs/hw11-plot-01.png" alt="Coordinate diagram" class="assignment-vector-plot">
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(8 pts) Find both eigenvalues of <span class="math-inline">\\(S\\)</span>. For each eigenvalue, find a **unit eigenvector** (i.e., an eigenvector with length 1).

<details markdown="1"><summary>Solution</summary>

Subtracting <span class="math-inline">\\(\lambda\\)</span> from each diagonal entry gives the characteristic polynomial

<div class="math-display">
$$
p_S(\lambda)=\begin{vmatrix}1-\lambda&3\\3&1-\lambda\end{vmatrix}
=(1-\lambda)^2-9=\lambda^2-2\lambda-8=(\lambda-4)(\lambda+2).
$$
</div>

 Setting this equal to zero gives <span class="math-inline">\\(\lambda&#95;1=4\\)</span> and <span class="math-inline">\\(\lambda&#95;2=-2\\)</span>. To find the vectors that go with them, write <span class="math-inline">\\(\vec v=\begin{bmatrix}a\\\\b\end{bmatrix}\\)</span>.

-   For <span class="math-inline">\\(\lambda&#95;1=4\\)</span>, the equation <span class="math-inline">\\((S-4I)\vec v=\vec 0\\)</span> gives <span class="math-inline">\\(-3a+3b=0\\)</span> and <span class="math-inline">\\(3a-3b=0\\)</span>. Both say <span class="math-inline">\\(b=a\\)</span>, so taking <span class="math-inline">\\(a=1\\)</span> gives <span class="math-inline">\\(\begin{bmatrix}1\\\\1\end{bmatrix}\\)</span>.

-   For <span class="math-inline">\\(\lambda&#95;2=-2\\)</span>, we use <span class="math-inline">\\(S-(-2)I=S+2I\\)</span>. Both rows of <span class="math-inline">\\((S+2I)\vec v=\vec 0\\)</span> give <span class="math-inline">\\(3a+3b=0\\)</span>. This time <span class="math-inline">\\(b=-a\\)</span>, so taking <span class="math-inline">\\(b=1\\)</span> gives <span class="math-inline">\\(\begin{bmatrix}-1\\\\1\end{bmatrix}\\)</span>.

Each vector has length <span class="math-inline">\\(\sqrt{2}\\)</span>. Dividing each one by its length gives unit eigenvectors

<div class="math-display">
$$
\boxed{\vec v_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix}
\quad (\lambda_1=4),\qquad
\vec v_2=\frac{1}{\sqrt{2}}\begin{bmatrix}-1\\1\end{bmatrix}
\quad (\lambda_2=-2).}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(8 pts) Put your unit eigenvectors from part (a) into the columns of <span class="math-inline">\\(Q\\)</span>, and put the corresponding eigenvalues on the diagonal of <span class="math-inline">\\(\Lambda\\)</span> in the same order:

<div class="math-display">
$$
Q=\begin{bmatrix}|&|\\\vec v_1&\vec v_2\\|&|\end{bmatrix},
\qquad
\Lambda=\begin{bmatrix}\lambda_1&0\\0&\lambda_2\end{bmatrix}.
$$
</div>

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

What are the columns of <span class="math-inline">\\(SQ\\)</span>? What are the columns of <span class="math-inline">\\(Q\Lambda\\)</span>? Use your answers to explain why <span class="math-inline">\\(SQ=Q\Lambda\\)</span>.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

What property of <span class="math-inline">\\(Q\\)</span> lets us write <span class="math-inline">\\(Q^{-1}=Q^T\\)</span>? Starting with <span class="math-inline">\\(SQ=Q\Lambda\\)</span>, show how to get <span class="math-inline">\\(S=Q\Lambda Q^T\\)</span>.

</div></li>
</ol>

<details markdown="1"><summary>Solution</summary>

(i) To find the first column of <span class="math-inline">\\(SQ\\)</span>, multiply <span class="math-inline">\\(S\\)</span> by the first column of <span class="math-inline">\\(Q\\)</span>. That's <span class="math-inline">\\(S\vec v&#95;1\\)</span>, which we already know is <span class="math-inline">\\(4\vec v&#95;1\\)</span> from part (a). The second column is <span class="math-inline">\\(S\vec v&#95;2=-2\vec v&#95;2\\)</span>.

What about <span class="math-inline">\\(Q\Lambda\\)</span>? Each column of <span class="math-inline">\\(\Lambda\\)</span> tells us how much of each column of <span class="math-inline">\\(Q\\)</span> to take. The two columns of <span class="math-inline">\\(Q\Lambda\\)</span> are

<div class="math-display">
$$
Q\begin{bmatrix}4\\0\end{bmatrix}=4\vec v_1+0\vec v_2=4\vec v_1,
\qquad
Q\begin{bmatrix}0\\-2\end{bmatrix}=0\vec v_1-2\vec v_2=-2\vec v_2.
$$
</div>

 Both products have first column <span class="math-inline">\\(4\vec v&#95;1\\)</span> and second column <span class="math-inline">\\(-2\vec v&#95;2\\)</span>, so <span class="math-inline">\\(SQ=Q\Lambda\\)</span>.

(ii) Both columns of <span class="math-inline">\\(Q\\)</span> have length 1, and their dot product is <span class="math-inline">\\(\frac12(-1+1)=0\\)</span>. Since <span class="math-inline">\\(Q\\)</span> is square with orthonormal columns, <span class="math-inline">\\(Q^{-1}=Q^T\\)</span>. Multiply both sides of <span class="math-inline">\\(SQ=Q\Lambda\\)</span> *on the right* by <span class="math-inline">\\(Q^T\\)</span>:

<div class="math-display">
$$
(SQ)Q^T=(Q\Lambda)Q^T \quad\Longrightarrow\quad
S\underbrace{(QQ^T)}_{I}=Q\Lambda Q^T \quad\Longrightarrow\quad \boxed{S=Q\Lambda Q^T}.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(8 pts) In words, explain what happens to a vector <span class="math-inline">\\(\vec x\in\mathbb R^2\\)</span> when we multiply it by <span class="math-inline">\\(Q\Lambda Q^T\\)</span>. Work from right to left.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

What do the two entries of <span class="math-inline">\\(Q^T\vec x\\)</span> tell us about <span class="math-inline">\\(\vec x\\)</span>?

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

What does <span class="math-inline">\\(\Lambda\\)</span> do to each of those two entries?

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(iii)</div>
<div class="assignment-enumeration-content" markdown="1">

What does <span class="math-inline">\\(Q\\)</span> do with the result? Describe what happened to the part of <span class="math-inline">\\(\vec x\\)</span> along each eigenvector.

</div></li>
</ol>

<details markdown="1"><summary>Solution</summary>

(i) How much of each eigenvector do we need to make <span class="math-inline">\\(\vec x\\)</span>? Say <span class="math-inline">\\(\vec x=a\vec v&#95;1+b\vec v&#95;2\\)</span>. Writing this as a matrix product lets us solve for those two amounts:

<div class="math-display">
$$
\vec x=Q\begin{bmatrix}a\\b\end{bmatrix}
\quad\Longrightarrow\quad
Q^T\vec x=\underbrace{Q^TQ}_{I}\begin{bmatrix}a\\b\end{bmatrix}=\begin{bmatrix}a\\b\end{bmatrix}.
$$
</div>

 The first entry tells us how much of <span class="math-inline">\\(\vec v&#95;1\\)</span> to take, and the second tells us how much of <span class="math-inline">\\(\vec v&#95;2\\)</span> to take, to create <span class="math-inline">\\(\vec x\\)</span>.

(ii) <span class="math-inline">\\(\Lambda\\)</span> scales those amounts by their respective eigenvalues. Multiplying <span class="math-inline">\\(\begin{bmatrix}a\\\\b\end{bmatrix}\\)</span> by <span class="math-inline">\\(\Lambda\\)</span> gives <span class="math-inline">\\(\begin{bmatrix}4a\\\\-2b\end{bmatrix}\\)</span>.

(iii) <span class="math-inline">\\(Q\\)</span> builds a vector using the new amounts: <span class="math-inline">\\(S\vec x=4a\vec v&#95;1-2b\vec v&#95;2\\)</span>. The part along <span class="math-inline">\\(\vec v&#95;1\\)</span> is four times as long. The part along <span class="math-inline">\\(\vec v&#95;2\\)</span> is twice as long and points the other way.
</details>

The **spectral theorem** tells us that every real symmetric matrix has an orthonormal basis of eigenvectors. This lets us write any <span class="math-inline">\\(\vec x\\)</span> as a linear combination of those eigenvectors. To find <span class="math-inline">\\(S\vec x\\)</span>, multiply the amount of each eigenvector by its eigenvalue and put the pieces back together.
</div>
</div>

</div>

{% endraw %}
