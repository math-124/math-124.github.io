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
<a class="btn btn-info assignment-pdf-button" href="/resources/homeworks/hw10/hw10-solutions.pdf" target="_blank">Solutions PDF ✅</a>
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

<details open markdown="1"><summary>Solution</summary>

Answers will vary. Your reflection should explain what you learned from the two problem parts you chose, or why your alternative solution works better.
</details>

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

<details open markdown="1"><summary>Solution</summary>

Each row has a 1 multiplying <span class="math-inline">\\(c&#95;0\\)</span> and a time <span class="math-inline">\\(t\\)</span> multiplying <span class="math-inline">\\(c&#95;1\\)</span>. In the order the readings were taken, this gives

<div class="math-display">
$$
A=\begin{bmatrix}1&0\\1&1\\1&2\\1&3\\1&4\\1&5\end{bmatrix}.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Now suppose we want to find the **cubic** of best fit, <span class="math-inline">\\(y=c&#95;0+c&#95;1t+c&#95;2t^2+c&#95;3t^3\\)</span>. Write out the system <span class="math-inline">\\(A\vec x=\vec b\\)</span> for a cubic passing through all six points. Show every entry of <span class="math-inline">\\(A\\)</span>, <span class="math-inline">\\(\vec x\\)</span>, and <span class="math-inline">\\(\vec b\\)</span>.

<details open markdown="1"><summary>Solution</summary>

Keep the two columns from part (a) and add columns for <span class="math-inline">\\(t^2\\)</span> and <span class="math-inline">\\(t^3\\)</span>. For instance, the reading at <span class="math-inline">\\(t=2\\)</span> gives the equation <span class="math-inline">\\(c&#95;0+2c&#95;1+4c&#95;2+8c&#95;3=2.2\\)</span>. Using the same order for all six readings gives

<div class="math-display">
$$
\underbrace{\begin{bmatrix}
1&0&0&0\\1&1&1&1\\1&2&4&8\\1&3&9&27\\1&4&16&64\\1&5&25&125
\end{bmatrix}}_A
\underbrace{\begin{bmatrix}c_0\\c_1\\c_2\\c_3\end{bmatrix}}_{\vec x}
=\underbrace{\begin{bmatrix}1.6\\1.9\\2.2\\2.4\\2.3\\2.0\end{bmatrix}}_{\vec b}.
$$
</div>

</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) The notebook gives the cubic of best fit

<div class="math-display">
$$
y\approx 1.5944+0.3049t+0.0290t^2-0.0148t^3.
$$
</div>

 (ii) At 2:30 a.m., <span class="math-inline">\\(t=2.5\\)</span> hours have passed since midnight. Evaluating the cubic with the unrounded coefficients gives <span class="math-inline">\\(2.30625\\)</span>, so the predicted water height is about <span class="math-inline">\\(\boxed{2.31\text{ meters}}\\)</span>.

<div style="text-align: center;">
<img src="imgs/cubic.png" alt="image" style="width: 60%; max-width: 100%;">
</div>
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) The first degree that works is <span class="math-inline">\\(\boxed{5}\\)</span>. Moving along that curve from left to right, we see a peak near hour <span class="math-inline">\\(2.4\\)</span>, a valley near <span class="math-inline">\\(8.9\\)</span>, a second peak near <span class="math-inline">\\(15.6\\)</span>, and a second valley near <span class="math-inline">\\(21.9\\)</span>.

(ii) So the two high tides are at about **2:24 a.m.** and **3:36 p.m.** Estimates read from the graph can vary a little.

<div style="text-align: center;">
<img src="imgs/degree-five.png" alt="image" style="width: 69%; max-width: 100%;">
</div>
</details>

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

<details open markdown="1"><summary>Solution</summary>

A row of <span class="math-inline">\\(A\\)</span> has to turn the three coefficients into the time predicted for one route. For instance, route A gives <span class="math-inline">\\(c+4m&#95;1+2m&#95;2=20\\)</span> if the fit is exact. Putting the seven equations together gives

<div class="math-display">
$$
\underbrace{\begin{bmatrix}1&4&2\\1&4&4\\1&8&2\\1&8&4\\1&12&2\\1&12&4\\1&6&3\end{bmatrix}}_A
\underbrace{\begin{bmatrix}c\\m_1\\m_2\end{bmatrix}}_{\vec x}
=\underbrace{\begin{bmatrix}20\\24\\25\\35\\36\\40\\26\end{bmatrix}}_{\vec b}.
$$
</div>

</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) The notebook gives <span class="math-inline">\\(c=5\\)</span>, <span class="math-inline">\\(m&#95;1=2\\)</span>, and <span class="math-inline">\\(m&#95;2=3\\)</span>, so the plane is <span class="math-inline">\\(\boxed{y=5+2d+3s}\\)</span>.

(ii) At the same distance, one more stop adds **3 minutes** to the predicted time.

<div style="text-align: center;">
<img src="imgs/routes.png" alt="image" style="width: 83%; max-width: 100%;">
</div>
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) **Route D** is farthest above the plane.

(ii) At 8 miles and 4 stops, its predicted time is <span class="math-inline">\\(5+2(8)+3(4)=33\\)</span> minutes. The fourth entry of <span class="math-inline">\\(\vec r\\)</span> is <span class="math-inline">\\(35-33=\boxed{+2\text{ minutes}}\\)</span>. The positive sign means the route took longer than predicted, by two minutes.
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) At <span class="math-inline">\\(C=10,15,20,25\\)</span>, the proposed line gives

<div class="math-display">
$$
\vec p=\begin{bmatrix}50\\65\\80\\95\end{bmatrix},\qquad
\vec r=\vec b-\vec p=\begin{bmatrix}2\\-2\\-2\\2\end{bmatrix}.
$$
</div>

 (ii) The design matrix has a column of ones and a column of Celsius temperatures. Their dot products with <span class="math-inline">\\(\vec r\\)</span> are <span class="math-inline">\\(2-2-2+2=0\\)</span> and <span class="math-inline">\\(10(2)+15(-2)+20(-2)+25(2)=0\\)</span>. Thus <span class="math-inline">\\(A^T\vec r=\vec 0\\)</span>. The owner is right: the proposed coefficients satisfy the normal equations.
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) In coefficient order <span class="math-inline">\\(c,m&#95;1,m&#95;2\\)</span>, the matrix is

<div class="math-display">
$$
A=\begin{bmatrix}1&10&50\\1&15&59\\1&20&68\\1&25&77\end{bmatrix}.
$$
</div>

 (ii) Column 3 equals <span class="math-inline">\\(32\\)</span> times column 1 plus <span class="math-inline">\\(\tfrac95\\)</span> times column 2. Moving everything to one side shows that <span class="math-inline">\\(A\begin{bmatrix}-32\\\\-9/5\\\\1\end{bmatrix}=\vec0\\)</span>. The first two columns are independent since the temperatures vary, and the third is in their span. So there are two pivots and one free variable. A basis for the null space is <span class="math-inline">\\(\boxed{\left\lbrace{}\begin{bmatrix}-32\\\\-9/5\\\\1\end{bmatrix}\right\rbrace{}}\\)</span>.
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) Adding Fahrenheit leaves the column space the same, so the closest vector to <span class="math-inline">\\(\vec b\\)</span> is still the vector <span class="math-inline">\\(\vec p\\)</span> from part (a). One choice of coefficients giving <span class="math-inline">\\(\vec p\\)</span> is to use the Celsius line and give Fahrenheit coefficient zero. All the choices are

<div class="math-display">
$$
\boxed{\vec x^*=\begin{bmatrix}20\\3\\0\end{bmatrix}
+t\begin{bmatrix}-32\\-9/5\\1\end{bmatrix},\quad t\in\mathbb R.}
$$
</div>

 (ii) Adding a vector in the null space leaves the predictions unchanged. Conversely, any other least squares solution must give that same projection <span class="math-inline">\\(\vec p\\)</span>, so its difference from our first solution is in the null space. Part (b) gives the whole null space.

(iii) On the new day the prediction is <span class="math-inline">\\(20+3(30)+t(-32-\tfrac95(30)+86)=\boxed{110\text{ cones}}\\)</span>. The term multiplying <span class="math-inline">\\(t\\)</span> vanishes for any temperature recorded in both units.
</details>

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

<details open markdown="1"><summary>Solution</summary>

The columns of <span class="math-inline">\\(A\\)</span> are perpendicular. The dot product of the first two is <span class="math-inline">\\(3(4/10)+4(-3/10)=0\\)</span>, and the third points along the first coordinate axis. Their lengths are <span class="math-inline">\\(5\\)</span>, <span class="math-inline">\\(1/2\\)</span>, and <span class="math-inline">\\(1\\)</span>. Divide each column by its length to get <span class="math-inline">\\(Q\\)</span>, and put the lengths on the diagonal of <span class="math-inline">\\(D\\)</span>:

<div class="math-display">
$$
\boxed{Q=\begin{bmatrix}0&0&1\\3/5&4/5&0\\4/5&-3/5&0\end{bmatrix},
\qquad D=\begin{bmatrix}5&0&0\\0&1/2&0\\0&0&1\end{bmatrix}.}
$$
</div>

 The columns of <span class="math-inline">\\(Q\\)</span> are orthonormal, and multiplying on the right by <span class="math-inline">\\(D\\)</span> restores each column's original length. Thus <span class="math-inline">\\(A=QD\\)</span>.
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) Taking determinants of <span class="math-inline">\\(Q^TQ=I\\)</span> gives <span class="math-inline">\\((\det Q)^2=1\\)</span>, since <span class="math-inline">\\(\det(Q^T)=\det(Q)\\)</span>. Thus <span class="math-inline">\\(\det(Q)\\)</span> can be <span class="math-inline">\\(1\\)</span> or <span class="math-inline">\\(-1\\)</span>.

(ii) Expanding our <span class="math-inline">\\(Q\\)</span> along its first row gives <span class="math-inline">\\((3/5)(-3/5)-(4/5)(4/5)=-1\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(2 pts) Use your factorization to find <span class="math-inline">\\(\det(A)\\)</span>.

<details open markdown="1"><summary>Solution</summary>

Since <span class="math-inline">\\(A=QD\\)</span> and <span class="math-inline">\\(D\\)</span> is diagonal,

<div class="math-display">
$$
\det(A)=\det(Q)\det(D)=(-1)(5)(1/2)(1)=\boxed{-5/2}.
$$
</div>

</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) The only nonzero entry in the first row of <span class="math-inline">\\(A\\)</span> is in position <span class="math-inline">\\((1,3)\\)</span>, which has a positive cofactor sign. Thus

<div class="math-display">
$$
\det(A)=1\begin{vmatrix}3&4/10\\4&-3/10\end{vmatrix}
=-9/10-16/10=-5/2.
$$
</div>

 (ii) Volumes scale by <span class="math-inline">\\(\boxed{5/2}\\)</span>.

(iii) The negative sign means the columns, in order, form a **left-handed** basis.
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) Start at the origin. The two adjacent vertices are the columns of <span class="math-inline">\\(A\\)</span>, and the opposite vertex is their sum.

<div style="text-align: center;">
<img src="imgs/hw10-plot-01.png" alt="Coordinate diagram" class="assignment-vector-plot">
</div>

(ii) The vertical diagonal has length <span class="math-inline">\\(3\\)</span>. On either side is a triangle with that diagonal as its base and horizontal height <span class="math-inline">\\(2\\)</span>. The total area is <span class="math-inline">\\(2(\tfrac12\cdot3\cdot2)=\boxed{6}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(2 pts) Compute <span class="math-inline">\\(\det(A)\\)</span> and compare it with the area you found in part (a).

<details open markdown="1"><summary>Solution</summary>

The determinant is <span class="math-inline">\\(2(2)-(-2)(1)=\boxed{6}\\)</span>. It is positive, so it equals the area we found in part (a).
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) The determinant is <span class="math-inline">\\(2t-(-2)(1)=2t+2\\)</span>, which vanishes at <span class="math-inline">\\(\boxed{t=-1}\\)</span>. Then the second column is the negative of the first, so all four vertices lie on one line.

(ii) For <span class="math-inline">\\(\boxed{t&gt;-1}\\)</span>, the determinant <span class="math-inline">\\(2(t+1)\\)</span> is positive, so the shorter turn from the first column to the second is counterclockwise. For <span class="math-inline">\\(\boxed{t&lt;-1}\\)</span>, the determinant is negative, so the turn is clockwise.
</details>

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

<details open markdown="1"><summary>Solution</summary>

Down the second column, the cofactor signs are <span class="math-inline">\\(-,+,-\\)</span>. Keeping each entry's own sign gives

<div class="math-display">
$$
\det(D)=-1\begin{vmatrix}1&3\\3&1\end{vmatrix}
+(-2)\begin{vmatrix}2&-1\\3&1\end{vmatrix}
-2\begin{vmatrix}2&-1\\1&3\end{vmatrix}
=-1(-8)-2(5)-2(7)=\boxed{-16}.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Check your answer by expanding along the first row.

<details open markdown="1"><summary>Solution</summary>

The signs across the first row are <span class="math-inline">\\(+,-,+\\)</span>. This gives

<div class="math-display">
$$
\det(D)=2\begin{vmatrix}-2&3\\2&1\end{vmatrix}
-1\begin{vmatrix}1&3\\3&1\end{vmatrix}
+(-1)\begin{vmatrix}1&-2\\3&2\end{vmatrix}
=2(-8)-1(-8)-1(8)=\boxed{-16}.
$$
</div>

</details>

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

<details open markdown="1"><summary>Solution</summary>

Expand along row 2. Its only nonzero entry is the <span class="math-inline">\\(3\\)</span> in column 3, and deleting that row and column leaves <span class="math-inline">\\(D\\)</span>. The sign is <span class="math-inline">\\((-1)^{2+3}=-1\\)</span>, so <span class="math-inline">\\(\boxed{\det(E)=-3\det(D)=48}\\)</span>.
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) Expanding along the third column gives

<div class="math-display">
$$
\det(B)=a\begin{vmatrix}2&1\\0&2\end{vmatrix}
-b\begin{vmatrix}1&0\\0&2\end{vmatrix}
+c\begin{vmatrix}1&0\\2&1\end{vmatrix}
=4a-2b+c.
$$
</div>

 (ii) This is <span class="math-inline">\\(\vec n\cdot\vec w\\)</span> with <span class="math-inline">\\(\boxed{\vec n=\begin{bmatrix}4\\\\-2\\\\1\end{bmatrix}}\\)</span>.
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) Using the component formula from Homework 9,

<div class="math-display">
$$
\vec u\times\vec v
=\begin{bmatrix}2(2)-0(1)\\0(0)-1(2)\\1(1)-2(0)\end{bmatrix}
=\begin{bmatrix}4\\-2\\1\end{bmatrix}.
$$
</div>

 These are exactly the three signed cofactors from part (a), so <span class="math-inline">\\(\det(B)=(\vec u\times\vec v)\cdot\vec w\\)</span>.

(ii) Switching the first two vectors negates their cross product. Its dot product with <span class="math-inline">\\(\vec w\\)</span> also changes sign, just as exchanging two columns changes the sign of a determinant.
</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) With <span class="math-inline">\\(a=b=1\\)</span>, the determinant is <span class="math-inline">\\(4-2+c=2+c\\)</span>. Volume is the absolute value, so <span class="math-inline">\\(2+c=6\\)</span> or <span class="math-inline">\\(2+c=-6\\)</span>. Hence <span class="math-inline">\\(\boxed{c=4\text{ or }c=-8}\\)</span>.

(ii) The choice <span class="math-inline">\\(c=4\\)</span> gives positive determinant and a right-handed basis.
</details>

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

<details open markdown="1"><summary>Solution</summary>

The volume gives <span class="math-inline">\\(|\det(B)|=48\\)</span>, and right-handedness gives the sign, so <span class="math-inline">\\(\det(B)=48\\)</span>. Halve column 3 to get determinant <span class="math-inline">\\(24\\)</span>. Subtract three times column 1 from column 2 to recover <span class="math-inline">\\(\vec v&#95;1\\)</span> there; the determinant is still <span class="math-inline">\\(24\\)</span>. Finally, swap the first two columns. We now have <span class="math-inline">\\(A\\)</span>, so <span class="math-inline">\\(\boxed{\det(A)=-24}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Recover the missing pivot <span class="math-inline">\\(k\\)</span> from the factorization.

<details open markdown="1"><summary>Solution</summary>

One row swap gives <span class="math-inline">\\(\det(P)=-1\\)</span>. Since <span class="math-inline">\\(L\\)</span> and <span class="math-inline">\\(U\\)</span> are triangular, their determinants are the products of their diagonal entries: <span class="math-inline">\\(\det(L)=1\\)</span> and <span class="math-inline">\\(\det(U)=2(-3)k=-6k\\)</span>. Taking determinants of <span class="math-inline">\\(PA=LU\\)</span> gives

<div class="math-display">
$$
(-1)(-24)=1(-6k),\qquad \boxed{k=-4}.
$$
</div>

</details>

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

<details open markdown="1"><summary>Solution</summary>

(i) Scaling <span class="math-inline">\\(A\\)</span> by 2 scales each of its three columns by 2, so <span class="math-inline">\\(\boxed{\det(2A)=2^3(-24)=-192}\\)</span>.

(ii) The product rule gives <span class="math-inline">\\(\boxed{\det(A^2)=(-24)^2=576}\\)</span>.

(iii) Finally, <span class="math-inline">\\(AA^{-1}=I\\)</span> gives <span class="math-inline">\\(\det(A)\det(A^{-1})=1\\)</span>, so <span class="math-inline">\\(\boxed{\det(A^{-1})=-1/24}\\)</span>.
</details>
</div>
</div>

</div>

{% endraw %}
