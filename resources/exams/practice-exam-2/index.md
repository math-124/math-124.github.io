---
layout: page
title: "Practice Final Exam 2"
description: "Practice Final Exam 2 problems."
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

# Practice Final Exam 2

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/exams/practice-exam-2/practice-exam-2.pdf" target="_blank">View as PDF ✏️</a>
<a class="btn btn-info assignment-pdf-button" href="/resources/exams/practice-exam-2/practice-exam-2-solutions.pdf" target="_blank">Solutions PDF ✅</a>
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

<p>In the parallelogram shown, let <span class="math-inline">\(\vec u\)</span> be the vector from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(B\)</span>, and let <span class="math-inline">\(\vec v\)</span> be the vector from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(D\)</span>. Suppose <span class="math-inline">\(\vec u\cdot\vec v=-28\)</span> and the diagonal from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(C\)</span> has length <span class="math-inline">\(12\)</span>.</p>
<img src="imgs/practice-exam-2-plot-01.png" alt="Parallelogram ABCD with arrows from A to B and A to D and dashed diagonals." style="width: 300px;" class="assignment-vector-plot">
<p>Find the length of the diagonal from <span class="math-inline">\(B\)</span> to <span class="math-inline">\(D\)</span>.</p>
<details><summary>Solution</summary>
<p>The vector from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(C\)</span> is <span class="math-inline">\(\vec u+\vec v\)</span>, and the vector from <span class="math-inline">\(B\)</span> to <span class="math-inline">\(D\)</span> is <span class="math-inline">\(\vec v-\vec u\)</span>. So, we're given that</p>
<div class="math-display">\[
\|\vec u+\vec v\|=12,\qquad \vec u\cdot\vec v=-28
\]</div>
<p>and we'd like to find <span class="math-inline">\(\|\vec v-\vec u\|\)</span>.</p>
<p>Recall that the squared length of a vector is its dot product with itself. Let's use this fact to see what we can learn from the information we're given.</p>
<div class="math-display">\[
\begin{aligned}
\|\vec u+\vec v\|^2
&amp;=(\vec u+\vec v)\cdot(\vec u+\vec v)\\
&amp;=\vec u\cdot\vec u+2\vec u\cdot\vec v+\vec v\cdot\vec v\\
&amp;=\|\vec u\|^2+\|\vec v\|^2+2\vec u\cdot\vec v
\end{aligned}
\]</div>
<p>Plugging in what we know gives</p>
<div class="math-display">\[
12^2=\|\vec u\|^2+\|\vec v\|^2+2(-28)
\]</div>
<p>Rearranging,</p>
<div class="math-display">\[
\boxed{\|\vec u\|^2+\|\vec v\|^2=144-2(-28)=200}
\]</div>
<p>While we don't know the lengths of <span class="math-inline">\(\vec u\)</span> and <span class="math-inline">\(\vec v\)</span> individually, <strong>we know the sum of their squared lengths!</strong> As it turns out, that's all we need.</p>
<div class="math-display">\[
\begin{aligned}
\|\vec v-\vec u\|^2
&amp;=(\vec v-\vec u)\cdot(\vec v-\vec u)\\
&amp;=\|\vec u\|^2+\|\vec v\|^2-2\vec u\cdot\vec v\\
&amp;=\underbrace{200}_{\|\vec u\|^2+\|\vec v\|^2}-2(-28)\\
&amp;=256
\end{aligned}
\]</div>
<p>So, the length of the diagonal from <span class="math-inline">\(B\)</span> to <span class="math-inline">\(D\)</span> is</p>
<div class="math-display">\[
\boxed{\|\vec v-\vec u\|=\sqrt{256}=16}
\]</div>
</details>

---

## Problem 2 (7 pts)

<p>The line <span class="math-inline">\(\ell\)</span> in <span class="math-inline">\(\mathbb R^2\)</span> has equation <span class="math-inline">\(2x+3y=36\)</span>. Write scalar-parametric equations for <span class="math-inline">\(\ell\)</span> in which <span class="math-inline">\(t=0\)</span> gives the <span class="math-inline">\(x\)</span>-intercept and <span class="math-inline">\(t=1\)</span> gives the <span class="math-inline">\(y\)</span>-intercept. Then combine your equations into one vector-parametric equation.</p>
<details><summary>Solution</summary>
<p>Let's start by finding the intercepts of <span class="math-inline">\(\ell\)</span>. Setting <span class="math-inline">\(y=0\)</span> gives <span class="math-inline">\(2x=36\)</span>, so the <span class="math-inline">\(x\)</span>-intercept is <span class="math-inline">\((18,0)\)</span>. Setting <span class="math-inline">\(x=0\)</span> gives <span class="math-inline">\(3y=36\)</span>, so the <span class="math-inline">\(y\)</span>-intercept is <span class="math-inline">\((0,12)\)</span>.</p>
<p><strong>Approach 1: Vector-parametric form</strong></p>
<img src="imgs/intercepts.png" alt="The position vector goes from the origin to (18, 0) at t = 0. The direction vector goes from (18, 0) to (0, 12) at t = 1 along the line 2x + 3y = 36." class="assignment-vector-plot" style="width: 490px; max-width: 100%;">
<p>Recall that the vector-parametric equation of a line takes the form</p>
<div class="math-display">\[
\begin{bmatrix}x\\y\end{bmatrix}=\vec p+t\vec d
\]</div>
<p>where <span class="math-inline">\(\vec p\)</span> is a position vector and <span class="math-inline">\(\vec d\)</span> is a direction vector.</p>
<p><strong>What should our position vector be?</strong> When <span class="math-inline">\(t=0\)</span>, we're left with just <span class="math-inline">\(\vec p\)</span>. Since we're told that <span class="math-inline">\(t=0\)</span> should give us the <span class="math-inline">\(x\)</span>-intercept, we must have</p>
<div class="math-display">\[
\vec p=\begin{bmatrix}18\\0\end{bmatrix}
\]</div>
<p><strong>What should our direction vector be?</strong> When <span class="math-inline">\(t=1\)</span>, we're left with <span class="math-inline">\(\vec p+\vec d\)</span>. Since we're told that <span class="math-inline">\(t=1\)</span> should give us the <span class="math-inline">\(y\)</span>-intercept, we must have</p>
<div class="math-display">\[
\begin{bmatrix}18\\0\end{bmatrix}+\vec d=\begin{bmatrix}0\\12\end{bmatrix}
\]</div>
<p>Rearranging,</p>
<div class="math-display">\[
\vec d=\begin{bmatrix}0\\12\end{bmatrix}-\begin{bmatrix}18\\0\end{bmatrix}=\begin{bmatrix}-18\\12\end{bmatrix}
\]</div>
<p>In other words, our direction vector should take us <strong>from the <span class="math-inline">\(x\)</span>-intercept to the <span class="math-inline">\(y\)</span>-intercept</strong>, as shown in the picture above!</p>
<p>So, our vector-parametric equation is</p>
<div class="math-display">\[
\boxed{\begin{bmatrix}x\\y\end{bmatrix}=\begin{bmatrix}18\\0\end{bmatrix}+t\begin{bmatrix}-18\\12\end{bmatrix}},\qquad t\in\mathbb R
\]</div>
<p>Reading off each entry gives our scalar-parametric equations,</p>
<div class="math-display">\[
\boxed{\begin{aligned}x&amp;=18-18t\\y&amp;=12t\end{aligned}}
\]</div>
<p><strong>Approach 2: Scalar-parametric form</strong></p>
<p>Another way to think about it is this. Ordinarily, if we wanted to convert the equation <span class="math-inline">\(2x+3y=36\)</span> to scalar-parametric form, we could just set <span class="math-inline">\(x=t\)</span> and solve for <span class="math-inline">\(y\)</span>, giving</p>
<div class="math-display">\[
x=t,\qquad y=12-\frac23t
\]</div>
<p>Or, we could set <span class="math-inline">\(y=t\)</span> and solve for <span class="math-inline">\(x\)</span>, giving</p>
<div class="math-display">\[
x=18-\frac32t,\qquad y=t
\]</div>
<p>Both of these are perfectly valid scalar-parametric equations for <span class="math-inline">\(\ell\)</span>! However, <strong>neither satisfies the additional requirements given in the problem.</strong></p>
<p>Let's focus on the second option. Setting <span class="math-inline">\(y=t\)</span> gives us <span class="math-inline">\((18,0)\)</span> when <span class="math-inline">\(t=0\)</span>, which is exactly what we want. However, when <span class="math-inline">\(t=1\)</span>, we get <span class="math-inline">\(y=1\)</span>, when we really want <span class="math-inline">\(y=12\)</span>.</p>
<p>How can we fix this? <strong>Let's set <span class="math-inline">\(y=12t\)</span> instead!</strong></p>
<p>Substituting into our original equation gives</p>
<div class="math-display">\[
\begin{aligned}
2x+3(12t)&amp;=36\\
2x+36t&amp;=36\\
x&amp;=18-18t
\end{aligned}
\]</div>
<p>So, our scalar-parametric equations are</p>
<div class="math-display">\[
\boxed{\begin{aligned}x&amp;=18-18t\\y&amp;=12t\end{aligned}}
\]</div>
<p>We can verify that <span class="math-inline">\(t=0\)</span> gives us <span class="math-inline">\((18,0)\)</span> and <span class="math-inline">\(t=1\)</span> gives us <span class="math-inline">\((0,12)\)</span>, as desired.</p>
<p>Combining these equations gives the same vector-parametric equation we found in Approach 1.</p>
</details>

---

## Problem 3 (6 pts)

<p>Let <span class="math-inline">\(\vec u=\begin{bmatrix}4\\-2\\6\end{bmatrix}\)</span> and <span class="math-inline">\(\vec v=\begin{bmatrix}-3\\6\\-10\end{bmatrix}\)</span>. Find the scalar <span class="math-inline">\(c\)</span> for which <span class="math-inline">\(\vec v-c\vec u\)</span> is orthogonal to <span class="math-inline">\(\vec u\)</span>. Then write out the projection of <span class="math-inline">\(\vec v\)</span> onto <span class="math-inline">\(\operatorname{span}(\vec u)\)</span>.</p>
<details><summary>Solution</summary>
<p>We want <span class="math-inline">\((\vec v-c\vec u)\cdot\vec u=0\)</span>. Expanding gives</p>
<div class="math-display">\[
(-12-12-60)-c(16+4+36)=0
\]</div>
<p>Thus <span class="math-inline">\(-84-56c=0\)</span>, so <span class="math-inline">\(\boxed{c=-3/2}\)</span>. Since <span class="math-inline">\(c\vec u\)</span> lies on the line and the error is perpendicular to the line, the projection is</p>
<div class="math-display">\[
-\frac32\begin{bmatrix}4\\-2\\6\end{bmatrix}=\boxed{\begin{bmatrix}-6\\3\\-9\end{bmatrix}}
\]</div>
</details>

---

## Problem 4 (10 pts)


<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(6 pts) Find an equation of the form <span class="math-inline">\(ax+by+cz=d\)</span> for the plane through <span class="math-inline">\((6,-3,5)\)</span>, <span class="math-inline">\((9,-1,8)\)</span>, and <span class="math-inline">\((5,-1,6)\)</span>.</p>
<details><summary>Solution</summary>
<p>Go from the first point to each of the other two. This gives the directions <span class="math-inline">\(\begin{bmatrix}3\\2\\3\end{bmatrix}\)</span> and <span class="math-inline">\(\begin{bmatrix}-1\\2\\1\end{bmatrix}\)</span>. A normal vector <span class="math-inline">\(\begin{bmatrix}a\\b\\c\end{bmatrix}\)</span> is orthogonal to both, so</p>
<div class="math-display">\[
3a+2b+3c=0,\qquad -a+2b+c=0
\]</div>
<p>Subtracting gives <span class="math-inline">\(4a+2c=0\)</span>, so <span class="math-inline">\(c=-2a\)</span>. The second equation then gives <span class="math-inline">\(2b=3a\)</span>. Taking <span class="math-inline">\(a=2\)</span> gives <span class="math-inline">\(b=3\)</span> and <span class="math-inline">\(c=-4\)</span>. Plugging in <span class="math-inline">\((6,-3,5)\)</span> gives <span class="math-inline">\(d=12-9-20=-17\)</span>. Thus</p>
<div class="math-display">\[
\boxed{2x+3y-4z=-17}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) The planes <span class="math-inline">\(2x+y=11\)</span> and <span class="math-inline">\(x+3z=-2\)</span> intersect in a line with direction vector <span class="math-inline">\(\begin{bmatrix}3\\-6\\-1\end{bmatrix}\)</span>. Find a point on both planes and use it to write the line in vector-parametric form.</p>
<details><summary>Solution</summary>
<p>For example, take <span class="math-inline">\(z=-2\)</span>. Then <span class="math-inline">\(x+3(-2)=-2\)</span> gives <span class="math-inline">\(x=4\)</span>, and <span class="math-inline">\(2(4)+y=11\)</span> gives <span class="math-inline">\(y=3\)</span>. So <span class="math-inline">\((4,3,-2)\)</span> is on both planes. Using the given direction, we get</p>
<div class="math-display">\[
\boxed{\begin{bmatrix}x\\y\\z\end{bmatrix}=\begin{bmatrix}4\\3\\-2\end{bmatrix}+t\begin{bmatrix}3\\-6\\-1\end{bmatrix}},\qquad t\in\mathbb R
\]</div>
</details>
</div></div>
</div>

---

## Problem 5 (7 pts)

<p>Suppose a linear transformation <span class="math-inline">\(T:\mathbb R^2\to\mathbb R^3\)</span> satisfies</p>
<div class="math-display">\[
T\!\left(\begin{bmatrix}1\\0\end{bmatrix}\right)
=\begin{bmatrix}4\\-8\\12\end{bmatrix},\qquad
T\!\left(\begin{bmatrix}3\\4\end{bmatrix}\right)=\vec 0
\]</div>
<p>Find the matrix <span class="math-inline">\(A\)</span> such that <span class="math-inline">\(T(\vec x)=A\vec x\)</span> for every <span class="math-inline">\(\vec x\in\mathbb R^2\)</span>.</p>
<details><summary>Solution</summary>
<p>We already know <span class="math-inline">\(T(\vec e&#95;1)\)</span>, the first column of <span class="math-inline">\(A\)</span>. By the fact that <span class="math-inline">\(T(a\vec u+b\vec v)=aT(\vec u)+bT(\vec v)\)</span>, the second condition gives</p>
<div class="math-display">\[
3T(\vec e_1)+4T(\vec e_2)=T(3\vec e_1+4\vec e_2)=\vec 0
\]</div>
<p>Solving for the second column gives</p>
<div class="math-display">\[
T(\vec e_2)=-\frac34\begin{bmatrix}4\\-8\\12\end{bmatrix}=\begin{bmatrix}-3\\6\\-9\end{bmatrix}
\]</div>
<p>Putting the columns together, <span class="math-inline">\(\boxed{A=\begin{bmatrix}4&amp;-3\\-8&amp;6\\12&amp;-9\end{bmatrix}}\)</span>.</p>
</details>

---

## Problem 6 (12 pts)

<p>Suppose a matrix <span class="math-inline">\(A\)</span> has the factorization <span class="math-inline">\(PA=LU\)</span>, where</p>
<div class="math-display">\[
P=\begin{bmatrix}0&amp;1\\1&amp;0\end{bmatrix},\qquad
L=\begin{bmatrix}1&amp;0\\-4&amp;1\end{bmatrix},\qquad
U=\begin{bmatrix}3&amp;-6&amp;0\\0&amp;0&amp;5\end{bmatrix}
\]</div>
<p>While solving <span class="math-inline">\(A\vec x=\vec b\)</span>, a student found the intermediate vector <span class="math-inline">\(\displaystyle\vec y=\begin{bmatrix}9\\20\end{bmatrix}\)</span>, which satisfies <span class="math-inline">\(L\vec y=P\vec b\)</span> and <span class="math-inline">\(U\vec x=\vec y\)</span>.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) Which coordinate of <span class="math-inline">\(\vec x\)</span> is free? What is the rank of <span class="math-inline">\(A\)</span>?</p>
<details><summary>Solution</summary>
<p><span class="math-inline">\(U\)</span> has pivots in columns 1 and 3, so <span class="math-inline">\(\boxed{x&#95;2}\)</span> is free. The rank of <span class="math-inline">\(A\)</span> is equal to the number of pivots in <span class="math-inline">\(U\)</span>, so <span class="math-inline">\(\boxed{\operatorname{rank}(A)=2}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Recover the original right-hand side <span class="math-inline">\(\vec b\)</span>.</p>
<details><summary>Solution</summary>
<p>We can find <span class="math-inline">\(P\vec b\)</span> directly from <span class="math-inline">\(\vec y\)</span>.</p>
<div class="math-display">\[
P\vec b=L\vec y=\begin{bmatrix}1&amp;0\\-4&amp;1\end{bmatrix}\begin{bmatrix}9\\20\end{bmatrix}=\begin{bmatrix}9\\-16\end{bmatrix}
\]</div>
<p>Since <span class="math-inline">\(P\)</span> switches the two entries, switching them back gives <span class="math-inline">\(\boxed{\vec b=\begin{bmatrix}-16\\9\end{bmatrix}}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">c)</div><div class="assignment-part-content">
<p>(6 pts) Find all solutions of <span class="math-inline">\(A\vec x=\vec b\)</span>. Give your answer in vector-parametric form.</p>
<details><summary>Solution</summary>
<p>Writing out <span class="math-inline">\(U\vec x=\vec y\)</span> gives <span class="math-inline">\(3x&#95;1-6x&#95;2=9\)</span> and <span class="math-inline">\(5x&#95;3=20\)</span>. Let <span class="math-inline">\(x&#95;2=t\)</span>. Then <span class="math-inline">\(x&#95;1=3+2t\)</span> and <span class="math-inline">\(x&#95;3=4\)</span>, so all solutions are</p>
<div class="math-display">\[
\boxed{\vec x=\begin{bmatrix}3\\0\\4\end{bmatrix}+t\begin{bmatrix}2\\1\\0\end{bmatrix}},\qquad t\in\mathbb R
\]</div>
</details>
</div></div>
</div>

---

## Problem 7 (11 pts)

<p>Let <span class="math-inline">\(\vec a&#95;1,\vec a&#95;2,\vec a&#95;3,\vec a&#95;4\)</span> be the columns of</p>
<div class="math-display">\[
A=\begin{bmatrix}5&amp;0&amp;15&amp;0\\2&amp;4&amp;-2&amp;28\\0&amp;-4&amp;8&amp;-28\end{bmatrix}
\]</div>
<p>The columns satisfy <span class="math-inline">\(\vec a&#95;3=3\vec a&#95;1-2\vec a&#95;2\)</span> and <span class="math-inline">\(\vec a&#95;4=7\vec a&#95;2\)</span>.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(3 pts) What is <span class="math-inline">\(\operatorname{rank}(A)\)</span>? Briefly explain.</p>
<details><summary>Solution</summary>
<p>The first two columns are nonzero and cannot be multiples of one another, since only the second has a zero first entry. The given relationships show that these two columns span all four columns. Thus they form a basis for <span class="math-inline">\(\operatorname{colsp}(A)\)</span>, and <span class="math-inline">\(\boxed{\operatorname{rank}(A)=2}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Find a nonzero vector <span class="math-inline">\(\vec x\)</span> such that <span class="math-inline">\(A\vec x=\vec 0\)</span> and the fourth entry of <span class="math-inline">\(\vec x\)</span> is zero.</p>
<details><summary>Solution</summary>
<p>Rearrange the first relation to get <span class="math-inline">\(3\vec a&#95;1-2\vec a&#95;2-\vec a&#95;3=\vec 0\)</span>. We used zero copies of <span class="math-inline">\(\vec a&#95;4\)</span>, so the coefficient vector <span class="math-inline">\(\boxed{\vec x=\begin{bmatrix}3\\-2\\-1\\0\end{bmatrix}}\)</span> meets both requirements.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">c)</div><div class="assignment-part-content">
<p>(4 pts) Suppose we keep only the second and fourth columns of <span class="math-inline">\(A\)</span>. Do those two columns span <span class="math-inline">\(\operatorname{colsp}(A)\)</span>? Justify your answer.</p>
<details><summary>Solution</summary>
<p><strong>No.</strong> Since <span class="math-inline">\(\vec a&#95;4=7\vec a&#95;2\)</span>, these two columns span a line. In particular, every linear combination of them has first entry zero, so we cannot get <span class="math-inline">\(\vec a&#95;1\)</span>, whose first entry is <span class="math-inline">\(5\)</span>.</p>
</details>
</div></div>
</div>

---

## Problem 8 (6 pts)

<p>Let</p>
<div class="math-display">\[
 A=\begin{bmatrix}1&amp;-5\\1&amp;-1\\1&amp;3\\1&amp;7\end{bmatrix},\qquad
 \vec b=\begin{bmatrix}9\\7\\23\\29\end{bmatrix},\qquad
 \vec x^*=\begin{bmatrix}15\\2\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) Find the error vector <span class="math-inline">\(\vec b-A\vec x^{\ast}\)</span>.</p>
<details><summary>Solution</summary>
<p>The entries of <span class="math-inline">\(A\vec x^{\ast}\)</span> are <span class="math-inline">\(15+2t\)</span> for <span class="math-inline">\(t=-5,-1,3,7\)</span>. Thus</p>
<div class="math-display">\[
\vec b-A\vec x^*=\begin{bmatrix}9\\7\\23\\29\end{bmatrix}-\begin{bmatrix}5\\13\\21\\29\end{bmatrix}=\boxed{\begin{bmatrix}4\\-6\\2\\0\end{bmatrix}}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) A student checks that the entries of the error vector sum to zero and concludes that <span class="math-inline">\(\vec x^{\ast}\)</span> minimizes <span class="math-inline">\(\|\vec b-A\vec x\|^2\)</span>. Is the student correct? Justify your answer.</p>
<details><summary>Solution</summary>
<p><strong>No.</strong> Adding the entries checks orthogonality to the first column, since that column consists of ones. The error vector must be orthogonal to every column. Its dot product with the second column is</p>
<div class="math-display">\[
(-5)(4)+(-1)(-6)+3(2)+7(0)=-8\ne0
\]</div>
<p>So <span class="math-inline">\(\vec x^{\ast}\)</span> does not minimize the squared error.</p>
</details>
</div></div>
</div>

---

## Problem 9 (5 pts)

<p>Let</p>
<div class="math-display">\[
 X=\frac1{13}\begin{bmatrix}5&amp;0\\0&amp;13\\12&amp;0\end{bmatrix}
\]</div>
<p>The columns of <span class="math-inline">\(X\)</span> are orthonormal.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(3 pts) Find the <span class="math-inline">\(3\times3\)</span> matrix <span class="math-inline">\(P\)</span> that projects onto <span class="math-inline">\(\operatorname{colsp}(X)\)</span>. Explain how orthonormality simplifies the normal equation. You may leave a common factor in front of your matrix.</p>
<details><summary>Solution</summary>
<p>The columns are orthonormal, so <span class="math-inline">\(X^TX=I\)</span>. The normal equation <span class="math-inline">\(X^TX\vec w^{\ast}=X^T\vec b\)</span> becomes <span class="math-inline">\(\vec w^{\ast}=X^T\vec b\)</span>. Since the projection is <span class="math-inline">\(X\vec w^{\ast}=XX^T\vec b\)</span>, we get</p>
<div class="math-display">\[
P=XX^T=\frac1{169}\begin{bmatrix}5&amp;0\\0&amp;13\\12&amp;0\end{bmatrix}\begin{bmatrix}5&amp;0&amp;12\\0&amp;13&amp;0\end{bmatrix}
=\boxed{\frac1{169}\begin{bmatrix}25&amp;0&amp;60\\0&amp;169&amp;0\\60&amp;0&amp;144\end{bmatrix}}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) Use <span class="math-inline">\(P\)</span> to find the projection of <span class="math-inline">\(\vec b=\begin{bmatrix}17\\6\\7\end{bmatrix}\)</span> onto <span class="math-inline">\(\operatorname{colsp}(X)\)</span>.</p>
<details><summary>Solution</summary>
<p>Apply the matrix from part (a) to <span class="math-inline">\(\vec b\)</span>.</p>
<div class="math-display">\[
\vec p=P\vec b=\frac1{169}\begin{bmatrix}25(17)+60(7)\\169(6)\\60(17)+144(7)\end{bmatrix}=\boxed{\begin{bmatrix}5\\6\\12\end{bmatrix}}
\]</div>
</details>
</div></div>
</div>

---

## Problem 10 (4 pts)

<p>Suppose we'd like to fit the model <span class="math-inline">\(y=a+bt+c\sin(t)\)</span> to the four points below.</p>
<div class="math-display">\[
\begin{array}{c|c}t&amp;y\\\hline -5\pi/2&amp;12\\-\pi&amp;17\\\pi/2&amp;25\\3\pi/2&amp;14\end{array}
\]</div>
<p>Which of the following is the design matrix <span class="math-inline">\(A\)</span> when the coefficient vector is <span class="math-inline">\(\vec x=\begin{bmatrix}a\\b\\c\end{bmatrix}\)</span>? Use the points in the order shown. Select one.</p>
<div class="mc-options"><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}1&amp;-1&amp;-\frac{5\pi}{2}\\1&amp;0&amp;-\pi\\1&amp;1&amp;\frac{\pi}{2}\\1&amp;-1&amp;\frac{3\pi}{2}\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}1&amp;-\frac{5\pi}{2}&amp;1\\1&amp;-\pi&amp;0\\1&amp;\frac{\pi}{2}&amp;-1\\1&amp;\frac{3\pi}{2}&amp;1\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}1&amp;-\frac{5\pi}{2}&amp;0\\1&amp;-\pi&amp;-1\\1&amp;\frac{\pi}{2}&amp;0\\1&amp;\frac{3\pi}{2}&amp;0\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}1&amp;-\frac{5\pi}{2}&amp;-1\\1&amp;-\pi&amp;0\\1&amp;\frac{\pi}{2}&amp;1\\1&amp;\frac{3\pi}{2}&amp;-1\end{bmatrix}\)</span></span></div>
<details><summary>Solution</summary>
<p>The columns are the coefficients of <span class="math-inline">\(a\)</span>, <span class="math-inline">\(b\)</span>, and <span class="math-inline">\(c\)</span>, in that order. So the first column consists of ones, the second contains the <span class="math-inline">\(t\)</span> values, and the third contains their sines. For instance, <span class="math-inline">\(\sin(-5\pi/2)=\sin(-\pi/2)=-1\)</span>. This gives the <strong>fourth matrix</strong>,</p>
<div class="math-display">\[
\boxed{A=\begin{bmatrix}1&amp;-5\pi/2&amp;-1\\1&amp;-\pi&amp;0\\1&amp;\pi/2&amp;1\\1&amp;3\pi/2&amp;-1\end{bmatrix}}
\]</div>
</details>

---

## Problem 11 (5 pts)

<p>Suppose <span class="math-inline">\(A=\begin{bmatrix}5&amp;-4\\k&amp;6\end{bmatrix}\)</span> has determinant <span class="math-inline">\(-6\)</span>.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) Find <span class="math-inline">\(k\)</span>.</p>
<details><summary>Solution</summary>
<p>The determinant is <span class="math-inline">\(5(6)-(-4)k=30+4k\)</span>. Setting this equal to <span class="math-inline">\(-6\)</span> gives <span class="math-inline">\(4k=-36\)</span>, so <span class="math-inline">\(\boxed{k=-9}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(3 pts) Find the determinant of <span class="math-inline">\(C=\begin{bmatrix}5&amp;-4&amp;4\\k&amp;6&amp;-7\\0&amp;0&amp;8\end{bmatrix}\)</span>.</p>
<details><summary>Solution</summary>
<p>Expand along the last row. The only nonzero entry is <span class="math-inline">\(8\)</span>, and deleting its row and column leaves exactly <span class="math-inline">\(A\)</span>. Its cofactor sign is positive, so <span class="math-inline">\(\det(C)=8\det(A)=8(-6)=\boxed{-48}\)</span>.</p>
</details>
</div></div>
</div>

---

## Problem 12 (6 pts)

<p>The vector <span class="math-inline">\(\vec v\)</span> below is an eigenvector of <span class="math-inline">\(A\)</span>.</p>
<div class="math-display">\[
A=\begin{bmatrix}-3&amp;12&amp;8\\0&amp;5&amp;7\\0&amp;0&amp;12\end{bmatrix},\qquad
\vec v=\begin{bmatrix}4\\k\\3\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(4 pts) Find <span class="math-inline">\(k\)</span> and the eigenvalue <span class="math-inline">\(\lambda\)</span> corresponding to <span class="math-inline">\(\vec v\)</span>.</p>
<details><summary>Solution</summary>
<p>Using <span class="math-inline">\(A\vec v=\lambda\vec v\)</span> gives</p>
<div class="math-display">\[
\begin{bmatrix}12+12k\\5k+21\\36\end{bmatrix}=\lambda\begin{bmatrix}4\\k\\3\end{bmatrix}
\]</div>
<p>The last entry gives <span class="math-inline">\(36=3\lambda\)</span>, so <span class="math-inline">\(\boxed{\lambda=12}\)</span>. From the second entry, <span class="math-inline">\(5k+21=12k\)</span>, so <span class="math-inline">\(\boxed{k=3}\)</span>. The first entry agrees since <span class="math-inline">\(12+12(3)=48=12(4)\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) List all <strong>unique</strong> eigenvalues of <span class="math-inline">\(A\)</span>.</p>
<details><summary>Solution</summary>
<p><span class="math-inline">\(A\)</span> is upper triangular, so its eigenvalues are the diagonal entries. All three are distinct, giving <span class="math-inline">\(\boxed{-3,5,12}\)</span>.</p>
</details>
</div></div>
</div>

---

## Problem 13 (8 pts)

<p>A token moves between two squares, L and R, according to the diagram below.</p>
<img src="imgs/practice-exam-2-plot-02.png" alt="L to R 4/9, R to L 2/9, R to R 7/9, and L to L q." style="width: 300px;" class="assignment-vector-plot">
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(3 pts) Find the missing probability <span class="math-inline">\(q\)</span> and write the adjacency matrix <span class="math-inline">\(T\)</span> such that <span class="math-inline">\(\vec p&#95;{k+1}=T\vec p&#95;k\)</span>. Use the order L, R.</p>
<details><summary>Solution</summary>
<p>The probabilities on the arrows leaving L must add to 1, so <span class="math-inline">\(\boxed{q=1-4/9=5/9}\)</span>. Put the probabilities starting from L in the first column and those starting from R in the second.</p>
<div class="math-display">\[
\boxed{T=\begin{bmatrix}5/9&amp;2/9\\4/9&amp;7/9\end{bmatrix}}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(5 pts) Find a stationary probability vector <span class="math-inline">\(\vec s\)</span> in the same order. Show your work.</p>
<details><summary>Solution</summary>
<p>Let <span class="math-inline">\(s&#95;1\)</span> and <span class="math-inline">\(s&#95;2\)</span> be the probabilities of L and R. The first row of <span class="math-inline">\(T\vec s=\vec s\)</span> gives <span class="math-inline">\(\frac59s&#95;1+\frac29s&#95;2=s&#95;1\)</span>, so <span class="math-inline">\(2s&#95;2=4s&#95;1\)</span>. Since <span class="math-inline">\(s&#95;1+s&#95;2=1\)</span>, we get <span class="math-inline">\(3s&#95;1=1\)</span>. Thus</p>
<div class="math-display">\[
\boxed{\vec s=\begin{bmatrix}1/3\\2/3\end{bmatrix}}
\]</div>
</details>
</div></div>
</div>

---

## Problem 14 (6 pts)

<p>The vector <span class="math-inline">\(\vec u\)</span> below is an eigenvector of the <strong>symmetric</strong> matrix <span class="math-inline">\(S\)</span>.</p>
<div class="math-display">\[
S=\begin{bmatrix}-2&amp;12\\12&amp;5\end{bmatrix},\qquad
\vec u=\begin{bmatrix}3\\4\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) Find the eigenvalue <span class="math-inline">\(\lambda&#95;1\)</span> corresponding to <span class="math-inline">\(\vec u\)</span>.</p>
<details><summary>Solution</summary>
<p>Multiplying gives</p>
<div class="math-display">\[
S\vec u=\begin{bmatrix}-2(3)+12(4)\\12(3)+5(4)\end{bmatrix}=\begin{bmatrix}42\\56\end{bmatrix}=14\vec u
\]</div>
<p>So <span class="math-inline">\(\boxed{\lambda&#95;1=14}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) Use the determinant of <span class="math-inline">\(S\)</span> to find its other eigenvalue, <span class="math-inline">\(\lambda&#95;2\)</span>.</p>
<details><summary>Solution</summary>
<p>The determinant is <span class="math-inline">\((-2)(5)-12^2=-154\)</span>. The eigenvalues multiply to the determinant, so <span class="math-inline">\(14\lambda&#95;2=-154\)</span> and <span class="math-inline">\(\boxed{\lambda&#95;2=-11}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">c)</div><div class="assignment-part-content">
<p>(2 pts) Give one unit eigenvector <span class="math-inline">\(\vec v\)</span> corresponding to <span class="math-inline">\(\lambda&#95;2\)</span>.</p>
<details><summary>Solution</summary>
<p>Since <span class="math-inline">\(S\)</span> is symmetric and the eigenvalues are distinct, the second eigenvector must be orthogonal to <span class="math-inline">\(\vec u\)</span>. We can take <span class="math-inline">\(\begin{bmatrix}-4\\3\end{bmatrix}\)</span> since <span class="math-inline">\(3(-4)+4(3)=0\)</span>. Its length is <span class="math-inline">\(5\)</span>, so a unit eigenvector is <span class="math-inline">\(\boxed{\vec v=\frac15\begin{bmatrix}-4\\3\end{bmatrix}}\)</span>.</p>
</details>
</div></div>
</div>

---

{% endraw %}
