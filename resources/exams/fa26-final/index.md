---
layout: page
title: "Final Exam"
description: "Final Exam problems."
nav_exclude: true
hide_footer_hr: true
---

{% raw %}

<script>
window.MathJax = {
  tex: {inlineMath: [['$', '$'], ['\\(', '\\)']]},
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
  width: 390px;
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
.mc-options-stacked {
  align-items: flex-start;
  flex-direction: column;
}
.mc-option {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  white-space: normal;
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
</style>

# Final Exam

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/exams/fa26-final/fa26-final.pdf" target="_blank">View as PDF ✏️</a>
<a class="btn btn-info assignment-pdf-button" href="/resources/exams/fa26-final/fa26-final-solutions.pdf" target="_blank">Solutions PDF ✅</a>
</div>

*This page is meant to give you quick access to problems and their solutions. Refer to the original exam PDF, linked above, for test-taking instructions and formatting. Note that we’ve kept the problem text identical, which is why you may see things like “write your answer in the box below” despite there not being a box on this page.*

---


## Problems

- [Problem 1](#problem-1-7-pts)
- [Problem 2](#problem-2-7-pts)
- [Problem 3](#problem-3-6-pts)
- [Problem 4](#problem-4-10-pts)
- [Problem 5](#problem-5-7-pts)
- [Problem 6](#problem-6-12-pts)
- [Problem 7](#problem-7-11-pts)
- [Problem 8](#problem-8-6-pts)
- [Problem 9](#problem-9-5-pts)
- [Problem 10](#problem-10-4-pts)
- [Problem 11](#problem-11-5-pts)
- [Problem 12](#problem-12-6-pts)
- [Problem 13](#problem-13-8-pts)
- [Problem 14](#problem-14-6-pts)

---

## Problem 1 (7 pts)

<p>In the parallelogram shown, let <span class="math-inline">\(\vec u\)</span> be the vector from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(B\)</span>, and let <span class="math-inline">\(\vec v\)</span> be the vector from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(D\)</span>. The diagonal from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(C\)</span> has length <span class="math-inline">\(15\)</span>, and the diagonal from <span class="math-inline">\(B\)</span> to <span class="math-inline">\(D\)</span> has length <span class="math-inline">\(9\)</span>.</p>
<img src="imgs/fa26-final-plot-01.png" alt="Parallelogram ABCD with diagonals AC and BD. The arrows from A to B and A to D represent u and v." style="width: 330px;" class="assignment-vector-plot">
<p>
Find <span class="math-inline">\(\vec u\cdot\vec v\)</span>. <em>Hint: Write the two diagonal vectors in terms of <span class="math-inline">\(\vec u\)</span> and <span class="math-inline">\(\vec v\)</span>.</em></p>
<details><summary>Solution</summary>
<p>To get from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(C\)</span>, we move by <span class="math-inline">\(\vec u\)</span> and then by <span class="math-inline">\(\vec v\)</span>. To get from <span class="math-inline">\(B\)</span> to <span class="math-inline">\(D\)</span>, we move by <span class="math-inline">\(-\vec u\)</span> and then by <span class="math-inline">\(\vec v\)</span>. Taking the dot product of each diagonal vector with itself gives</p>
<div class="math-display">\[
\begin{aligned}
15^2&amp;=(\vec u+\vec v)\cdot(\vec u+\vec v)
     =\|\vec u\|^2+2\vec u\cdot\vec v+\|\vec v\|^2,\\
9^2&amp;=(\vec v-\vec u)\cdot(\vec v-\vec u)
     =\|\vec u\|^2-2\vec u\cdot\vec v+\|\vec v\|^2.
\end{aligned}
\]</div>
<p>Subtracting the second equation from the first gives <span class="math-inline">\(225-81=4\vec u\cdot\vec v\)</span>, so <span class="math-inline">\(\boxed{\vec u\cdot\vec v=36}\)</span>.</p>
</details>

---

## Problem 2 (7 pts)

<p>Let <span class="math-inline">\(\ell\)</span> be the line in <span class="math-inline">\(\mathbb R^2\)</span> given by <span class="math-inline">\(3x+4y=29\)</span>. Find scalar-parametric equations for the line parallel to <span class="math-inline">\(\ell\)</span> that passes through <span class="math-inline">\((7,-5)\)</span>.</p>
<details><summary>Solution</summary>
<p>A normal vector to <span class="math-inline">\(\ell\)</span> is <span class="math-inline">\(\begin{bmatrix}3\\4\end{bmatrix}\)</span>, so <span class="math-inline">\(\begin{bmatrix}4\\-3\end{bmatrix}\)</span> is a direction vector, since <span class="math-inline">\(3(4)+4(-3)=0\)</span>. Starting at <span class="math-inline">\((7,-5)\)</span> and moving in that direction gives one set of scalar-parametric equations,</p>
<div class="math-display">\[
\boxed{x=7+4t,\qquad y=-5-3t},\qquad t\in\mathbb R
\]</div>
</details>

---

## Problem 3 (6 pts)

<p>Let <span class="math-inline">\(\ell\)</span> be the line in <span class="math-inline">\(\mathbb R^3\)</span> spanned by <span class="math-inline">\(\begin{bmatrix}4\\-3\\6\end{bmatrix}\)</span>, and let <span class="math-inline">\(\vec v=\begin{bmatrix}11\\2\\14\end{bmatrix}\)</span>. Find <span class="math-inline">\(\operatorname{proj}&#95;{\ell}(\vec v)\)</span>.</p>
<details><summary>Solution</summary>
<p>Let <span class="math-inline">\(\vec d\)</span> be the given spanning vector. The formula for projection onto a line gives</p>
<div class="math-display">\[
\operatorname{proj}_{\ell}(\vec v)
=\frac{\vec v\cdot\vec d}{\vec d\cdot\vec d}\,\vec d
=\frac{44-6+84}{16+9+36}\begin{bmatrix}4\\-3\\6\end{bmatrix}
=\boxed{\begin{bmatrix}8\\-6\\12\end{bmatrix}}
\]</div>
</details>

---

## Problem 4 (10 pts)


<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(6 pts) Find an equation of the form <span class="math-inline">\(ax+by+cz=d\)</span> for the plane through the points <span class="math-inline">\((3,-4,7)\)</span>, <span class="math-inline">\((7,2,7)\)</span>, and <span class="math-inline">\((3,-7,5)\)</span>.</p>
<details><summary>Solution</summary>
<p>Subtract the first point from each of the other two to get two direction vectors in the plane,</p>
<div class="math-display">\[
\vec u=\begin{bmatrix}7-3\\2-(-4)\\7-7\end{bmatrix}=\begin{bmatrix}4\\6\\0\end{bmatrix},
\qquad
\vec v=\begin{bmatrix}3-3\\-7-(-4)\\5-7\end{bmatrix}=\begin{bmatrix}0\\-3\\-2\end{bmatrix}
\]</div>
<p>A normal vector <span class="math-inline">\(\vec n=\begin{bmatrix}a\\b\\c\end{bmatrix}\)</span> must be orthogonal to both. So</p>
<div class="math-display">\[
\begin{aligned}
\vec n\cdot\vec u&amp;=0 &amp;&amp;\Longrightarrow&amp; 4a+6b&amp;=0\\
\vec n\cdot\vec v&amp;=0 &amp;&amp;\Longrightarrow&amp; -3b-2c&amp;=0
\end{aligned}
\]</div>
<p>We only need one nonzero solution. Choosing <span class="math-inline">\(b=-2\)</span> gives <span class="math-inline">\(a=c=3\)</span>. Plugging <span class="math-inline">\((3,-4,7)\)</span> into <span class="math-inline">\(3x-2y+3z=d\)</span> gives <span class="math-inline">\(d=3(3)-2(-4)+3(7)=38\)</span>, so one equation is</p>
<div class="math-display">\[
\boxed{3x-2y+3z=38}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Consider the two planes</p>
<div class="math-display">\[
P_1:\ 4x+3y=26,\qquad P_2:\ x+2y+z=16
\]</div>
<p>Which of the following describes their line of intersection in vector-parametric form? Select one. In each option, <span class="math-inline">\(t\in\mathbb R\)</span>.</p>

<div class="mc-options"><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}7\\2\\5\end{bmatrix}+t\begin{bmatrix}3\\-4\\5\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}5\\2\\7\end{bmatrix}+t\begin{bmatrix}3\\-4\\-5\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}5\\2\\7\end{bmatrix}+t\begin{bmatrix}3\\-4\\5\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}7\\2\\5\end{bmatrix}+t\begin{bmatrix}3\\-4\\-5\end{bmatrix}\)</span></span></div>
<details><summary>Solution</summary>
<p>When <span class="math-inline">\(t=0\)</span>, we need a point on both planes. Since <span class="math-inline">\(4(7)+3(2)\ne 26\)</span>, we can rule out the first and fourth options. The point <span class="math-inline">\((5,2,7)\)</span> works for both planes.</p>
<p>The direction vector must be orthogonal to both normal vectors. Both remaining choices have direction vectors of the form <span class="math-inline">\(\begin{bmatrix}3\\-4\\z\end{bmatrix}\)</span>. For the first plane, <span class="math-inline">\(4(3)+3(-4)=0\)</span>. For the second, we need <span class="math-inline">\(3+2(-4)+z=0\)</span>, so <span class="math-inline">\(z=5\)</span>. This gives the <strong>third option</strong>.</p>
</details>
</div></div>
</div>

---

## Problem 5 (7 pts)

<p>Suppose a linear transformation <span class="math-inline">\(T:\mathbb R^2\to\mathbb R^3\)</span> satisfies</p>
<div class="math-display">\[
T\!\left(\begin{bmatrix}0\\1\end{bmatrix}\right)
=\begin{bmatrix}4\\-3\\6\end{bmatrix},\qquad
T\!\left(\begin{bmatrix}1\\-2\end{bmatrix}\right)
=\begin{bmatrix}-5\\8\\-7\end{bmatrix}
\]</div>
<p>Find the matrix <span class="math-inline">\(A\)</span> such that <span class="math-inline">\(T(\vec x)=A\vec x\)</span> for every <span class="math-inline">\(\vec x\in\mathbb R^2\)</span>.</p>
<details><summary>Solution</summary>
<p>The columns of <span class="math-inline">\(A\)</span> are <span class="math-inline">\(T(\vec e&#95;1)\)</span> and <span class="math-inline">\(T(\vec e&#95;2)\)</span>. We're given the second column since <span class="math-inline">\(\vec e&#95;2=\begin{bmatrix}0\\1\end{bmatrix}\)</span>. To find the first, notice that</p>
<div class="math-display">\[
\begin{bmatrix}1\\-2\end{bmatrix}=\vec e_1-2\vec e_2
\]</div>
<p>By the fact that <span class="math-inline">\(T(a\vec u+b\vec v)=aT(\vec u)+bT(\vec v)\)</span>, we have</p>
<div class="math-display">\[
\begin{bmatrix}-5\\8\\-7\end{bmatrix}
=T(\vec e_1)-2T(\vec e_2)
\]</div>
<p>Solving for <span class="math-inline">\(T(\vec e&#95;1)\)</span> gives</p>
<div class="math-display">\[
T(\vec e_1)=\begin{bmatrix}-5\\8\\-7\end{bmatrix}
+2\begin{bmatrix}4\\-3\\6\end{bmatrix}
=\begin{bmatrix}3\\2\\5\end{bmatrix}
\]</div>
<p>Putting the columns together gives <span class="math-inline">\(\boxed{A=\begin{bmatrix}3&amp;4\\2&amp;-3\\5&amp;6\end{bmatrix}}\)</span>.</p>
</details>

---

## Problem 6 (12 pts)

<p>Suppose a <span class="math-inline">\(2\times3\)</span> matrix <span class="math-inline">\(A\)</span> has the factorization <span class="math-inline">\(PA=LU\)</span>, where</p>
<div class="math-display">\[
P=\begin{bmatrix}0&amp;1\\1&amp;0\end{bmatrix},\qquad
L=\begin{bmatrix}1&amp;0\\-7&amp;1\end{bmatrix},\qquad
U=\begin{bmatrix}3&amp;-6&amp;12\\0&amp;7&amp;14\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) What is the rank of <span class="math-inline">\(A\)</span>?</p>
<details><summary>Solution</summary>
<p>The rank of <span class="math-inline">\(A\)</span> is the number of pivots in <span class="math-inline">\(U\)</span>. There are pivots in columns 1 and 2, so <span class="math-inline">\(\boxed{\operatorname{rank}(A)=2}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Let <span class="math-inline">\(\vec b=\begin{bmatrix}-14\\6\end{bmatrix}\)</span>. Find a vector <span class="math-inline">\(\vec y\)</span> satisfying <span class="math-inline">\(L\vec y=P\vec b\)</span>.</p>
<details><summary>Solution</summary>
<p><span class="math-inline">\(P\)</span> switches the two entries of <span class="math-inline">\(\vec b\)</span>. Writing out <span class="math-inline">\(L\vec y=P\vec b\)</span> gives</p>
<div class="math-display">\[
\begin{bmatrix}1&amp;0\\-7&amp;1\end{bmatrix}\begin{bmatrix}y_1\\y_2\end{bmatrix}
=\begin{bmatrix}6\\-14\end{bmatrix}
\quad\Longrightarrow\quad
\begin{aligned}
y_1&amp;=6\\
-7y_1+y_2&amp;=-14
\end{aligned}
\]</div>
<p>Substituting <span class="math-inline">\(y&#95;1=6\)</span> into the second equation gives <span class="math-inline">\(y&#95;2=-14+42=28\)</span>. Thus <span class="math-inline">\(\boxed{\vec y=\begin{bmatrix}6\\28\end{bmatrix}}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">c)</div><div class="assignment-part-content">
<p>(6 pts) Find all solutions of <span class="math-inline">\(A\vec x=\vec b\)</span>. Give your answer in vector-parametric form.</p>
<details><summary>Solution</summary>
<p>Since <span class="math-inline">\(PA=LU\)</span>, we can write <span class="math-inline">\(A\vec x=\vec b\)</span> as <span class="math-inline">\(LU\vec x=P\vec b\)</span>. In part (b), we already solved <span class="math-inline">\(L\vec y=P\vec b\)</span>, so all that's left is to solve <span class="math-inline">\(U\vec x=\vec y\)</span>.</p>
<div class="math-display">\[
\begin{aligned}
3x_1-6x_2+12x_3&amp;=6\\
7x_2+14x_3&amp;=28
\end{aligned}
\]</div>
<p>Column 3 has no pivot, so <span class="math-inline">\(x&#95;3\)</span> is free. Let <span class="math-inline">\(x&#95;3=t\)</span>. From the second equation, <span class="math-inline">\(x&#95;2=4-2t\)</span>. Substituting into the first equation gives</p>
<div class="math-display">\[
3x_1-6(4-2t)+12t=6\quad\Longrightarrow\quad x_1=10-8t
\]</div>
<p>Putting the three entries together gives</p>
<div class="math-display">\[
\vec x=\begin{bmatrix}10-8t\\4-2t\\t\end{bmatrix}
=\boxed{\begin{bmatrix}10\\4\\0\end{bmatrix}
+t\begin{bmatrix}-8\\-2\\1\end{bmatrix}},\qquad t\in\mathbb R
\]</div>
</details>
</div></div>
</div>

---

## Problem 7 (11 pts)

<p>Let <span class="math-inline">\(\vec a&#95;1,\vec a&#95;2,\vec a&#95;3,\vec a&#95;4\)</span> be the columns, in order, of</p>
<div class="math-display">\[
A=\begin{bmatrix}
4&amp;-2&amp;10&amp;14\\
-3&amp;5&amp;-11&amp;-14\\
5&amp;2&amp;8&amp;13\\
-2&amp;6&amp;-10&amp;-12
\end{bmatrix}
\]</div>
<p>The columns satisfy <span class="math-inline">\(\vec a&#95;3=2\vec a&#95;1-\vec a&#95;2\)</span> and <span class="math-inline">\(\vec a&#95;4=3\vec a&#95;1-\vec a&#95;2\)</span>.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(3 pts) What is the rank of <span class="math-inline">\(A\)</span>? Briefly explain.</p>
<details><summary>Solution</summary>
<p>The first two columns are linearly independent. To get the first entry of <span class="math-inline">\(\vec a&#95;2\)</span> from <span class="math-inline">\(\vec a&#95;1\)</span> we would have to multiply by <span class="math-inline">\(-1/2\)</span>, but that would give <span class="math-inline">\(3/2\)</span> for the second entry instead of <span class="math-inline">\(5\)</span>. The other two columns are linear combinations of these two, so <span class="math-inline">\(\vec a&#95;1\)</span> and <span class="math-inline">\(\vec a&#95;2\)</span> form a basis for <span class="math-inline">\(\operatorname{colsp}(A)\)</span>. Hence <span class="math-inline">\(\boxed{\operatorname{rank}(A)=2}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Find a <strong>nonzero</strong> vector <span class="math-inline">\(\vec x\)</span> such that <span class="math-inline">\(A\vec x=\vec 0\)</span>. <em>Hint:</em> Use the relationships between the columns; don't try and solve a system of equations.</p>
<details><summary>Solution</summary>
<p>Think of <span class="math-inline">\(A\vec x\)</span> as a linear combination of the columns of <span class="math-inline">\(A\)</span>. Rearranging the first relationship gives</p>
<div class="math-display">\[
2\vec a_1-\vec a_2-\vec a_3+0\vec a_4=\vec 0
\]</div>
<p>Reading off the coefficients in order gives one possible answer, <span class="math-inline">\(\boxed{\vec x=\begin{bmatrix}2\\-1\\-1\\0\end{bmatrix}}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">c)</div><div class="assignment-part-content">
<p>(4 pts) Let <span class="math-inline">\(C\)</span> be the matrix consisting of just the third and fourth columns of <span class="math-inline">\(A\)</span>. Is <span class="math-inline">\(\operatorname{colsp}(C)=\operatorname{colsp}(A)\)</span>? Justify your answer.</p>
<details><summary>Solution</summary>
<p><strong>Yes.</strong> Subtract the two column relationships to get <span class="math-inline">\(\vec a&#95;1=\vec a&#95;4-\vec a&#95;3\)</span>. Then <span class="math-inline">\(\vec a&#95;2=2\vec a&#95;1-\vec a&#95;3=2\vec a&#95;4-3\vec a&#95;3\)</span>. Both removed columns can be built from the two we kept, so every vector in <span class="math-inline">\(\operatorname{colsp}(A)\)</span> is still in <span class="math-inline">\(\operatorname{colsp}(C)\)</span>. The reverse inclusion holds because the columns of <span class="math-inline">\(C\)</span> are columns of <span class="math-inline">\(A\)</span>.</p>
</details>
</div></div>
</div>

---

## Problem 8 (6 pts)


<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) Suppose <span class="math-inline">\(A\)</span> is an <span class="math-inline">\(n\times d\)</span> matrix, <span class="math-inline">\(\vec x\in\mathbb R^d\)</span>, and <span class="math-inline">\(\vec b\in\mathbb R^n\)</span>. Fill in the blanks with expressions involving <span class="math-inline">\(A\)</span>, <span class="math-inline">\(\vec b\)</span>, <span class="math-inline">\(\vec x\)</span>, and/or the term “column space”:</p>
<p>If <span class="math-inline">\(\vec x\)</span> minimizes <span class="math-inline">\(\|\vec b-A\vec x\|^2\)</span>, then</p><div class="math-display">\[
\underbrace{\boxed{\phantom{XXXXXXXX}}}_{\text{a vector}}\quad\text{is orthogonal to}\quad\underbrace{\boxed{\phantom{XXXXXXXXXXXX}}}_{\text{the name of a subspace}}
\]</div>
<details><summary>Solution</summary>
<div class="math-display">\[
\boxed{\vec b-A\vec x}\quad\text{is orthogonal to}\quad\boxed{\text{the column space of }A}
\]</div>
<p><span class="math-inline">\(A\vec x\)</span> is the projection of <span class="math-inline">\(\vec b\)</span> onto <span class="math-inline">\(\operatorname{colsp}(A)\)</span>. The error vector, <span class="math-inline">\(\vec b-A\vec x\)</span>, is orthogonal to every column of <span class="math-inline">\(A\)</span>, and hence to every linear combination of those columns.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Let</p>
<div class="math-display">\[
A=\begin{bmatrix}3&amp;-6\\-4&amp;8\\5&amp;-10\end{bmatrix},\qquad
\vec b=\begin{bmatrix}16\\-13\\20\end{bmatrix}
\]</div>
<p><strong>i)</strong>  (1 pt) Exactly one of the two vectors below minimizes <span class="math-inline">\(\|\vec b-A\vec x\|^2\)</span>. Select that vector.</p>

<div class="mc-options"><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\vec x&#95;1=\begin{bmatrix}9\\2\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\vec x&#95;2=\begin{bmatrix}-6\\-5\end{bmatrix}\)</span></span></div>
<p><strong>ii)</strong>  (3 pts) Justify your answer.</p>
<details><summary>Solution</summary>
<p><strong>i)</strong> The second vector, <span class="math-inline">\(\boxed{\vec x&#95;2}\)</span>.</p>
<p><strong>ii)</strong> We can use the condition from part (a). The error vector for <span class="math-inline">\(\vec x&#95;2\)</span> is</p>
<div class="math-display">\[
\vec b-A\vec x_2
=\begin{bmatrix}16\\-13\\20\end{bmatrix}
-\begin{bmatrix}3&amp;-6\\-4&amp;8\\5&amp;-10\end{bmatrix}\begin{bmatrix}-6\\-5\end{bmatrix}
=\begin{bmatrix}16\\-13\\20\end{bmatrix}-\begin{bmatrix}12\\-16\\20\end{bmatrix}
=\begin{bmatrix}4\\3\\0\end{bmatrix}
\]</div>
<p>Taking its dot product with the first column of <span class="math-inline">\(A\)</span> gives <span class="math-inline">\(4(3)+3(-4)+0(5)=0\)</span>. The second column is <span class="math-inline">\(-2\)</span> times the first, so the error vector is orthogonal to both columns. This means <span class="math-inline">\(A\vec x&#95;2\)</span> is the projection of <span class="math-inline">\(\vec b\)</span> onto <span class="math-inline">\(\operatorname{colsp}(A)\)</span>, so <span class="math-inline">\(\vec x&#95;2\)</span> minimizes the squared error.</p>
</details>
</div></div>
</div>

---

## Problem 9 (5 pts)

<p>Let <span class="math-inline">\(X\)</span> be an <span class="math-inline">\(n\times d\)</span> matrix with orthonormal columns.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(1 pt) Which of the following must be true? Select one.</p>

<div class="mc-options"><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(XX^T=I\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(X^TX=I\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(X=X^T\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\det(X^TX)=0\)</span></span></div>
<details><summary>Solution</summary>
<p>The <span class="math-inline">\((i,j)\)</span> entry of <span class="math-inline">\(X^TX\)</span> is the dot product of columns <span class="math-inline">\(i\)</span> and <span class="math-inline">\(j\)</span> of <span class="math-inline">\(X\)</span>. Each column has length <span class="math-inline">\(1\)</span>, and distinct columns have dot product <span class="math-inline">\(0\)</span>, so <span class="math-inline">\(\boxed{X^TX=I}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Now suppose <span class="math-inline">\(\vec b\in\mathbb R^3\)</span> and</p>
<div class="math-display">\[
X=\frac19\begin{bmatrix}8&amp;-4\\4&amp;7\\1&amp;4\end{bmatrix},\qquad
X^T\vec b=\begin{bmatrix}18\\-9\end{bmatrix}
\]</div>
<p>Find <span class="math-inline">\(\vec p\)</span>, the projection of <span class="math-inline">\(\vec b\)</span> onto <span class="math-inline">\(\operatorname{colsp}(X)\)</span>. Give your answer as a vector with no variables. <em>Hint: Start with the normal equation.</em></p>
<details><summary>Solution</summary>
<p>Start with the normal equation <span class="math-inline">\(X^TX\vec w^\ast=X^T\vec b\)</span>. Since <span class="math-inline">\(X^TX=I\)</span>, we have <span class="math-inline">\(\vec w^\ast=X^T\vec b\)</span>. The projection is <span class="math-inline">\(\vec p=X\vec w^\ast\)</span>. Multiplying <span class="math-inline">\(X\)</span> by the given vector <span class="math-inline">\(X^T\vec b\)</span> gives</p>
<div class="math-display">\[
\vec p=\frac19\begin{bmatrix}8&amp;-4\\4&amp;7\\1&amp;4\end{bmatrix}
\begin{bmatrix}18\\-9\end{bmatrix}
=\frac19\begin{bmatrix}180\\9\\-18\end{bmatrix}
=\boxed{\begin{bmatrix}20\\1\\-2\end{bmatrix}}
\]</div>
</details>
</div></div>
</div>

---

## Problem 10 (4 pts)

<p>Suppose we'd like to fit the model <span class="math-inline">\(y=a+b(t-5)+c(t-5)^2\)</span> to the four points below.</p>
<div class="math-display">\[
\begin{array}{c|c}t&amp;y\\\hline 1&amp;18\\3&amp;9\\8&amp;14\\11&amp;30\end{array}
\]</div>
<p>The columns of the design matrix <span class="math-inline">\(A\)</span> are <strong>not in their usual order</strong>. We've filled in the first row.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) Complete <span class="math-inline">\(A\)</span> by filling in each box with <strong>one number</strong>. Use the points in the order shown.</p>
<div class="math-display">\[
A=\begin{bmatrix}
16&amp;1&amp;-4\\
\boxed{\phantom{00}}&amp;\boxed{\phantom{00}}&amp;\boxed{\phantom{00}}\\
\boxed{\phantom{00}}&amp;\boxed{\phantom{00}}&amp;\boxed{\phantom{00}}\\
\boxed{\phantom{00}}&amp;\boxed{\phantom{00}}&amp;\boxed{\phantom{00}}
\end{bmatrix}
\]</div>
<details><summary>Solution</summary>
<p>Each row corresponds to a point, and each column corresponds to a feature. When <span class="math-inline">\(t=1\)</span>, the three features in the model have values</p>
<div class="math-display">\[
1,\qquad t-5=-4,\qquad (t-5)^2=16
\]</div>
<p>The given first row is <span class="math-inline">\(\begin{bmatrix}16&amp;1&amp;-4\end{bmatrix}\)</span>. So, in order, the columns must correspond to <span class="math-inline">\((t-5)^2\)</span>, <span class="math-inline">\(1\)</span>, and <span class="math-inline">\(t-5\)</span>.</p>
<p>For instance, when <span class="math-inline">\(t=3\)</span>, we have <span class="math-inline">\(t-5=-2\)</span>, so the second row is <span class="math-inline">\(\begin{bmatrix}4&amp;1&amp;-2\end{bmatrix}\)</span>. Doing the same for <span class="math-inline">\(t=8\)</span> and <span class="math-inline">\(t=11\)</span> gives</p>
<div class="math-display">\[
\boxed{A=\begin{bmatrix}
16&amp;1&amp;-4\\
4&amp;1&amp;-2\\
9&amp;1&amp;3\\
36&amp;1&amp;6
\end{bmatrix}}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) Complete the coefficient vector <span class="math-inline">\(\vec x\)</span>. Fill in each box with <span class="math-inline">\(a\)</span>, <span class="math-inline">\(b\)</span>, or <span class="math-inline">\(c\)</span>.</p>
<div class="math-display">\[
\vec x=\begin{bmatrix}
\boxed{\phantom{00}}\\
\boxed{\phantom{00}}\\
\boxed{\phantom{00}}
\end{bmatrix}
\]</div>
<details><summary>Solution</summary>
<p>The coefficient of <span class="math-inline">\((t-5)^2\)</span> is <span class="math-inline">\(c\)</span>, the coefficient of <span class="math-inline">\(1\)</span> is <span class="math-inline">\(a\)</span>, and the coefficient of <span class="math-inline">\(t-5\)</span> is <span class="math-inline">\(b\)</span>. The entries of <span class="math-inline">\(\vec x\)</span> have to follow the same order as the columns of <span class="math-inline">\(A\)</span>, so</p>
<div class="math-display">\[
\boxed{\vec x=\begin{bmatrix}c\\a\\b\end{bmatrix}}
\]</div>
<p>As a check, multiplying a row of <span class="math-inline">\(A\)</span> by <span class="math-inline">\(\vec x\)</span> gives the model we started with,</p>
<div class="math-display">\[
\begin{bmatrix}(t-5)^2&amp;1&amp;t-5\end{bmatrix}
\begin{bmatrix}c\\a\\b\end{bmatrix}
=c(t-5)^2+a+b(t-5)
\]</div>
</details>
</div></div>
</div>

---

## Problem 11 (5 pts)


<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(3 pts) Find the determinant of <span class="math-inline">\(A=\begin{bmatrix}7&amp;-3&amp;0\\4&amp;5&amp;2\\0&amp;-6&amp;-2\end{bmatrix}\)</span>.</p>
<details><summary>Solution</summary>
<p>Let's expand along the third column, since it has a zero. The cofactor signs down this column are <span class="math-inline">\(+,-,+\)</span>. The entry in row 2 is <span class="math-inline">\(2\)</span>, and the entry in row 3 is <span class="math-inline">\(-2\)</span>, so</p>
<div class="math-display">\[
\begin{aligned}
\det(A)
&amp;=-2\det\begin{bmatrix}7&amp;-3\\0&amp;-6\end{bmatrix}
+(-2)\det\begin{bmatrix}7&amp;-3\\4&amp;5\end{bmatrix}\\[.5em]
&amp;=-2\big(7(-6)-(-3)(0)\big)-2\big(7(5)-(-3)(4)\big)\\
&amp;=-2(-42)-2(47)\\
&amp;=84-94=\boxed{-10}
\end{aligned}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) For what value of <span class="math-inline">\(k\)</span> does <span class="math-inline">\(B=\begin{bmatrix}k&amp;5\\5&amp;4\end{bmatrix}\)</span> have determinant <span class="math-inline">\(7\)</span>?</p>
<details><summary>Solution</summary>
<p>The <span class="math-inline">\(2\times2\)</span> determinant formula gives <span class="math-inline">\(\det(B)=4k-25\)</span>. Setting this equal to <span class="math-inline">\(7\)</span> gives <span class="math-inline">\(4k=32\)</span>, so <span class="math-inline">\(\boxed{k=8}\)</span>.</p>
</details>
</div></div>
</div>

---

## Problem 12 (6 pts)

<p>Let</p>
<div class="math-display">\[
A=\begin{bmatrix}8&amp;t&amp;-4\\0&amp;-4&amp;7\\0&amp;0&amp;8\end{bmatrix},
\qquad
\vec v=\begin{bmatrix}4\\-3\\0\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(4 pts) Find the value of <span class="math-inline">\(t\)</span> that makes <span class="math-inline">\(\vec v\)</span> an eigenvector of <span class="math-inline">\(A\)</span>.</p>
<details><summary>Solution</summary>
<p>For <span class="math-inline">\(\vec v\)</span> to be an eigenvector, <span class="math-inline">\(A\vec v\)</span> must be a scalar multiple of <span class="math-inline">\(\vec v\)</span>. Multiplying gives</p>
<div class="math-display">\[
\begin{bmatrix}32-3t\\12\\0\end{bmatrix}
=\lambda\begin{bmatrix}4\\-3\\0\end{bmatrix}
\]</div>
<p>The second entry gives <span class="math-inline">\(12=-3\lambda\)</span>, so <span class="math-inline">\(\lambda=-4\)</span>. The first then gives <span class="math-inline">\(32-3t=4(-4)=-16\)</span>, hence <span class="math-inline">\(\boxed{t=16}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) List all <strong>unique</strong> eigenvalues of <span class="math-inline">\(A\)</span>.</p>
<details><summary>Solution</summary>
<p>The eigenvalues of an upper triangular matrix are its diagonal entries. The unique eigenvalues are <span class="math-inline">\(\boxed{8,-4}\)</span>.</p>
</details>
</div></div>
</div>

---

## Problem 13 (8 pts)

<p>A student studies in East Hall or Angell Hall. The diagram shows the transition probabilities.</p>
<img src="imgs/fa26-final-plot-02.png" alt="East Hall to East Hall 7/10 and to Angell Hall 3/10. Angell Hall to East Hall 9/20 and to Angell Hall 11/20." style="width: 330px;" class="assignment-vector-plot">
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(3 pts) Write the adjacency matrix <span class="math-inline">\(T\)</span> such that <span class="math-inline">\(\vec p&#95;{k+1}=T\vec p&#95;k\)</span>. Use the order East Hall, Angell Hall. Each column corresponds to a starting building.</p>
<details><summary>Solution</summary>
<p>The first column gives the probabilities of ending at East Hall and Angell Hall when starting at East Hall. Read the arrows leaving Angell Hall for the second column. Thus</p>
<div class="math-display">\[
\boxed{T=\begin{bmatrix}7/10&amp;9/20\\3/10&amp;11/20\end{bmatrix}}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(5 pts) Find a stationary probability vector <span class="math-inline">\(\vec s\)</span>, in the same order. Show your work.</p>
<details><summary>Solution</summary>
<p>Let <span class="math-inline">\(\vec s=\begin{bmatrix}s&#95;1\\s&#95;2\end{bmatrix}\)</span>, where <span class="math-inline">\(s&#95;1\)</span> is the probability of being in East Hall and <span class="math-inline">\(s&#95;2\)</span> is the probability of being in Angell Hall. We want <span class="math-inline">\(T\vec s=\vec s\)</span>, so</p>
<div class="math-display">\[
\begin{aligned}
\tfrac7{10}s_1+\tfrac9{20}s_2&amp;=s_1\\
\tfrac3{10}s_1+\tfrac{11}{20}s_2&amp;=s_2
\end{aligned}
\]</div>
<p>Both equations simplify to <span class="math-inline">\(6s&#95;1=9s&#95;2\)</span>, or <span class="math-inline">\(s&#95;1=\tfrac32s&#95;2\)</span>. Since the entries of a probability vector sum to 1, we also know</p>
<div class="math-display">\[
\tfrac32s_2+s_2=1\quad\Longrightarrow\quad s_2=\tfrac25
\]</div>
<p>Then <span class="math-inline">\(s&#95;1=1-\tfrac25=\tfrac35\)</span>, so <span class="math-inline">\(\boxed{\vec s=\begin{bmatrix}3/5\\2/5\end{bmatrix}}\)</span>.</p>
</details>
</div></div>
</div>

---

## Problem 14 (6 pts)

<p>A <strong>symmetric</strong> <span class="math-inline">\(2\times 2\)</span> matrix <span class="math-inline">\(S\)</span> has determinant <span class="math-inline">\(-40\)</span>. One of its eigenvalues is <span class="math-inline">\(\lambda&#95;1=10\)</span>, with corresponding eigenvector</p>
<div class="math-display">\[
\vec v_1=\begin{bmatrix}5\\-5\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) Find the other eigenvalue, <span class="math-inline">\(\lambda&#95;2\)</span>.</p>
<details><summary>Solution</summary>
<p>The determinant is the product of the eigenvalues, so <span class="math-inline">\(10\lambda&#95;2=-40\)</span>. Hence <span class="math-inline">\(\boxed{\lambda&#95;2=-4}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Find an <strong>orthogonal</strong> matrix <span class="math-inline">\(Q\)</span> such that</p>
<div class="math-display">\[
S=Q\begin{bmatrix}\lambda_2&amp;0\\0&amp;\lambda_1\end{bmatrix}Q^T
\]</div>
<details><summary>Solution</summary>
<p>By the spectral theorem, we can use an orthonormal basis of eigenvectors of <span class="math-inline">\(S\)</span> as the columns of <span class="math-inline">\(Q\)</span>. Notice that <span class="math-inline">\(\lambda&#95;2\)</span> comes <strong>first</strong> on the diagonal. So the eigenvector corresponding to <span class="math-inline">\(\lambda&#95;2\)</span> goes in the first column, and the one corresponding to <span class="math-inline">\(\lambda&#95;1\)</span> goes in the second.</p>
<p>Since <span class="math-inline">\(S\)</span> is symmetric and <span class="math-inline">\(\lambda&#95;1\ne\lambda&#95;2\)</span>, the eigenvectors corresponding to these two eigenvalues are orthogonal. If <span class="math-inline">\(\vec v&#95;2=\begin{bmatrix}x\\y\end{bmatrix}\)</span> corresponds to <span class="math-inline">\(\lambda&#95;2\)</span>, then</p>
<div class="math-display">\[
\vec v_1\cdot\vec v_2=5x-5y=0\quad\Longrightarrow\quad x=y
\]</div>
<p>So we can take <span class="math-inline">\(\vec v&#95;2=\begin{bmatrix}1\\1\end{bmatrix}\)</span>. Now divide each eigenvector by its length to get unit vectors,</p>
<div class="math-display">\[
\frac{\vec v_2}{\|\vec v_2\|}=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix},
\qquad
\frac{\vec v_1}{\|\vec v_1\|}=\frac{1}{\sqrt{50}}\begin{bmatrix}5\\-5\end{bmatrix}
=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix}
\]</div>
<p>Putting them in the order specified above gives</p>
<div class="math-display">\[
\boxed{Q=\frac{1}{\sqrt{2}}\begin{bmatrix}1&amp;1\\1&amp;-1\end{bmatrix}}
\]</div>
<p>Multiplying either column, or both columns, by <span class="math-inline">\(-1\)</span> also gives a valid answer.</p>
</details>
</div></div>
</div>

---

{% endraw %}
