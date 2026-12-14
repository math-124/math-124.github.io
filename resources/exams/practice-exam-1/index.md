---
layout: page
title: "Practice Final Exam 1"
description: "Practice Final Exam 1 problems."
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
.main-content h2 a.problem-video-button {
  margin-left: 0.5rem;
  vertical-align: middle;
}
</style>

# Practice Final Exam 1

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/exams/practice-exam-1/practice-exam-1.pdf" target="_blank">View as PDF ✏️</a>
<a class="btn btn-info assignment-pdf-button" href="/resources/exams/practice-exam-1/practice-exam-1-solutions.pdf" target="_blank">Solutions PDF ✅</a>
<a class="btn btn-info assignment-pdf-button" href="https://www.youtube.com/playlist?list=PLfplL0AHTOeY" target="_blank" rel="noopener">Video Walkthroughs 🎥</a>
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

<h2 id="problem-1-7-pts" markdown="span">Problem 1 (7 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/He7Fa-6B_AI" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 1">🎥 Walkthrough</a></h2>

<p>In the triangle shown, let <span class="math-inline">\(\vec u\)</span> be the vector from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(B\)</span>, and let <span class="math-inline">\(\vec v\)</span> be the vector from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(C\)</span>. The side lengths are shown below.</p>
<img src="imgs/practice-exam-1-plot-01.png" alt="Triangle ABC with AB of length 12, AC of length 10, and BC of length 14." style="width: 300px;" class="assignment-vector-plot">
<p>Find <span class="math-inline">\(\vec u\cdot\vec v\)</span>. <em>Hint: How can you write the vector from <span class="math-inline">\(B\)</span> to <span class="math-inline">\(C\)</span> in terms of <span class="math-inline">\(\vec u\)</span> and <span class="math-inline">\(\vec v\)</span>?</em></p>
<details><summary>Solution</summary>
<p>To get from <span class="math-inline">\(B\)</span> to <span class="math-inline">\(C\)</span>, we can go from <span class="math-inline">\(B\)</span> to <span class="math-inline">\(A\)</span> and then from <span class="math-inline">\(A\)</span> to <span class="math-inline">\(C\)</span>. So the vector from <span class="math-inline">\(B\)</span> to <span class="math-inline">\(C\)</span> is <span class="math-inline">\(\vec v-\vec u\)</span>. Taking its dot product with itself gives</p>
<div class="math-display">\[
14^2=\|\vec v-\vec u\|^2=10^2-2\vec u\cdot\vec v+12^2
\]</div>
<p>So <span class="math-inline">\(2\vec u\cdot\vec v=244-196=48\)</span>, and <span class="math-inline">\(\boxed{\vec u\cdot\vec v=24}\)</span>.</p>
</details>

---

<h2 id="problem-2-7-pts" markdown="span">Problem 2 (7 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/Qr2YQ3Nz10I" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 2">🎥 Walkthrough</a></h2>

<p>Let <span class="math-inline">\(\ell\)</span> be the line in <span class="math-inline">\(\mathbb R^2\)</span> given by <span class="math-inline">\(3x-4y=24\)</span>. Find scalar-parametric equations for the line perpendicular to <span class="math-inline">\(\ell\)</span> that passes through <span class="math-inline">\((6,-5)\)</span>.</p>
<details><summary>Solution</summary>
<p>A normal vector to <span class="math-inline">\(\ell\)</span> is <span class="math-inline">\(\begin{bmatrix}3\\-4\end{bmatrix}\)</span>. Since we want a line perpendicular to <span class="math-inline">\(\ell\)</span>, we can use this as our direction vector. Starting at <span class="math-inline">\((6,-5)\)</span> gives</p>
<div class="math-display">\[
\boxed{x=6+3t,\qquad y=-5-4t},\qquad t\in\mathbb R
\]</div>
</details>

---

<h2 id="problem-3-6-pts" markdown="span">Problem 3 (6 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/YJQvsiidNP0" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 3">🎥 Walkthrough</a></h2>

<p>Let <span class="math-inline">\(\vec v=\begin{bmatrix}7\\4\\13\end{bmatrix}\)</span> and let <span class="math-inline">\(\ell\)</span> be the line in <span class="math-inline">\(\mathbb R^3\)</span> spanned by <span class="math-inline">\(\begin{bmatrix}4\\-2\\4\end{bmatrix}\)</span>. Find <span class="math-inline">\(\operatorname{proj}&#95;{\ell}(\vec v)\)</span>.</p>
<details><summary>Solution</summary>
<p>Let <span class="math-inline">\(\vec u\)</span> be the vector that spans <span class="math-inline">\(\ell\)</span>. We have <span class="math-inline">\(\vec v\cdot\vec u=28-8+52=72\)</span> and <span class="math-inline">\(\vec u\cdot\vec u=16+4+16=36\)</span>. So</p>
<div class="math-display">\[
\operatorname{proj}_{\ell}(\vec v)=\frac{\vec v\cdot\vec u}{\vec u\cdot\vec u}\vec u
=\frac{72}{36}\begin{bmatrix}4\\-2\\4\end{bmatrix}
=\boxed{\begin{bmatrix}8\\-4\\8\end{bmatrix}}
\]</div>
</details>

---

<h2 id="problem-4-10-pts" markdown="span">Problem 4 (10 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/byZCTMcv1Qk" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 4">🎥 Walkthrough</a></h2>


<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(6 pts) A plane contains the point <span class="math-inline">\((2,1,6)\)</span> and the entire line given by</p>
<div class="math-display">\[
\begin{bmatrix}x\\y\\z\end{bmatrix}
=\begin{bmatrix}3\\-2\\4\end{bmatrix}
+t\begin{bmatrix}4\\2\\-2\end{bmatrix},\qquad t\in\mathbb R
\]</div>
<p>Find an equation of the form <span class="math-inline">\(ax+by+cz=d\)</span> for this plane.</p>
<details><summary>Solution</summary>
<p>One direction in the plane is the direction of the line. For another, go from the point on the line at <span class="math-inline">\(t=0\)</span> to <span class="math-inline">\((2,1,6)\)</span>. This gives</p>
<div class="math-display">\[
\vec u=\begin{bmatrix}4\\2\\-2\end{bmatrix},\qquad
\vec v=\begin{bmatrix}2-3\\1-(-2)\\6-4\end{bmatrix}=\begin{bmatrix}-1\\3\\2\end{bmatrix}
\]</div>
<p>A normal vector <span class="math-inline">\(\begin{bmatrix}a\\b\\c\end{bmatrix}\)</span> must be orthogonal to both directions, so <span class="math-inline">\(4a+2b-2c=0\)</span> and <span class="math-inline">\(-a+3b+2c=0\)</span>. Substituting <span class="math-inline">\(c=2a+b\)</span> into the second equation gives <span class="math-inline">\(3a+5b=0\)</span>. Take <span class="math-inline">\(a=5\)</span>, so <span class="math-inline">\(b=-3\)</span> and <span class="math-inline">\(c=7\)</span>. Plugging in <span class="math-inline">\((2,1,6)\)</span> gives <span class="math-inline">\(d=10-3+42=49\)</span>. Thus one equation is</p>
<div class="math-display">\[
\boxed{5x-3y+7z=49}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) The point <span class="math-inline">\((4,1,7)\)</span> lies on both planes <span class="math-inline">\(2x+y+z=16\)</span> and <span class="math-inline">\(x-2y+z=9\)</span>. Which of the following is a direction vector for their line of intersection? Select one.</p>
<div class="mc-options"><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}3\\-5\\-1\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}3\\-1\\-5\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}3\\4\\5\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}3\\-1\\5\end{bmatrix}\)</span></span></div>
<details><summary>Solution</summary>
<p>The direction of the intersection line must be perpendicular to both normal vectors. For the <strong>second option</strong>, <span class="math-inline">\(\begin{bmatrix}3\\-1\\-5\end{bmatrix}\)</span>, the two dot products are</p>
<div class="math-display">\[
2(3)-1-5=0,\qquad 3-2(-1)-5=0
\]</div>
</details>
</div></div>
</div>

---

<h2 id="problem-5-7-pts" markdown="span">Problem 5 (7 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/lrziWZv-4N4" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 5">🎥 Walkthrough</a></h2>

<p>Suppose a linear transformation <span class="math-inline">\(T:\mathbb R^2\to\mathbb R^2\)</span> leaves every vector on the line <span class="math-inline">\(y=3x\)</span> unchanged. You also know that</p>
<div class="math-display">\[
T\!\left(\begin{bmatrix}0\\1\end{bmatrix}\right)
=\begin{bmatrix}-2\\5\end{bmatrix}
\]</div>
<p>Find the matrix <span class="math-inline">\(A\)</span> such that <span class="math-inline">\(T(\vec x)=A\vec x\)</span> for every <span class="math-inline">\(\vec x\in\mathbb R^2\)</span>.</p>
<details><summary>Solution</summary>
<p>Since <span class="math-inline">\(\begin{bmatrix}1\\3\end{bmatrix}\)</span> lies on <span class="math-inline">\(y=3x\)</span>, applying <span class="math-inline">\(T\)</span> to it gives the same vector back. By the fact that <span class="math-inline">\(T(a\vec u+b\vec v)=aT(\vec u)+bT(\vec v)\)</span>, we have</p>
<div class="math-display">\[
T(\vec e_1)+3T(\vec e_2)=T(\vec e_1+3\vec e_2)=\begin{bmatrix}1\\3\end{bmatrix}
\]</div>
<p>So <span class="math-inline">\(T(\vec e&#95;1)=\begin{bmatrix}1\\3\end{bmatrix}-3\begin{bmatrix}-2\\5\end{bmatrix}=\begin{bmatrix}7\\-12\end{bmatrix}\)</span>. The columns of <span class="math-inline">\(A\)</span> are <span class="math-inline">\(T(\vec e&#95;1)\)</span> and <span class="math-inline">\(T(\vec e&#95;2)\)</span>, in that order. Thus</p>
<div class="math-display">\[
\boxed{A=\begin{bmatrix}7&amp;-2\\-12&amp;5\end{bmatrix}}
\]</div>
</details>

---

<h2 id="problem-6-12-pts" markdown="span">Problem 6 (12 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/JC1SiigNdZ0" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 6">🎥 Walkthrough</a></h2>

<p>Suppose a <span class="math-inline">\(3\times4\)</span> matrix <span class="math-inline">\(A\)</span> has the factorization <span class="math-inline">\(PA=LU\)</span>, where</p>
<div class="math-display">\[
P=\begin{bmatrix}1&amp;0&amp;0\\0&amp;0&amp;1\\0&amp;1&amp;0\end{bmatrix},\qquad
L=\begin{bmatrix}1&amp;0&amp;0\\0&amp;1&amp;0\\-2&amp;3&amp;1\end{bmatrix},\qquad
U=\begin{bmatrix}2&amp;-4&amp;0&amp;6\\0&amp;3&amp;-6&amp;3\\0&amp;0&amp;4&amp;-8\end{bmatrix}
\]</div>
<p>We want to solve <span class="math-inline">\(A\vec x=\vec b\)</span> for <span class="math-inline">\(\displaystyle\vec b=\begin{bmatrix}6\\-31\\-9\end{bmatrix}\)</span>.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) What is the rank of <span class="math-inline">\(A\)</span>? Briefly explain.</p>
<details><summary>Solution</summary>
<p><span class="math-inline">\(U\)</span> has pivots in columns 1, 2, and 3. The rank of <span class="math-inline">\(A\)</span> is equal to the number of pivots in <span class="math-inline">\(U\)</span>, so <span class="math-inline">\(\boxed{\operatorname{rank}(A)=3}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Find a vector <span class="math-inline">\(\vec y\)</span> satisfying <span class="math-inline">\(L\vec y=P\vec b\)</span>.</p>
<details><summary>Solution</summary>
<p><span class="math-inline">\(P\)</span> switches the last two entries of <span class="math-inline">\(\vec b\)</span>. Writing out <span class="math-inline">\(L\vec y=P\vec b\)</span> gives</p>
<div class="math-display">\[
y_1=6,\qquad y_2=-9,\qquad -2y_1+3y_2+y_3=-31
\]</div>
<p>The last equation becomes <span class="math-inline">\(-12-27+y&#95;3=-31\)</span>, so <span class="math-inline">\(\boxed{\vec y=\begin{bmatrix}6\\-9\\8\end{bmatrix}}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">c)</div><div class="assignment-part-content">
<p>(6 pts) Find all solutions of <span class="math-inline">\(A\vec x=\vec b\)</span>. Give your answer in vector-parametric form.</p>
<details><summary>Solution</summary>
<p>Since <span class="math-inline">\(LU\vec x=P\vec b=L\vec y\)</span>, solve <span class="math-inline">\(U\vec x=\vec y\)</span>. Let <span class="math-inline">\(x&#95;4=t\)</span> and work from the bottom up.</p>
<div class="math-display">\[
\begin{aligned}
4x_3-8t&amp;=8 &amp;&amp;\Rightarrow x_3=2+2t\\
3x_2-6(2+2t)+3t&amp;=-9 &amp;&amp;\Rightarrow x_2=1+3t\\
2x_1-4(1+3t)+6t&amp;=6 &amp;&amp;\Rightarrow x_1=5+3t
\end{aligned}
\]</div>
<p>Collecting the constant terms and the coefficients of <span class="math-inline">\(t\)</span> gives</p>
<div class="math-display">\[
\boxed{\vec x=\begin{bmatrix}5\\1\\2\\0\end{bmatrix}+t\begin{bmatrix}3\\3\\2\\1\end{bmatrix}},\qquad t\in\mathbb R
\]</div>
</details>
</div></div>
</div>

---

<h2 id="problem-7-11-pts" markdown="span">Problem 7 (11 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/fGoEhXcGUwk" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 7">🎥 Walkthrough</a></h2>

<p>Let <span class="math-inline">\(\vec u,\vec v\in\mathbb R^4\)</span> be linearly independent, and let</p>
<div class="math-display">\[
A=\begin{bmatrix}
\vert&amp;\vert&amp;\vert&amp;\vert\\
\vec u+2\vec v &amp; 3\vec u-\vec v &amp; 5\vec u+3\vec v &amp; 4\vec u+\vec v\\
\vert&amp;\vert&amp;\vert&amp;\vert
\end{bmatrix}
\]</div>
<p>Label the columns of <span class="math-inline">\(A\)</span> as <span class="math-inline">\(\vec a&#95;1,\vec a&#95;2,\vec a&#95;3,\vec a&#95;4\)</span>, from left to right.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(4 pts) Give a basis for <span class="math-inline">\(\operatorname{colsp}(A)\)</span> made up of columns of <span class="math-inline">\(A\)</span>. Your basis must include <span class="math-inline">\(\vec a&#95;3\)</span>. Explain why the columns you chose form a basis, and state <span class="math-inline">\(\operatorname{rank}(A)\)</span>.</p>
<details><summary>Solution</summary>
<p>Every column is a linear combination of <span class="math-inline">\(\vec u\)</span> and <span class="math-inline">\(\vec v\)</span>, so the rank is at most 2. Consider <span class="math-inline">\(\vec a&#95;1=\vec u+2\vec v\)</span> and <span class="math-inline">\(\vec a&#95;3=5\vec u+3\vec v\)</span>. If <span class="math-inline">\(\vec a&#95;3=k\vec a&#95;1\)</span>, matching coefficients of <span class="math-inline">\(\vec u\)</span> gives <span class="math-inline">\(k=5\)</span>, while matching coefficients of <span class="math-inline">\(\vec v\)</span> gives <span class="math-inline">\(2k=3\)</span>. These cannot both hold. We can match coefficients because <span class="math-inline">\(\vec u\)</span> and <span class="math-inline">\(\vec v\)</span> are linearly independent. So we have two independent columns, and</p>
<div class="math-display">\[
\boxed{\{\vec a_1,\vec a_3\}\text{ is a basis}},\qquad \boxed{\operatorname{rank}(A)=2}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(3 pts) Choose a column you omitted in part (a). Write it as a linear combination of your basis vectors.</p>
<details><summary>Solution</summary>
<p>Using the basis from part (a), subtract two copies of the first column from the third.</p>
<div class="math-display">\[
\vec a_3-2\vec a_1=(5\vec u+3\vec v)-2(\vec u+2\vec v)=3\vec u-\vec v=\vec a_2
\]</div>
<p>So <span class="math-inline">\(\boxed{\vec a&#95;2=-2\vec a&#95;1+\vec a&#95;3}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">c)</div><div class="assignment-part-content">
<p>(4 pts) Use your equation from part (b) to find a nonzero vector <span class="math-inline">\(\vec x\)</span> satisfying <span class="math-inline">\(A\vec x=\vec 0\)</span>.</p>
<details><summary>Solution</summary>
<p>Rearranging gives <span class="math-inline">\(2\vec a&#95;1+\vec a&#95;2-\vec a&#95;3+0\vec a&#95;4=\vec 0\)</span>. Reading off the coefficients in column order, one answer is <span class="math-inline">\(\boxed{\vec x=\begin{bmatrix}2\\1\\-1\\0\end{bmatrix}}\)</span>.</p>
</details>
</div></div>
</div>

---

<h2 id="problem-8-6-pts" markdown="span">Problem 8 (6 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/bw6toA3KJiQ" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 8">🎥 Walkthrough</a></h2>

<p>Let</p>
<div class="math-display">\[
 A=\begin{bmatrix}4&amp;-2\\4&amp;5\\4&amp;12\end{bmatrix},\qquad
 \vec b=\begin{bmatrix}21\\k\\-7\end{bmatrix},\qquad
 \vec x^*=\begin{bmatrix}3\\-2\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) What must be true about the error vector <span class="math-inline">\(\vec b-A\vec x^{\ast}\)</span> for <span class="math-inline">\(\vec x^{\ast}\)</span> to minimize <span class="math-inline">\(\|\vec b-A\vec x\|^2\)</span>?</p>
<details><summary>Solution</summary>
<p><span class="math-inline">\(A\vec x^{\ast}\)</span> must be the projection of <span class="math-inline">\(\vec b\)</span> onto <span class="math-inline">\(\operatorname{colsp}(A)\)</span>. So the error vector must be <strong>orthogonal to every column of <span class="math-inline">\(A\)</span></strong>. Equivalently, <span class="math-inline">\(A^T(\vec b-A\vec x^{\ast})=\vec 0\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(4 pts) Find the value of <span class="math-inline">\(k\)</span> for which <span class="math-inline">\(\vec x^{\ast}\)</span> minimizes <span class="math-inline">\(\|\vec b-A\vec x\|^2\)</span>. Justify your answer.</p>
<details><summary>Solution</summary>
<p>First compute the error vector.</p>
<div class="math-display">\[
\vec b-A\vec x^*=\begin{bmatrix}21\\k\\-7\end{bmatrix}-\begin{bmatrix}16\\2\\-12\end{bmatrix}=\begin{bmatrix}5\\k-2\\5\end{bmatrix}
\]</div>
<p>The dot product with the first column is <span class="math-inline">\(4(5+k-2+5)=4(k+8)\)</span>. Setting it equal to zero gives <span class="math-inline">\(\boxed{k=-8}\)</span>. We also need to check the second column. Its dot product with the error vector is <span class="math-inline">\(-2(5)+5(-10)+12(5)=0\)</span>, so both conditions hold.</p>
</details>
</div></div>
</div>

---

<h2 id="problem-9-5-pts" markdown="span">Problem 9 (5 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/Tu2Gp4t3-Fo" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 9">🎥 Walkthrough</a></h2>

<p>The columns of <span class="math-inline">\(X\)</span> are orthonormal. Suppose</p>
<div class="math-display">\[
 X=\frac17\begin{bmatrix}6&amp;-2\\3&amp;6\\2&amp;-3\end{bmatrix},\qquad
 \vec b=\begin{bmatrix}-4\\19\\8\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(3 pts) Start with the normal equation and find the least-squares coefficient vector <span class="math-inline">\(\vec w^{\ast}\)</span>. Show where you used the fact that the columns of <span class="math-inline">\(X\)</span> are orthonormal.</p>
<details><summary>Solution</summary>
<p>The normal equation is <span class="math-inline">\(X^TX\vec w^{\ast}=X^T\vec b\)</span>. Since the columns are orthonormal, <span class="math-inline">\(X^TX=I\)</span>, so</p>
<div class="math-display">\[
\vec w^*=X^T\vec b=\frac17\begin{bmatrix}6&amp;3&amp;2\\-2&amp;6&amp;-3\end{bmatrix}\begin{bmatrix}-4\\19\\8\end{bmatrix}=\frac17\begin{bmatrix}49\\98\end{bmatrix}=\boxed{\begin{bmatrix}7\\14\end{bmatrix}}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) Find the projection of <span class="math-inline">\(\vec b\)</span> onto <span class="math-inline">\(\operatorname{colsp}(X)\)</span>.</p>
<details><summary>Solution</summary>
<p>The entries of <span class="math-inline">\(\vec w^{\ast}\)</span> tell us how much of each column to use. The projection is</p>
<div class="math-display">\[
\vec p=X\vec w^*=\frac17\begin{bmatrix}6&amp;-2\\3&amp;6\\2&amp;-3\end{bmatrix}\begin{bmatrix}7\\14\end{bmatrix}=\boxed{\begin{bmatrix}2\\15\\-4\end{bmatrix}}
\]</div>
</details>
</div></div>
</div>

---

<h2 id="problem-10-4-pts" markdown="span">Problem 10 (4 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/LQUpUIMfj80" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 10">🎥 Walkthrough</a></h2>

<p>Suppose we'd like to fit the model <span class="math-inline">\(y=a+bt^2\)</span> to the four points below.</p>
<div class="math-display">\[
\begin{array}{c|c}t&amp;y\\\hline -6&amp;11\\-4&amp;15\\4&amp;9\\7&amp;27\end{array}
\]</div>
<p>Write the design matrix <span class="math-inline">\(A\)</span> when the coefficient vector is <span class="math-inline">\(\vec x=\begin{bmatrix}a\\b\end{bmatrix}\)</span>. Use the points in the order shown.</p>
<details><summary>Solution</summary>
<p>Each row contains the coefficients of <span class="math-inline">\(a\)</span> and <span class="math-inline">\(b\)</span> for one observation. These are <span class="math-inline">\(1\)</span> and <span class="math-inline">\(t^2\)</span>. In particular, <span class="math-inline">\(-4\)</span> and <span class="math-inline">\(4\)</span> give identical rows since both square to <span class="math-inline">\(16\)</span>.</p>
<div class="math-display">\[
\boxed{A=\begin{bmatrix}1&amp;36\\1&amp;16\\1&amp;16\\1&amp;49\end{bmatrix}}
\]</div>
</details>

---

<h2 id="problem-11-5-pts" markdown="span">Problem 11 (5 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/7-2xSvp8W7o" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 11">🎥 Walkthrough</a></h2>


<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(3 pts) Find the determinant of <span class="math-inline">\(A=\begin{bmatrix}0&amp;-4&amp;0\\5&amp;7&amp;-2\\3&amp;-6&amp;4\end{bmatrix}\)</span>.</p>
<details><summary>Solution</summary>
<p>Expand along the first row. The entry <span class="math-inline">\(-4\)</span> is in position <span class="math-inline">\((1,2)\)</span>, so its cofactor has a negative sign.</p>
<div class="math-display">\[
\det(A)=-(-4)\det\begin{bmatrix}5&amp;-2\\3&amp;4\end{bmatrix}=4(20+6)=\boxed{104}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) For what value of <span class="math-inline">\(k\)</span> does <span class="math-inline">\(B=\begin{bmatrix}9&amp;-4\\-5&amp;k\end{bmatrix}\)</span> have determinant <span class="math-inline">\(43\)</span>?</p>
<details><summary>Solution</summary>
<p>We need <span class="math-inline">\(9k-(-4)(-5)=43\)</span>. Thus <span class="math-inline">\(9k=63\)</span> and <span class="math-inline">\(\boxed{k=7}\)</span>.</p>
</details>
</div></div>
</div>

---

<h2 id="problem-12-6-pts" markdown="span">Problem 12 (6 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/UeWlzGFW_2M" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 12">🎥 Walkthrough</a></h2>

<p>Let</p>
<div class="math-display">\[
A=\begin{bmatrix}-8&amp;0&amp;0\\t&amp;7&amp;0\\-6&amp;10&amp;7\end{bmatrix},\qquad
\vec v=\begin{bmatrix}5\\-3\\4\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(4 pts) Find the value of <span class="math-inline">\(t\)</span> that makes <span class="math-inline">\(\vec v\)</span> an eigenvector of <span class="math-inline">\(A\)</span>.</p>
<details><summary>Solution</summary>
<p>For <span class="math-inline">\(A\vec v=\lambda\vec v\)</span>, we need</p>
<div class="math-display">\[
\begin{bmatrix}-40\\5t-21\\-30-30+28\end{bmatrix}=\lambda\begin{bmatrix}5\\-3\\4\end{bmatrix}
\]</div>
<p>The first entry gives <span class="math-inline">\(\lambda=-8\)</span>. The third entry agrees since <span class="math-inline">\(-32=(-8)(4)\)</span>. So <span class="math-inline">\(5t-21=(-8)(-3)=24\)</span>, giving <span class="math-inline">\(\boxed{t=9}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) List all <strong>unique</strong> eigenvalues of <span class="math-inline">\(A\)</span>.</p>
<details><summary>Solution</summary>
<p>Since <span class="math-inline">\(A\)</span> is lower triangular, its eigenvalues are the diagonal entries. We list <span class="math-inline">\(7\)</span> once, giving <span class="math-inline">\(\boxed{-8,7}\)</span>.</p>
</details>
</div></div>
</div>

---

<h2 id="problem-13-8-pts" markdown="span">Problem 13 (8 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/3MTNi7w6US0" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 13">🎥 Walkthrough</a></h2>

<p>A person takes either the bus or the train to work. After taking the bus, they take the train the next day with probability <span class="math-inline">\(1/4\)</span>. After taking the train, they take the bus the next day with probability <span class="math-inline">\(5/8\)</span>.</p>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) Draw the transition diagram. Label each arrow with its probability.</p>
<details><summary>Solution</summary>
<p>Each pair of outgoing probabilities adds to 1. The probability of taking the bus again is <span class="math-inline">\(1-1/4=3/4\)</span>, and the probability of taking the train again is <span class="math-inline">\(1-5/8=3/8\)</span>.</p>
<img src="imgs/practice-exam-1-plot-02.png" alt="Bus to train 1/4, train to bus 5/8, bus to bus 3/4, train to train 3/8." style="width: 300px;" class="assignment-vector-plot">
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) Write the adjacency matrix <span class="math-inline">\(T\)</span> such that <span class="math-inline">\(\vec p&#95;{k+1}=T\vec p&#95;k\)</span>. Use the order bus, train.</p>
<details><summary>Solution</summary>
<p>The first column gives the probabilities of taking the bus and train after taking the bus. The second column gives the probabilities after taking the train.</p>
<div class="math-display">\[
\boxed{T=\begin{bmatrix}3/4&amp;5/8\\1/4&amp;3/8\end{bmatrix}}
\]</div>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">c)</div><div class="assignment-part-content">
<p>(4 pts) Find a stationary probability vector <span class="math-inline">\(\vec s\)</span> in the same order. Show your work.</p>
<details><summary>Solution</summary>
<p>Let <span class="math-inline">\(s&#95;1\)</span> and <span class="math-inline">\(s&#95;2\)</span> be the bus and train probabilities. The first equation in <span class="math-inline">\(T\vec s=\vec s\)</span> gives <span class="math-inline">\(\frac34s&#95;1+\frac58s&#95;2=s&#95;1\)</span>, or <span class="math-inline">\(2s&#95;1=5s&#95;2\)</span>. Since <span class="math-inline">\(s&#95;1+s&#95;2=1\)</span>, we get <span class="math-inline">\(\frac72s&#95;2=1\)</span>. Thus</p>
<div class="math-display">\[
\boxed{\vec s=\begin{bmatrix}5/7\\2/7\end{bmatrix}}
\]</div>
</details>
</div></div>
</div>

---

<h2 id="problem-14-6-pts" markdown="span">Problem 14 (6 pts) <a class="btn btn-info assignment-pdf-button problem-video-button" href="https://youtu.be/5Vxy_jYKN-s" target="_blank" rel="noopener" aria-label="Walkthrough video for Problem 14">🎥 Walkthrough</a></h2>

<p>Suppose <span class="math-inline">\(S\)</span> is a <strong>symmetric</strong> <span class="math-inline">\(2\times2\)</span> matrix with determinant <span class="math-inline">\(56\)</span>, and</p>
<div class="math-display">\[
S\begin{bmatrix}8\\-4\end{bmatrix}=\begin{bmatrix}-32\\16\end{bmatrix}
\]</div>
<div class="assignment-parts">
<div class="assignment-part"><div class="assignment-part-label">a)</div><div class="assignment-part-content">
<p>(2 pts) Find both eigenvalues of <span class="math-inline">\(S\)</span>.</p>
<details><summary>Solution</summary>
<p>The output is <span class="math-inline">\(-4\)</span> times the input, so one eigenvalue is <span class="math-inline">\(-4\)</span>. The product of the eigenvalues is <span class="math-inline">\(\det(S)=56\)</span>. Thus <span class="math-inline">\(-4\lambda&#95;2=56\)</span>, giving <span class="math-inline">\(\boxed{\lambda&#95;1=-4,\quad\lambda&#95;2=-14}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">b)</div><div class="assignment-part-content">
<p>(2 pts) Give a unit eigenvector of <span class="math-inline">\(S\)</span> perpendicular to <span class="math-inline">\(\begin{bmatrix}8\\-4\end{bmatrix}\)</span>.</p>
<details><summary>Solution</summary>
<p>Since <span class="math-inline">\(S\)</span> is symmetric and the eigenvalues are distinct, the other eigendirection is perpendicular to the given one. The vector <span class="math-inline">\(\begin{bmatrix}1\\2\end{bmatrix}\)</span> works since <span class="math-inline">\(8(1)-4(2)=0\)</span>. Its length is <span class="math-inline">\(\sqrt5\)</span>, so one unit eigenvector is <span class="math-inline">\(\boxed{\frac1{\sqrt5}\begin{bmatrix}1\\2\end{bmatrix}}\)</span>.</p>
</details>
</div></div>
<div class="assignment-part"><div class="assignment-part-label">c)</div><div class="assignment-part-content">
<p>(2 pts) Which of the following is <span class="math-inline">\(S\)</span>? Select one.</p>
<div class="mc-options"><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}-6&amp;4\\4&amp;-12\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}-6&amp;-4\\-4&amp;-12\end{bmatrix}\)</span></span><span class="mc-option"><span class="mc-bubble"></span><span class="math-inline">\(\begin{bmatrix}-12&amp;4\\4&amp;-6\end{bmatrix}\)</span></span></div>
<details><summary>Solution</summary>
<p>The <strong>second matrix</strong> has the right action on both eigenvector directions.</p>
<div class="math-display">\[
\begin{bmatrix}-6&amp;-4\\-4&amp;-12\end{bmatrix}\begin{bmatrix}8\\-4\end{bmatrix}=\begin{bmatrix}-32\\16\end{bmatrix},\qquad
\begin{bmatrix}-6&amp;-4\\-4&amp;-12\end{bmatrix}\begin{bmatrix}1\\2\end{bmatrix}=-14\begin{bmatrix}1\\2\end{bmatrix}
\]</div>
</details>
</div></div>
</div>

---

{% endraw %}
