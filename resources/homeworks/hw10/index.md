---
layout: page
title: "Homework 10: Least Squares Applications and Determinants"
description: "Homework 10: Least Squares Applications and Determinants problems."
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

# Homework 10: Least Squares Applications and Determinants

**due** Sunday, December 6th at 11:59PM

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/homeworks/hw10/hw10.pdf" target="_blank">View as PDF ✏️</a>
<a class="btn btn-info assignment-pdf-button colab-btn" href="https://colab.research.google.com/github/math-124/fa26-code/blob/main/homeworks/hw10/hw10.ipynb" target="_blank"><img src="/assets/site-images/google-colab.png" alt="" aria-hidden="true"> Google Colab</a>
</div>

{: .yellow }
<div markdown="1">
Write your solutions to the following problems either by writing them on a piece of paper or on a tablet and scanning your answers as a PDF. Note that you are not allowed to use LaTeX, Google Docs, or any other digital document creation software to type your answers. Homeworks are due to Pensive by 11:59PM on the due date. See the [syllabus](https://math124.org/syllabus/#homework) for details on the slip day policy.

Homework will be evaluated not only on the correctness of your answers, but on your ability to present your ideas clearly and logically. You should always explain and justify your conclusions, using sound reasoning. Your goal should be to convince the reader of your assertions. If a question does not require explanation, it will be explicitly stated.

Before proceeding, make sure you're familiar with the [collaboration policy](https://math124.org/syllabus/#collaboration-and-generative-ai-policy).
</div>

---

## Problems

- [Problem 1: Homework 9 Solutions Review](#problem-1-homework-9-solutions-review-6-pts)
- [Problem 2: Polynomial regression](#problem-2-polynomial-regression-16-pts)
- [Problem 3: A plane of best fit](#problem-3-a-plane-of-best-fit-12-pts)
- [Problem 4: Celsius or Fahrenheit? What about both?](#problem-4-celsius-or-fahrenheit-what-about-both-16-pts)
- [Problem 5: Two methods](#problem-5-two-methods-10-pts)
- [Problem 6: The area of a parallelogram](#problem-6-the-area-of-a-parallelogram-10-pts)
- [Problem 7: Choosing a row or column](#problem-7-choosing-a-row-or-column-10-pts)
- [Problem 8: Where the cross product appears in a determinant](#problem-8-where-the-cross-product-appears-in-a-determinant-10-pts)
- [Problem 9: Recovering a missing pivot](#problem-9-recovering-a-missing-pivot-10-pts)

---

Total Points: <span class="math-inline">\\(6+16+12+16+10+10+10+10+10=100\\)</span>.

---

{: .yellow }
> Note: Refer to [**Chapter 7**](https://notes.math124.org/ch07/07-01/) and [**Chapter 8**](https://notes.math124.org/ch08/08-01/) while working on the homework!

---

## Problem 1: Homework 9 Solutions Review (6 pts)

Review [the solutions to Homework 9](https://math124.org/resources/homeworks/hw09/). Pick **two problem parts** (for example, Problem 3a and Problem 5b) from Homework 9 in which your solutions have the most room for improvement, i.e., where they have unsound reasoning, could be significantly more efficient or clearer, etc. **Include a screenshot of your solution to each problem part**, and in a few sentences, explain what was deficient and how it could be fixed.

Alternatively, if you think one of your solutions is significantly better than the posted one, copy it here and explain why you think it is better. If you didn't do Homework 9, choose two problem parts from it that look challenging to you, and in a few sentences, explain the key ideas behind their solutions in your own words.

---

## Problem 2: Polynomial regression (16 pts)

<em>Read: <a href="https://notes.math124.org/ch07/07-03/#polynomial-regression">Chapter 7.3</a></em>

Starting at midnight, a tide gauge takes six hourly measurements of the water height <span class="math-inline">\\(y\\)</span> in meters. Let <span class="math-inline">\\(t\\)</span> be the number of hours since midnight.

<div class="math-display">
$$
\begin{array}{cc}
t\text{ (hours since midnight)} & y\text{ (meters)}\\ \hline
0 & 1.6\\
1 & 1.9\\
2 & 2.2\\
3 & 2.4\\
4 & 2.3\\
5 & 2.0
\end{array}
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) First, suppose we want to find the line of best fit, <span class="math-inline">\\(y=c&#95;0+c&#95;1t\\)</span>. Write out the design matrix <span class="math-inline">\\(A\\)</span> for the six measurements above.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Now suppose we want to find the **cubic** of best fit, <span class="math-inline">\\(y=c&#95;0+c&#95;1t+c&#95;2t^2+c&#95;3t^3\\)</span>. Write out the system <span class="math-inline">\\(A\vec x=\vec b\\)</span> for a cubic passing through all six points. Show every entry of <span class="math-inline">\\(A\\)</span>, <span class="math-inline">\\(\vec x\\)</span>, and <span class="math-inline">\\(\vec b\\)</span>.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Open the supplemental Jupyter Notebook for Homework 10 by clicking [**this link**](https://colab.research.google.com/github/math-124/fa26-code/blob/main/homeworks/hw10/hw10.ipynb).

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Enter your matrix <span class="math-inline">\\(A\\)</span> from part (b) and plot the cubic of best fit.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

What water height does the cubic predict at 2:30 a.m.? Give units.

</div></li>
</ol>

<span style="color: #E67E22">**In Your PDF:** Include a screenshot of your graph.</span>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) The notebook gives 145 simulated measurements taken over a full day.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Use the degree slider to find the first curve with two peaks and two valleys between hours 0 and 24. What is its degree?

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

At about what times does this curve predict high tide?

</div></li>
</ol>

<span style="color: #E67E22">**In Your PDF:** Include a screenshot at the degree you found.</span>

</div>
</div>

</div>

---

## Problem 3: A plane of best fit (12 pts)

<em>Read: <a href="https://notes.math124.org/ch07/07-03/#a-plane-of-best-fit">Chapter 7.3</a></em>

To predict how long a delivery will take, a bike courier records the distance <span class="math-inline">\\(d\\)</span>, number of stops <span class="math-inline">\\(s\\)</span>, and delivery time <span class="math-inline">\\(y\\)</span> for each of seven routes.

<div class="math-display">
$$
\begin{array}{cccc}
\text{Route} & d\text{ (miles)} & s\text{ (stops)} & y\text{ (minutes)}\\ \hline
A & 4 & 2 & 20\\
B & 4 & 4 & 24\\
C & 8 & 2 & 25\\
D & 8 & 4 & 35\\
E & 12 & 2 & 36\\
F & 12 & 4 & 40\\
G & 6 & 3 & 26
\end{array}
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Suppose the model is <span class="math-inline">\\(y=c+m&#95;1d+m&#95;2s\\)</span>. Write out the system <span class="math-inline">\\(A\vec x=\vec b\\)</span> that a plane passing through all seven points would have to satisfy. Use the routes in the order shown.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Open the supplemental Jupyter Notebook for Homework 10 by clicking [**this link**](https://colab.research.google.com/github/math-124/fa26-code/blob/main/homeworks/hw10/hw10.ipynb).

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Enter your matrix <span class="math-inline">\\(A\\)</span> from part (a) and plot the plane of best fit. Write the equation of the plane.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

What does one additional stop do to the predicted time when the distance stays the same?

</div></li>
</ol>

<span style="color: #E67E22">**In Your PDF:** Include a screenshot of the plane and the seven routes.</span>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Rotate the plot from part (b).

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

For which route is the point farthest *above* the plane?

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Find the entry of <span class="math-inline">\\(\vec r=\vec b-A\vec x^{\ast}\\)</span> for that route. What do its sign and size tell the courier?

</div></li>
</ol>

</div>
</div>

</div>

---

## Problem 4: Celsius or Fahrenheit? What about both? (16 pts)

<em>Read: <a href="https://notes.math124.org/ch04/04-05/#the-full-solution-set">Chapter 4.5</a>, <a href="https://notes.math124.org/ch07/07-02/">Chapter 7.2</a>, <a href="https://notes.math124.org/ch07/07-03/#a-plane-of-best-fit">Chapter 7.3</a></em>

An ice cream stand records the afternoon temperature and the number of cones sold, <span class="math-inline">\\(y\\)</span>, on four days. Its spreadsheet gives the temperature in both Celsius (<span class="math-inline">\\(C\\)</span>) and Fahrenheit (<span class="math-inline">\\(F\\)</span>).

<div class="math-display">
$$
\begin{array}{ccc}
C\text{ (degrees Celsius)} & F\text{ (degrees Fahrenheit)} & y\text{ (cones sold)}\\ \hline
10 & 50 & 52\\
15 & 59 & 63\\
20 & 68 & 78\\
25 & 77 & 97
\end{array}
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) Start with just one input, <span class="math-inline">\\(C\\)</span>. The owner thinks the line of best fit is <span class="math-inline">\\(y=20+3C\\)</span>.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Find the vector of predictions and the error vector for this line.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Use the error vector's dot products with the two columns of the design matrix <span class="math-inline">\\(A\\)</span> to decide whether the owner is right.

</div></li>
</ol>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) Now suppose the owner uses both temperatures to predict sales, with the model

<div class="math-display">
$$
y=c+m_1C+m_2F.
$$
</div>

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Write out its design matrix <span class="math-inline">\\(A\\)</span>.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Use the relationship <span class="math-inline">\\(F=32+\tfrac95 C\\)</span> to find a basis for the null space of <span class="math-inline">\\(A\\)</span>, as in [Homework 8, Problem 7](https://math124.org/resources/homeworks/hw08/#problem-7-pivots-free-variables-and-zero-outputs-27-pts). Explain why your basis spans the whole null space.

</div></li>
</ol>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(6 pts) Use parts (a) and (b) to answer the following.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Find *all* the least squares solutions <span class="math-inline">\\(\vec x^{\ast}\\)</span> for the two-input model. Write your answer in vector form with one free variable.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Why do all these vectors give the same vector of predictions <span class="math-inline">\\(A\vec x^{\ast}\\)</span>, and why are these all the solutions?

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(iii)</div>
<div class="assignment-enumeration-content" markdown="1">

Would they also predict the same sales on a new day when it is <span class="math-inline">\\(30^\circ\mathrm{C}\\)</span> (<span class="math-inline">\\(86^\circ\mathrm{F}\\)</span>)?

</div></li>
</ol>

</div>
</div>

</div>

---

## Problem 5: Two methods (10 pts)

<em>Read: <a href="https://notes.math124.org/ch06/06-02/">Chapter 6.2</a>, <a href="https://notes.math124.org/ch08/08-02/">Chapter 8.2</a>, <a href="https://notes.math124.org/ch08/08-04/">Chapter 8.4</a></em>

Consider the matrix

<div class="math-display">
$$
A=\begin{bmatrix}0&0&1\\3&4/10&0\\4&-3/10&0\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Find an orthogonal matrix <span class="math-inline">\\(Q\\)</span> and a diagonal matrix <span class="math-inline">\\(D\\)</span> with positive diagonal entries such that <span class="math-inline">\\(A=QD\\)</span>.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(2 pts)

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Use <span class="math-inline">\\(Q^TQ=I\\)</span> to determine the possible values of <span class="math-inline">\\(\det(Q)\\)</span>.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Which value does your <span class="math-inline">\\(Q\\)</span> have?

</div></li>
</ol>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(2 pts) Use your factorization to find <span class="math-inline">\\(\det(A)\\)</span>.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(3 pts)

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Compute <span class="math-inline">\\(\det(A)\\)</span> directly by cofactor expansion.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

By what factor does <span class="math-inline">\\(A\\)</span> scale volume?

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(iii)</div>
<div class="assignment-enumeration-content" markdown="1">

Do its columns form a right-handed or left-handed basis?

</div></li>
</ol>

</div>
</div>

</div>

---

## Problem 6: The area of a parallelogram (10 pts)

<em>Read: <a href="https://notes.math124.org/ch08/08-01/">Chapter 8.1</a></em>

Consider the matrix

<div class="math-display">
$$
A=\begin{bmatrix}2&-2\\1&2\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Consider the parallelogram spanned by the columns of <span class="math-inline">\\(A\\)</span>.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Draw the parallelogram and label its four vertices.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Find its area from your drawing.

</div></li>
</ol>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(2 pts) Compute <span class="math-inline">\\(\det(A)\\)</span> and compare it with the area you found in part (a).

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Now replace the bottom-right entry of <span class="math-inline">\\(A\\)</span> by a number <span class="math-inline">\\(t\\)</span>.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

For which <span class="math-inline">\\(t\\)</span> does the parallelogram have zero area? Explain how you can tell from the columns.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

For which values of <span class="math-inline">\\(t\\)</span> is the shorter turn from the first column to the second counterclockwise? For which values is it clockwise?

</div></li>
</ol>

</div>
</div>

</div>

---

## Problem 7: Choosing a row or column (10 pts)

<em>Read: <a href="https://notes.math124.org/ch08/08-02/">Chapter 8.2</a>, <a href="https://notes.math124.org/ch08/08-03/">Chapter 8.3</a></em>

Let

<div class="math-display">
$$
D=\begin{bmatrix}2&1&-1\\1&-2&3\\3&2&1\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Find <span class="math-inline">\\(\det(D)\\)</span> by expanding along the second column.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Check your answer by expanding along the first row.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(2 pts) Choose a row or column of <span class="math-inline">\\(E\\)</span> so you can use your result for <span class="math-inline">\\(\det(D)\\)</span> to find <span class="math-inline">\\(\det(E)\\)</span> in one step.

<div class="math-display">
$$
E=\begin{bmatrix}2&1&5&-1\\0&0&3&0\\1&-2&-4&3\\3&2&1&1\end{bmatrix}.
$$
</div>

</div>
</div>

</div>

---

## Problem 8: Where the cross product appears in a determinant (10 pts)

<em>Read: <a href="https://notes.math124.org/ch08/08-02/">Chapter 8.2</a></em>

Fix the first two edges of a parallelepiped and let its third edge vary. Let <span class="math-inline">\\(B\\)</span> be the matrix whose columns, in order, are

<div class="math-display">
$$
\vec u=\begin{bmatrix}1\\2\\0\end{bmatrix},\qquad
\vec v=\begin{bmatrix}0\\1\\2\end{bmatrix},\qquad
\vec w=\begin{bmatrix}a\\b\\c\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(4 pts)

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Expand <span class="math-inline">\\(\det(B)\\)</span> along its third column.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Write the result as a dot product <span class="math-inline">\\(\vec n\cdot\vec w\\)</span>, where <span class="math-inline">\\(\vec n\\)</span> is a vector of three numbers.

</div></li>
</ol>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Consider the cross product of the first two columns of <span class="math-inline">\\(B\\)</span>.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Compute <span class="math-inline">\\(\vec u\times\vec v\\)</span>. How do its entries relate to the cofactors from part (a)?

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

If you switch <span class="math-inline">\\(\vec u\\)</span> and <span class="math-inline">\\(\vec v\\)</span>, what happens to the cross product and to the determinant?

</div></li>
</ol>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Suppose <span class="math-inline">\\(a=b=1\\)</span> and the parallelepiped has volume 6.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Find every possible value of <span class="math-inline">\\(c\\)</span>.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Which value makes the columns of <span class="math-inline">\\(B\\)</span> a right-handed basis?

</div></li>
</ol>

</div>
</div>

</div>

---

## Problem 9: Recovering a missing pivot (10 pts)

<em>Read: <a href="https://notes.math124.org/ch08/08-02/">Chapter 8.2</a>, <a href="https://notes.math124.org/ch08/08-04/">Chapter 8.4</a></em>

A matrix <span class="math-inline">\\(A\\)</span> has columns <span class="math-inline">\\(\vec v&#95;1,\vec v&#95;2,\vec v&#95;3\\)</span>. You have lost the entries of <span class="math-inline">\\(A\\)</span>, but you have two records from your calculations.

-   The columns of the matrix

<div class="math-display">
$$
B=\begin{bmatrix}|&|&|\\
    \vec v_2 & \vec v_1+3\vec v_2 & 2\vec v_3\\
    |&|&|
    \end{bmatrix}
$$
</div>

 form a right-handed basis. The parallelepiped they span has volume 48.

-   You found a factorization <span class="math-inline">\\(PA=LU\\)</span>. The matrix <span class="math-inline">\\(P\\)</span> swaps the first two rows, <span class="math-inline">\\(L\\)</span> is lower triangular with ones on its diagonal, and

<div class="math-display">
$$
U=\begin{bmatrix}2&1&-3\\0&-3&4\\0&0&k\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Work backward from <span class="math-inline">\\(B\\)</span> to determine <span class="math-inline">\\(\det(A)\\)</span>. Explain how each change to the columns affects the determinant.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Recover the missing pivot <span class="math-inline">\\(k\\)</span> from the factorization.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Use your value of <span class="math-inline">\\(\det(A)\\)</span> to find each determinant. Give a reason for each answer.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

<span class="math-inline">\\(\det(2A)\\)</span>

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

<span class="math-inline">\\(\det(A^2)\\)</span>

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(iii)</div>
<div class="assignment-enumeration-content" markdown="1">

<span class="math-inline">\\(\det(A^{-1})\\)</span>

</div></li>
</ol>
</div>
</div>

</div>

{% endraw %}
