---
layout: page
title: "Homework 9: Orthogonality and Least Squares"
description: "Homework 9: Orthogonality and Least Squares problems."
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

# Homework 9: Orthogonality and Least Squares

**due** Tuesday, November 24th at 11:59PM

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/homeworks/hw09/hw09.pdf" target="_blank">View as PDF ✏️</a>
<a class="btn btn-info assignment-pdf-button" href="/resources/homeworks/hw09/hw09-solutions.pdf" target="_blank">Solutions PDF ✅</a>
<a class="btn btn-info assignment-pdf-button colab-btn" href="https://colab.research.google.com/github/math-124/fa26-code/blob/main/homeworks/hw09/hw09.ipynb" target="_blank"><img src="/assets/site-images/google-colab.png" alt="" aria-hidden="true"> Google Colab</a>
</div>

{: .yellow }
<div markdown="1">
Write your solutions to the following problems either by writing them on a piece of paper or on a tablet and scanning your answers as a PDF. Note that you are not allowed to use LaTeX, Google Docs, or any other digital document creation software to type your answers. Homeworks are due to Pensive by 11:59PM on the due date. See the [syllabus](https://math124.org/syllabus/#homework) for details on the slip day policy.

Homework will be evaluated not only on the correctness of your answers, but on your ability to present your ideas clearly and logically. You should always explain and justify your conclusions, using sound reasoning. Your goal should be to convince the reader of your assertions. If a question does not require explanation, it will be explicitly stated.

Before proceeding, make sure you're familiar with the [collaboration policy](https://math124.org/syllabus/#collaboration-and-generative-ai-policy).
</div>

---

## Problems

- [Problem 1: Midterm 2 Reflection](#problem-1-midterm-2-reflection-6-pts)
- [Problem 2: Complete the QR factorization](#problem-2-complete-the-qr-factorization-8-pts)
- [Problem 3: Completing an orthogonal matrix](#problem-3-completing-an-orthogonal-matrix-20-pts)
- [Problem 4: The cross product and orientation](#problem-4-the-cross-product-and-orientation-16-pts)
- [Problem 5: Rotations, reflections, and their compositions](#problem-5-rotations-reflections-and-their-compositions-22-pts)
- [Problem 6: Orthonormal columns and least squares](#problem-6-orthonormal-columns-and-least-squares-16-pts)
- [Problem 7: Predicting Billy's tips: use a computer](#problem-7-predicting-billys-tips-use-a-computer-12-pts)

---

Total Points: <span class="math-inline">\\(6+8+20+16+22+16+12=100\\)</span>.

---

{: .yellow }
> Using one slip day extends this homework's deadline to **Monday, November 30th at 11:59PM**. We don't recommend leaving the entire homework to the last minute, because the next homework is due **Friday, December 4th**.
>
> While working on this homework, refer to [Chapter 6](https://notes.math124.org/ch06/06-01/) and Chapter 7 (coming soon).

---

## Problem 1: Midterm 2 Reflection (6 pts)

Write a response to the following prompt and include it in your homework PDF:

> Think of one specific topic you struggled with while studying for Midterm 2. What did you do to make sense of it, and how did it go on the exam? If you were studying for Midterm 2 again, what would you do differently?

**This problem is graded on completion.** Make an honest effort to respond to the prompt, and you will receive full credit. Your explanation does not need to be polished or perfect.

---

## Problem 2: Complete the QR factorization (8 pts)

The following is a partially completed QR factorization <span class="math-inline">\\(A=QR\\)</span>. Fill in every missing entry so that the columns of <span class="math-inline">\\(Q\\)</span> are orthonormal and <span class="math-inline">\\(R\\)</span> is upper triangular with positive diagonal entries.

<div class="math-display">
$$
\underbrace{\begin{bmatrix}
3&3&0\\3&-5&12\\3&-5&-2\\3&3&-2
\end{bmatrix}}_A
=
\underbrace{\begin{bmatrix}
1/2&1/2&1/10\\
\boxed{\phantom{-10}}&-1/2&7/10\\
1/2&\boxed{\phantom{-10}}&-7/10\\
1/2&1/2&\boxed{\phantom{-10}}
\end{bmatrix}}_Q
\underbrace{\begin{bmatrix}
\boxed{\phantom{-10}}&\boxed{\phantom{-10}}&4\\0&8&\boxed{\phantom{-10}}\\0&0&\boxed{\phantom{-10}}
\end{bmatrix}}_R.
$$
</div>

 Explain how you found the missing entries. Check that the completed factors satisfy <span class="math-inline">\\(Q^TQ=I\\)</span> and <span class="math-inline">\\(QR=A\\)</span>.

<details markdown="1"><summary>Solution</summary>

The completed factorization is

<div class="math-display">
$$
\begin{bmatrix}3&3&0\\3&-5&12\\3&-5&-2\\3&3&-2\end{bmatrix}
=
\underbrace{\begin{bmatrix}
\frac12&\frac12&\frac1{10}\\
\frac12&-\frac12&\frac7{10}\\
\frac12&-\frac12&-\frac7{10}\\
\frac12&\frac12&-\frac1{10}
\end{bmatrix}}_Q
\underbrace{\begin{bmatrix}6&-2&4\\0&8&-6\\0&0&10\end{bmatrix}}_R.
$$
</div>

 Here is one way to find the entries. The first column of <span class="math-inline">\\(A\\)</span> is <span class="math-inline">\\(r&#95;{11}\vec u&#95;1\\)</span>. Its first entry gives <span class="math-inline">\\(3=r&#95;{11}/2\\)</span>, so <span class="math-inline">\\(r&#95;{11}=6\\)</span>, and the missing entry in <span class="math-inline">\\(\vec u&#95;1\\)</span> is <span class="math-inline">\\(1/2\\)</span>. If the missing entry in <span class="math-inline">\\(\vec u&#95;2\\)</span> is <span class="math-inline">\\(t\\)</span>, orthogonality with <span class="math-inline">\\(\vec u&#95;1\\)</span> gives

<div class="math-display">
$$
\frac14-\frac14+\frac t2+\frac14=0,\qquad t=-\frac12.
$$
</div>

 If the missing entry in <span class="math-inline">\\(\vec u&#95;3\\)</span> is <span class="math-inline">\\(s\\)</span>, orthogonality with <span class="math-inline">\\(\vec u&#95;1\\)</span> gives

<div class="math-display">
$$
\frac1{20}+\frac7{20}-\frac7{20}+\frac s2=0,\qquad s=-\frac1{10}.
$$
</div>

 Writing the columns of <span class="math-inline">\\(A\\)</span> as <span class="math-inline">\\(\vec v&#95;1,\vec v&#95;2,\vec v&#95;3\\)</span>, their coefficients in this orthonormal basis are dot products:

<div class="math-display">
$$
\vec u_1\cdot\vec v_2=-2,\qquad
\vec u_2\cdot\vec v_3=-6,\qquad
\vec u_3\cdot\vec v_3=10.
$$
</div>

 For the check, the squared lengths of the columns of <span class="math-inline">\\(Q\\)</span> are <span class="math-inline">\\(4/4\\)</span>, <span class="math-inline">\\(4/4\\)</span>, and <span class="math-inline">\\((1+49+49+1)/100\\)</span>, all equal to one. Their pairwise dot products are

<div class="math-display">
$$
\frac{1-1-1+1}{4}=0,\quad
\frac{1+7-7-1}{20}=0,\quad
\frac{1-7+7-1}{20}=0.
$$
</div>

 Thus <span class="math-inline">\\(Q^TQ=I\\)</span>. Finally,

<div class="math-display">
$$
6\vec u_1=\vec v_1,\qquad
-2\vec u_1+8\vec u_2=\vec v_2,\qquad
4\vec u_1-6\vec u_2+10\vec u_3=\vec v_3,
$$
</div>

 which verifies <span class="math-inline">\\(QR=A\\)</span> column by column.
</details>

---

## Problem 3: Completing an orthogonal matrix (20 pts)

Let

<div class="math-display">
$$
Q_1=\begin{bmatrix}
\frac3{13}&\frac{12}{17}\\
\frac4{13}&-\frac{12}{17}\\
\frac{12}{13}&\frac1{17}
\end{bmatrix}
=\begin{bmatrix}|&|\\\vec{u}_1&\vec{u}_2\\|&|\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Compute <span class="math-inline">\\(Q&#95;1^TQ&#95;1\\)</span> and <span class="math-inline">\\(Q&#95;1Q&#95;1^T\\)</span> to check that <span class="math-inline">\\(Q&#95;1^TQ&#95;1=I\\)</span>, but <span class="math-inline">\\(Q&#95;1Q&#95;1^T\ne I\\)</span>.

<details markdown="1"><summary>Solution</summary>

We have

<div class="math-display">
$$
\vec u_1\cdot\vec u_1=\frac{9+16+144}{169}=1,\quad
\vec u_2\cdot\vec u_2=\frac{144+144+1}{289}=1,\quad
\vec u_1\cdot\vec u_2=\frac{36-48+12}{221}=0.
$$
</div>

 Consequently,

<div class="math-display">
$$
Q_1^TQ_1=I,\qquad
Q_1Q_1^T=\frac1{48841}
\begin{bmatrix}
26937&-20868&12432\\
-20868&28960&11844\\
12432&11844&41785
\end{bmatrix}\ne I.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) Find a third column <span class="math-inline">\\(\vec{u}&#95;3\\)</span> so that the <span class="math-inline">\\(3\times3\\)</span> matrix

<div class="math-display">
$$
Q=\begin{bmatrix}|&|&|\\\vec{u}_1&\vec{u}_2&\vec{u}_3\\|&|&|\end{bmatrix}
$$
</div>

 is orthogonal. Do this by the following method:

Pick a random vector <span class="math-inline">\\(\vec{v}&#95;3\\)</span> that is not in the span of <span class="math-inline">\\(\vec{u}&#95;1\\)</span> and <span class="math-inline">\\(\vec{u}&#95;2\\)</span>. Apply Gram--Schmidt to <span class="math-inline">\\(\vec{u}&#95;1,\vec{u}&#95;2,\vec{v}&#95;3\\)</span> to obtain the third column <span class="math-inline">\\(\vec{u}&#95;3\\)</span>. Write down the resulting orthogonal matrix <span class="math-inline">\\(Q\\)</span>.

<details markdown="1"><summary>Solution</summary>

Choose <span class="math-inline">\\(\vec v&#95;3=\begin{bmatrix}1\\\\0\\\\0\end{bmatrix}\\)</span>. Since the first two vectors are already orthonormal, subtract their projections:

<div class="math-display">
$$
\vec z=\vec v_3-(\vec v_3\cdot\vec u_1)\vec u_1
                 -(\vec v_3\cdot\vec u_2)\vec u_2
=\begin{bmatrix}1\\0\\0\end{bmatrix}
-\frac3{13}\vec u_1-\frac{12}{17}\vec u_2
=\frac{148}{48841}\begin{bmatrix}148\\141\\-84\end{bmatrix}.
$$
</div>

 This is nonzero, confirming that our starting vector was outside the span. Since <span class="math-inline">\\(148^2+141^2+84^2=48841=221^2\\)</span>, we have <span class="math-inline">\\(\|\vec z\|=148/221\\)</span>. Dividing by this length gives

<div class="math-display">
$$
\vec u_3=\begin{bmatrix}\frac{148}{221}\\\frac{141}{221}\\-\frac{84}{221}\end{bmatrix},
\qquad
\boxed{Q=\begin{bmatrix}
\frac3{13}&\frac{12}{17}&\frac{148}{221}\\
\frac4{13}&-\frac{12}{17}&\frac{141}{221}\\
\frac{12}{13}&\frac1{17}&-\frac{84}{221}
\end{bmatrix}.}
$$
</div>

 Other starting vectors may give the negative of this third column.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Now we'll use a different method. Use the methods we learned previously to find an equation for the plane spanned by <span class="math-inline">\\(\vec{u}&#95;1\\)</span> and <span class="math-inline">\\(\vec{u}&#95;2\\)</span>. Use this equation to find a nonzero vector perpendicular to both columns, and normalize it to length one. Write down the resulting orthogonal matrix <span class="math-inline">\\(Q\\)</span>.

<details markdown="1"><summary>Solution</summary>

An equation <span class="math-inline">\\(ax+by+cz=0\\)</span> for the plane must hold on both given vectors. Clearing their denominators gives

<div class="math-display">
$$
3a+4b+12c=0,\qquad 12a-12b+c=0.
$$
</div>

 From the second equation <span class="math-inline">\\(c=-12a+12b\\)</span>. Substitution in the first gives <span class="math-inline">\\(-141a+148b=0\\)</span>. Taking <span class="math-inline">\\(a=148\\)</span> gives <span class="math-inline">\\(b=141\\)</span> and <span class="math-inline">\\(c=-84\\)</span>. The plane therefore has equation

<div class="math-display">
$$
148x+141y-84z=0.
$$
</div>

 Its normal vector is <span class="math-inline">\\(\begin{bmatrix}148\\\\141\\\\-84\end{bmatrix}\\)</span>. Normalizing gives the same <span class="math-inline">\\(\vec u&#95;3\\)</span> and <span class="math-inline">\\(Q\\)</span> as in (b).
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(1 pt) How many choices are there for the third column <span class="math-inline">\\(\vec{u}&#95;3\\)</span>? Explain your answer.

<details markdown="1"><summary>Solution</summary>

Every vector perpendicular to the first two columns lies on the normal line. There are exactly two unit vectors on this line:

<div class="math-display">
$$
\boxed{\vec u_3=\pm\begin{bmatrix}\frac{148}{221}\\\frac{141}{221}\\-\frac{84}{221}\end{bmatrix}.}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">e)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Check that <span class="math-inline">\\(QQ^T=I\\)</span> as well. What does this tell you about the rows of <span class="math-inline">\\(Q\\)</span>? Write down the orthonormal basis of <span class="math-inline">\\(\mathbb{R}^3\\)</span> given by this relation, expressing the vectors as column vectors.

<details markdown="1"><summary>Solution</summary>

Use the choice of <span class="math-inline">\\(Q\\)</span> in (b). With denominator <span class="math-inline">\\(221\\)</span>, the numerators of its rows are

<div class="math-display">
$$
(51,156,148),\qquad(68,-156,141),\qquad(204,13,-84).
$$
</div>

 Their squared lengths are respectively

<div class="math-display">
$$
51^2+156^2+148^2=48841,\quad
68^2+156^2+141^2=48841,\quad
204^2+13^2+84^2=48841.
$$
</div>

 The three dot-product numerators are

<div class="math-display">
$$
3468-24336+20868=0,\quad
10404+2028-12432=0,\quad
13872-2028-11844=0.
$$
</div>

 Dividing by <span class="math-inline">\\(221^2\\)</span> proves <span class="math-inline">\\(QQ^T=I\\)</span>. Thus the rows, written as column vectors, give another orthonormal basis:

<div class="math-display">
$$
\boxed{
\begin{bmatrix}\frac3{13}\\\frac{12}{17}\\\frac{148}{221}\end{bmatrix},\quad
\begin{bmatrix}\frac4{13}\\-\frac{12}{17}\\\frac{141}{221}\end{bmatrix},\quad
\begin{bmatrix}\frac{12}{13}\\\frac1{17}\\-\frac{84}{221}\end{bmatrix}.}
$$
</div>

 Choosing the other third column changes the sign of the last coordinate in each of these vectors.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">f)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Let

<div class="math-display">
$$
\vec x=\begin{bmatrix}5\\14\\6\end{bmatrix}.
$$
</div>

 Use your completed matrix <span class="math-inline">\\(Q\\)</span> from part (b) to find scalars <span class="math-inline">\\(c&#95;1,c&#95;2,c&#95;3\\)</span> such that

<div class="math-display">
$$
\vec x=c_1\vec u_1+c_2\vec u_2+c_3\vec u_3.
$$
</div>

 Explain how the fact that <span class="math-inline">\\(Q\\)</span> is orthogonal allows you to find these coordinates.

<details markdown="1"><summary>Solution</summary>

Writing <span class="math-inline">\\(\vec c=\begin{bmatrix}c&#95;1&amp;c&#95;2&amp;c&#95;3\end{bmatrix}^T\\)</span>, we want <span class="math-inline">\\(Q\vec c=\vec x\\)</span>. Since <span class="math-inline">\\(Q\\)</span> is orthogonal, <span class="math-inline">\\(Q^{-1}=Q^T\\)</span>, so <span class="math-inline">\\(\vec c=Q^T\vec x\\)</span>. For the matrix <span class="math-inline">\\(Q\\)</span> displayed in part (b),

<div class="math-display">
$$
Q^T\vec x
=\begin{bmatrix}
(3(5)+4(14)+12(6))/13\\
(12(5)-12(14)+6)/17\\
(148(5)+141(14)-84(6))/221
\end{bmatrix}
=\boxed{\begin{bmatrix}11\\-6\\10\end{bmatrix}}.
$$
</div>

 Thus <span class="math-inline">\\(\vec x=11\vec u&#95;1-6\vec u&#95;2+10\vec u&#95;3\\)</span>. If the opposite choice of <span class="math-inline">\\(\vec u&#95;3\\)</span> was used in part (b), the coordinates are instead <span class="math-inline">\\(11,-6,-10\\)</span>.
</details>

</div>
</div>

</div>

---

## Problem 4: The cross product and orientation (16 pts)

For vectors <span class="math-inline">\\(\style{color:rgb(176,79,9)}{\boldsymbol{\vec a}},\style{color:rgb(29,78,216)}{\boldsymbol{\vec b}}\\)</span> in <span class="math-inline">\\(\mathbb{R}^3\\)</span>, their *cross product* is the vector

<div class="math-display">
$$
\style{color:rgb(162,28,88)}{\boldsymbol{\vec c}}
=\style{color:rgb(176,79,9)}{\boldsymbol{\vec a}}\times\style{color:rgb(29,78,216)}{\boldsymbol{\vec b}}
=\begin{bmatrix}\style{color:rgb(162,28,88)}{\boldsymbol{c_1}}\\\style{color:rgb(162,28,88)}{\boldsymbol{c_2}}\\\style{color:rgb(162,28,88)}{\boldsymbol{c_3}}\end{bmatrix}
=\begin{bmatrix}
\style{color:rgb(176,79,9)}{\boldsymbol{a_2}}\style{color:rgb(29,78,216)}{\boldsymbol{b_3}}-\style{color:rgb(176,79,9)}{\boldsymbol{a_3}}\style{color:rgb(29,78,216)}{\boldsymbol{b_2}}\\
\style{color:rgb(176,79,9)}{\boldsymbol{a_3}}\style{color:rgb(29,78,216)}{\boldsymbol{b_1}}-\style{color:rgb(176,79,9)}{\boldsymbol{a_1}}\style{color:rgb(29,78,216)}{\boldsymbol{b_3}}\\
\style{color:rgb(176,79,9)}{\boldsymbol{a_1}}\style{color:rgb(29,78,216)}{\boldsymbol{b_2}}-\style{color:rgb(176,79,9)}{\boldsymbol{a_2}}\style{color:rgb(29,78,216)}{\boldsymbol{b_1}}
\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(2 pts) In this part only, consider the vectors

<div class="math-display">
$$
\vec u=\begin{bmatrix}7\\-4\\9\end{bmatrix},\qquad
\vec v=\begin{bmatrix}-6\\8\\5\end{bmatrix}.
$$
</div>

 Compute <span class="math-inline">\\(\vec u\times\vec v\\)</span>. Then compute <span class="math-inline">\\(\vec u\cdot(\vec u\times\vec v)\\)</span> and <span class="math-inline">\\(\vec v\cdot(\vec u\times\vec v)\\)</span> to show that the cross product is orthogonal to both <span class="math-inline">\\(\vec u\\)</span> and <span class="math-inline">\\(\vec v\\)</span>.

<details markdown="1"><summary>Solution</summary>

Using the formula,

<div class="math-display">
$$
\vec u\times\vec v
=\begin{bmatrix}(-4)(5)-9(8)\\9(-6)-7(5)\\7(8)-(-4)(-6)\end{bmatrix}
=\boxed{\begin{bmatrix}-92\\-89\\32\end{bmatrix}}.
$$
</div>

 The dot products are

<div class="math-display">
$$
\vec u\cdot(\vec u\times\vec v)=7(-92)+(-4)(-89)+9(32)=-644+356+288=0,
$$
</div>



<div class="math-display">
$$
\vec v\cdot(\vec u\times\vec v)=(-6)(-92)+8(-89)+5(32)=552-712+160=0.
$$
</div>

 Both dot products are zero, so <span class="math-inline">\\(\vec u\times\vec v\\)</span> is orthogonal to both vectors.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(1 pt) Compute <span class="math-inline">\\(\vec e&#95;1\times\vec e&#95;2\\)</span> and <span class="math-inline">\\(\vec e&#95;2\times\vec e&#95;1\\)</span>, where <span class="math-inline">\\(\vec e&#95;1,\vec e&#95;2,\vec e&#95;3\\)</span> are the standard basis vectors. What happens when you reverse the order?

<details markdown="1"><summary>Solution</summary>

Substituting the standard basis vectors into the defining formula gives

<div class="math-display">
$$
\vec e_1\times\vec e_2=\begin{bmatrix}0\\0\\1\end{bmatrix}=\vec e_3,
\qquad
\vec e_2\times\vec e_1=\begin{bmatrix}0\\0\\-1\end{bmatrix}=-\vec e_3.
$$
</div>

 Reversing the order changes the sign. More generally, the formula gives <span class="math-inline">\\(\vec b\times\vec a=-(\vec a\times\vec b)\\)</span>.
</details>

For the rest of this problem, let's consider the arbitrary vectors

<div class="math-display">
$$
\style{color:rgb(176,79,9)}{\boldsymbol{\vec a}}=\begin{bmatrix}\style{color:rgb(176,79,9)}{\boldsymbol{a_1}}\\\style{color:rgb(176,79,9)}{\boldsymbol{a_2}}\\\style{color:rgb(176,79,9)}{\boldsymbol{a_3}}\end{bmatrix},\qquad
\style{color:rgb(29,78,216)}{\boldsymbol{\vec b}}=\begin{bmatrix}\style{color:rgb(29,78,216)}{\boldsymbol{b_1}}\\\style{color:rgb(29,78,216)}{\boldsymbol{b_2}}\\\style{color:rgb(29,78,216)}{\boldsymbol{b_3}}\end{bmatrix}.
$$
</div>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Verify directly from the formula that

<div class="math-display">
$$
\vec a\cdot(\vec a\times\vec b)=0,\qquad
\vec b\cdot(\vec a\times\vec b)=0.
$$
</div>

 Thus the cross product is perpendicular to both input vectors.

<details markdown="1"><summary>Solution</summary>

Expanding the first dot product gives

<div class="math-display">
$$
\begin{aligned}
\vec a\cdot(\vec a\times\vec b)
&=a_1(a_2b_3-a_3b_2)+a_2(a_3b_1-a_1b_3)
+a_3(a_1b_2-a_2b_1)\\
&=a_1a_2b_3-a_1a_3b_2+a_2a_3b_1
-a_1a_2b_3+a_1a_3b_2-a_2a_3b_1=0.
\end{aligned}
$$
</div>

 For the second,

<div class="math-display">
$$
\begin{aligned}
\vec b\cdot(\vec a\times\vec b)
&=b_1(a_2b_3-a_3b_2)+b_2(a_3b_1-a_1b_3)
+b_3(a_1b_2-a_2b_1)\\
&=a_2b_1b_3-a_3b_1b_2+a_3b_1b_2
-a_1b_2b_3+a_1b_2b_3-a_2b_1b_3=0.
\end{aligned}
$$
</div>

 In each case the terms cancel in pairs, proving perpendicularity.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Verify that

<div class="math-display">
$$
\|\vec a\times\vec b\|^2
=\|\vec a\|^2\|\vec b\|^2-(\vec a\cdot\vec b)^2.
$$
</div>

 <em>Hint: Expand both sides and collect terms.</em>

<details markdown="1"><summary>Solution</summary>

Expanding the sum of the squares of the cross-product coordinates gives

<div class="math-display">
$$
\begin{aligned}
\|\vec a\times\vec b\|^2
&=(a_2b_3-a_3b_2)^2+(a_3b_1-a_1b_3)^2+(a_1b_2-a_2b_1)^2\\
&=a_2^2b_3^2+a_3^2b_2^2+a_3^2b_1^2+a_1^2b_3^2
+a_1^2b_2^2+a_2^2b_1^2\\
&\quad-2(a_2a_3b_2b_3+a_1a_3b_1b_3+a_1a_2b_1b_2).
\end{aligned}
$$
</div>

 On the other side, expand

<div class="math-display">
$$
(a_1^2+a_2^2+a_3^2)(b_1^2+b_2^2+b_3^2)
-(a_1b_1+a_2b_2+a_3b_3)^2.
$$
</div>

 The three terms <span class="math-inline">\\(a&#95;1^2b&#95;1^2,a&#95;2^2b&#95;2^2,a&#95;3^2b&#95;3^2\\)</span> cancel. The six remaining square terms and the three negative mixed terms are exactly those displayed above. This verifies the identity.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">e)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) For nonzero vectors <span class="math-inline">\\(\vec a,\vec b\\)</span>, let <span class="math-inline">\\(\theta\\)</span> be the angle between them. Deduce that

<div class="math-display">
$$
\|\vec a\times\vec b\|=\|\vec a\|\,\|\vec b\|\sin\theta.
$$
</div>

 <em>Hint: Use <span class="math-inline">\\(\vec a\cdot\vec b=\|\vec a\|\|\vec b\|\cos\theta\\)</span> and <span class="math-inline">\\(1-\cos^2\theta=\sin^2\theta\\)</span>.</em>

Explain why this is the area of the parallelogram with sides <span class="math-inline">\\(\vec a,\vec b\\)</span>. In particular, what is the length of their cross product if they are perpendicular unit vectors?

<details markdown="1"><summary>Solution</summary>

Use the dot-product formula:

<div class="math-display">
$$
\begin{aligned}
\|\vec a\times\vec b\|^2
&=\|\vec a\|^2\|\vec b\|^2-
\bigl(\|\vec a\|\,\|\vec b\|\cos\theta\bigr)^2\\
&=\|\vec a\|^2\|\vec b\|^2(1-\cos^2\theta)\\
&=\|\vec a\|^2\|\vec b\|^2\sin^2\theta.
\end{aligned}
$$
</div>

 Taking square roots gives

<div class="math-display">
$$
\boxed{\|\vec a\times\vec b\|=\|\vec a\|\,\|\vec b\|\sin\theta,}
$$
</div>

 since <span class="math-inline">\\(0\leq\theta\leq\pi\\)</span> makes <span class="math-inline">\\(\sin\theta\geq0\\)</span>. The parallelogram has base <span class="math-inline">\\(\|\vec a\|\\)</span> and perpendicular height <span class="math-inline">\\(\|\vec b\|\sin\theta\\)</span>, so this is its area. Parallel vectors give zero area and zero cross product; if either vector is zero, the same conclusion holds directly. For perpendicular unit vectors, the length is <span class="math-inline">\\(1\cdot1\cdot\sin(\pi/2)=1\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">f)</div>
<div class="assignment-part-content" markdown="1">
(1 pt) Its direction follows the *right-hand rule*: curl the fingers of your right hand from the first vector toward the second through the smaller angle; your thumb points along their cross product. In particular,

<div class="math-display">
$$
\vec u_1,\quad\vec u_2,\quad\vec u_1\times\vec u_2
$$
</div>

 form a *right-handed orthonormal basis* when <span class="math-inline">\\(\vec u&#95;1,\vec u&#95;2\\)</span> are perpendicular unit vectors. Replacing the third vector by its negative gives a *left-handed* basis.

<img src="imgs/hw09-plot-01.png" alt="Coordinate diagram" class="assignment-vector-plot">

The picture is viewed from the tip of the third vector toward the origin; the circled dot means that vector points out of the page. In a right-handed basis the turn from the first vector to the second is counterclockwise in this view.

Using your answers to (b), classify the ordered bases <span class="math-inline">\\((\vec e&#95;1,\vec e&#95;2,\vec e&#95;3)\\)</span> and <span class="math-inline">\\((\vec e&#95;2,\vec e&#95;1,\vec e&#95;3)\\)</span> as right-handed or left-handed.

<details markdown="1"><summary>Solution</summary>

The basis <span class="math-inline">\\((\vec e&#95;1,\vec e&#95;2,\vec e&#95;3)\\)</span> is right-handed because the cross product of its first two vectors is its third vector. The basis <span class="math-inline">\\((\vec e&#95;2,\vec e&#95;1,\vec e&#95;3)\\)</span> is left-handed because the cross product of its first two vectors is the negative of its third vector. Thus swapping the first two vectors reverses handedness.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">g)</div>
<div class="assignment-part-content" markdown="1">
(2 pts) Compute <span class="math-inline">\\(\vec u&#95;1\times\vec u&#95;2\\)</span> for the two columns of <span class="math-inline">\\(Q&#95;1\\)</span> in Problem 3. Compare this with your two possible third columns. Which choice makes the columns of the completed matrix <span class="math-inline">\\(Q\\)</span> a right-handed orthonormal basis?

<details markdown="1"><summary>Solution</summary>

Using the given columns,

<div class="math-display">
$$
\vec u_1\times\vec u_2
=\frac1{13\cdot17}
\begin{bmatrix}
4\cdot1-12(-12)\\
12\cdot12-3\cdot1\\
3(-12)-4\cdot12
\end{bmatrix}
=\begin{bmatrix}\frac{148}{221}\\\frac{141}{221}\\-\frac{84}{221}\end{bmatrix}.
$$
</div>

 This is already a unit vector, since the first two columns are perpendicular unit vectors. Consequently, the choice

<div class="math-display">
$$
\boxed{\vec u_3=\begin{bmatrix}\frac{148}{221}\\\frac{141}{221}\\-\frac{84}{221}\end{bmatrix}}
$$
</div>

 makes the columns right-handed. Choosing its negative makes them left-handed. The matrix displayed in the solution to Problem 3(b) has right-handed columns.
</details>

</div>
</div>

</div>

---

## Problem 5: Rotations, reflections, and their compositions (22 pts)

In this problem, we will explore the compositions of rotations and reflections, two types of linear transformations we have already studied earlier in the semester.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) Recall that the matrix representing counterclockwise rotation by <span class="math-inline">\\(\theta\\)</span> is

<div class="math-display">
$$
R_\theta=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}.
$$
</div>

 Let's use the fact that rotating by <span class="math-inline">\\(\alpha\\)</span> and then by <span class="math-inline">\\(\beta\\)</span> is the same as rotating by <span class="math-inline">\\(\alpha+\beta\\)</span> to recover the trigonometric identities you learned about in high school.

Let <span class="math-inline">\\(R&#95;\alpha\\)</span> and <span class="math-inline">\\(R&#95;\beta\\)</span> be matrices that represent counterclockwise rotations by <span class="math-inline">\\(\alpha\\)</span> and <span class="math-inline">\\(\beta\\)</span>, respectively. Find <span class="math-inline">\\(R&#95;\beta R&#95;\alpha\\)</span>, and use it to find formulas for <span class="math-inline">\\(\cos(\alpha+\beta)\\)</span> and <span class="math-inline">\\(\sin(\alpha+\beta)\\)</span>.

<details markdown="1"><summary>Solution</summary>

Applying <span class="math-inline">\\(R&#95;\alpha\\)</span> first and <span class="math-inline">\\(R&#95;\beta\\)</span> second gives <span class="math-inline">\\(R&#95;{\alpha+\beta}\\)</span>, so

<div class="math-display">
$$
R_\beta R_\alpha=R_{\alpha+\beta}.
$$
</div>

 Multiplication gives

<div class="math-display">
$$
R_\beta R_\alpha=
\begin{bmatrix}
\cos\beta\cos\alpha-\sin\beta\sin\alpha&
-\cos\beta\sin\alpha-\sin\beta\cos\alpha\\
\sin\beta\cos\alpha+\cos\beta\sin\alpha&
-\sin\beta\sin\alpha+\cos\beta\cos\alpha
\end{bmatrix}.
$$
</div>

 Comparing the first columns yields

<div class="math-display">
$$
\boxed{
$$
</div>

\begin{aligned}
\cos(\alpha+\beta)&=\cos\alpha\cos\beta-\sin\alpha\sin\beta,

\sin(\alpha+\beta)&=\sin\alpha\cos\beta+\cos\alpha\sin\beta.
\end{aligned}

<div class="math-display">
$$
}
$$
</div>

 Replacing <span class="math-inline">\\(\beta\\)</span> by <span class="math-inline">\\(-\beta\\)</span> and using that cosine is even and sine is odd gives

<div class="math-display">
$$
\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta,\qquad
\sin(\alpha-\beta)=\sin\alpha\cos\beta-\cos\alpha\sin\beta.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) Reflecting a vector across a line means reflecting its tip across that line while keeping its tail at the origin. Let <span class="math-inline">\\(H&#95;\alpha\\)</span> represent reflection across the line through the origin making angle <span class="math-inline">\\(\alpha\\)</span> with the positive <span class="math-inline">\\(x\\)</span>-axis.

Use geometry to show that

<div class="math-display">
$$
H_\alpha=\begin{bmatrix}\cos(2\alpha)&\sin(2\alpha)\\\sin(2\alpha)&-\cos(2\alpha)\end{bmatrix}.
$$
</div>

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Draw the line, the standard basis vectors <span class="math-inline">\\(\vec e&#95;1\\)</span> and <span class="math-inline">\\(\vec e&#95;2\\)</span>, and their reflections. Label the relevant angles.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Find the coordinates of the two reflected vectors, then use them as the columns of <span class="math-inline">\\(H&#95;\alpha\\)</span>.

</div></li>
</ol>

<details markdown="1"><summary>Solution</summary>

Reflection sends a vector at angle <span class="math-inline">\\(t\\)</span> to a vector of the same length at angle <span class="math-inline">\\(2\alpha-t\\)</span>. The first standard basis vector has angle zero, so its image is <span class="math-inline">\\(\begin{bmatrix}\cos(2\alpha)\\\\\sin(2\alpha)\end{bmatrix}\\)</span>. The second has angle <span class="math-inline">\\(\pi/2\\)</span>, so its image is

<div class="math-display">
$$
\begin{bmatrix}\cos(2\alpha-\pi/2)\\\sin(2\alpha-\pi/2)\end{bmatrix}
=\begin{bmatrix}\sin(2\alpha)\\-\cos(2\alpha)\end{bmatrix}.
$$
</div>

 These images are the columns of the matrix. Therefore

<div class="math-display">
$$
\boxed{H_\alpha=\begin{bmatrix}\cos(2\alpha)&\sin(2\alpha)\\
\sin(2\alpha)&-\cos(2\alpha)\end{bmatrix}.}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(6 pts) The lines <span class="math-inline">\\(\ell&#95;\alpha\\)</span> and <span class="math-inline">\\(\ell&#95;\beta\\)</span> below pass through the origin and make angles <span class="math-inline">\\(\alpha\\)</span> and <span class="math-inline">\\(\beta\\)</span> with the positive <span class="math-inline">\\(x\\)</span>-axis. Consider <span class="math-inline">\\(H&#95;\beta H&#95;\alpha\\)</span>: first reflect across <span class="math-inline">\\(\ell&#95;\alpha\\)</span>, then across <span class="math-inline">\\(\ell&#95;\beta\\)</span>.

Do not use matrix multiplication in this part.

<ol class="assignment-enumeration" markdown="1">
<li markdown="1">
<div class="assignment-enumeration-label">(i)</div>
<div class="assignment-enumeration-content" markdown="1">

Draw <span class="math-inline">\\(\vec v\\)</span>, the vector obtained after the first reflection, and the vector obtained after the second reflection. Label the relevant angles.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(ii)</div>
<div class="assignment-enumeration-content" markdown="1">

Use your picture to show that the composition is a rotation and find its angle.

</div></li>
<li markdown="1">
<div class="assignment-enumeration-label">(iii)</div>
<div class="assignment-enumeration-content" markdown="1">

Express your answer as <span class="math-inline">\\(H&#95;\beta H&#95;\alpha=R&#95;{?}\\)</span>.

</div></li>
</ol>

<img src="imgs/hw09-plot-02.png" alt="Coordinate diagram" class="assignment-vector-plot">

<details markdown="1"><summary>Solution</summary>

Track a vector at angle <span class="math-inline">\\(\theta\\)</span>:

<div class="math-display">
$$
\theta\ \xrightarrow{\ H_\alpha\ }\ 2\alpha-\theta\
\xrightarrow{\ H_\beta\ }\ 2\beta-(2\alpha-\theta)
=\theta+2(\beta-\alpha).
$$
</div>

 Every vector turns through the same angle and keeps its length. Thus

<div class="math-display">
$$
\boxed{H_\beta H_\alpha=R_{2(\beta-\alpha)}.}
$$
</div>

 In particular, reflecting twice across the same line gives the identity. The angle descriptions refer to directions, so full turns do not change the transformation.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(6 pts) Now recover your answer to part (c) algebraically. Multiply the matrices in <span class="math-inline">\\(H&#95;\beta H&#95;\alpha\\)</span>, simplify the entries using trigonometric identities, and identify the resulting rotation and its angle.

<details markdown="1"><summary>Solution</summary>

Put <span class="math-inline">\\(C=\cos(2\alpha)\\)</span>, <span class="math-inline">\\(S=\sin(2\alpha)\\)</span>, <span class="math-inline">\\(D=\cos(2\beta)\\)</span>, and <span class="math-inline">\\(E=\sin(2\beta)\\)</span>. Then

<div class="math-display">
$$
H_\beta H_\alpha
=\begin{bmatrix}DC+ES&DS-EC\\EC-DS&ES+DC\end{bmatrix}
=\begin{bmatrix}
\cos(2\beta-2\alpha)&-\sin(2\beta-2\alpha)\\
\sin(2\beta-2\alpha)&\cos(2\beta-2\alpha)
\end{bmatrix}
=R_{2(\beta-\alpha)}.
$$
</div>

 This agrees with the geometric answer in part (c).
</details>

</div>
</div>

</div>

---

## Problem 6: Orthonormal columns and least squares (16 pts)

Consider the matrix <span class="math-inline">\\(A\\)</span> and vector <span class="math-inline">\\(\vec b\\)</span> below:

<div class="math-display">
$$
A=\begin{bmatrix}1&3\\2&1\\2&6\\4&2\end{bmatrix},\qquad
\vec b=\begin{bmatrix}7\\6\\4\\7\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Find the least-squares solution <span class="math-inline">\\(\vec x^{\ast}\\)</span> to <span class="math-inline">\\(A\vec x=\vec b\\)</span>.

<details markdown="1"><summary>Solution</summary>

The normal equations are

<div class="math-display">
$$
A^TA\vec x^*=A^T\vec b,\qquad
\begin{bmatrix}25&25\\25&50\end{bmatrix}\vec x^*
=\begin{bmatrix}55\\65\end{bmatrix}.
$$
</div>

 Subtracting the first equation from the second gives <span class="math-inline">\\(25x&#95;2^{\ast}=10\\)</span>, so <span class="math-inline">\\(x&#95;2^{\ast}=2/5\\)</span> and <span class="math-inline">\\(x&#95;1^{\ast}=9/5\\)</span>. Therefore,

<div class="math-display">
$$
\boxed{\vec x^*=\begin{bmatrix}9/5\\2/5\end{bmatrix}.}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Find the projection <span class="math-inline">\\(\vec p\\)</span> of <span class="math-inline">\\(\vec b\\)</span> onto the column space of <span class="math-inline">\\(A\\)</span>.

<details markdown="1"><summary>Solution</summary>

<div class="math-display">
$$
\boxed{\vec p=A\vec x^*=
\begin{bmatrix}1&3\\2&1\\2&6\\4&2\end{bmatrix}
\begin{bmatrix}9/5\\2/5\end{bmatrix}
=\begin{bmatrix}3\\4\\6\\8\end{bmatrix}.}
$$
</div>

 For a check, the error vector is <span class="math-inline">\\(\vec b-\vec p=\begin{bmatrix}4\\\\2\\\\-2\\\\-1\end{bmatrix}\\)</span>, whose dot product with either column of <span class="math-inline">\\(A\\)</span> is zero.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) Applying Gram--Schmidt to the columns of <span class="math-inline">\\(A\\)</span> gives the following matrix with orthonormal columns:

<div class="math-display">
$$
G=\frac15\begin{bmatrix}1&2\\2&-1\\2&4\\4&-2\end{bmatrix}.
$$
</div>

 Find the least-squares solution <span class="math-inline">\\(\vec x&#95;G^{\ast}\\)</span> to <span class="math-inline">\\(G\vec x=\vec b\\)</span>, and compute <span class="math-inline">\\(\vec p&#95;G=G\vec x&#95;G^{\ast}\\)</span>.

<details markdown="1"><summary>Solution</summary>

Because <span class="math-inline">\\(G^TG=I\\)</span>, the normal equations become <span class="math-inline">\\(\vec x&#95;G^{\ast}=G^T\vec b\\)</span>. Thus

<div class="math-display">
$$
\boxed{\vec x_G^*=\frac15\begin{bmatrix}1&2&2&4\\2&-1&4&-2\end{bmatrix}
\begin{bmatrix}7\\6\\4\\7\end{bmatrix}
=\begin{bmatrix}11\\2\end{bmatrix}.}
$$
</div>

 The projection is

<div class="math-display">
$$
\boxed{\vec p_G=\frac15\begin{bmatrix}1&2\\2&-1\\2&4\\4&-2\end{bmatrix}
\begin{bmatrix}11\\2\end{bmatrix}
=\begin{bmatrix}3\\4\\6\\8\end{bmatrix}=\vec p.}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Why was it easier to find the least-squares solution in part (c) than in part (a)? Explain why the projection vectors are the same even though <span class="math-inline">\\(\vec x^{\ast}\\)</span> and <span class="math-inline">\\(\vec x&#95;G^{\ast}\\)</span> are different.

<details markdown="1"><summary>Solution</summary>

Orthonormal columns give <span class="math-inline">\\(G^TG=I\\)</span>, so we only need to compute <span class="math-inline">\\(G^T\vec b\\)</span>, rather than solve a system with a nonidentity coefficient matrix.

Gram--Schmidt preserves the column space. Both least-squares problems therefore find the same closest vector to <span class="math-inline">\\(\vec b\\)</span> in that space. The coefficients differ because they describe that vector using different bases: the columns of <span class="math-inline">\\(A\\)</span> and the columns of <span class="math-inline">\\(G\\)</span>.
</details>

</div>
</div>

</div>

---

## Problem 7: Predicting Billy's tips: use a computer (12 pts)

Before proceeding, open the supplemental Jupyter Notebook. To open the notebook for Homework 9, click [**this link**](https://colab.research.google.com/github/math-124/fa26-code/blob/main/homeworks/hw09/hw09.ipynb). Instructions on how to use Google Colab are at [math124.org/running-code](https://math124.org/running-code).

You will fit a line <span class="math-inline">\\(y=c+mt\\)</span>, where <span class="math-inline">\\(t\\)</span> is the total bill and <span class="math-inline">\\(y\\)</span> is the predicted tip. The notebook provides the data, setup, and most of the code.

Complete Tasks 1-6 in the notebook. Include the requested code, output, and written responses in your homework PDF.

<ol class="assignment-enumeration" markdown="1">
<li class="assignment-task" markdown="1">
<div class="assignment-enumeration-label"><strong>Task 1.</strong></div>
<div class="assignment-enumeration-content" markdown="1">

(3 points) Fit the line by solving the normal equations with `np.linalg.solve`.

<details markdown="1"><summary>Solution</summary>

The missing line is

```python
x_star = np.linalg.solve(A.T @ A, A.T @ b)
```
It gives <span class="math-inline">\\(c\approx0.9202696136\\)</span> and <span class="math-inline">\\(m\approx0.1050245174\\)</span>, so the fitted line is

<div class="math-display">
$$
y=0.9203+0.1050t.
$$
</div>

</details>

</div></li>
<li class="assignment-task" markdown="1">
<div class="assignment-enumeration-label"><strong>Task 2.</strong></div>
<div class="assignment-enumeration-content" markdown="1">

(1 point) Interpret the slope <span class="math-inline">\\(m\\)</span>.

<details markdown="1"><summary>Solution</summary>

For a <span class="math-inline">\\(10\\)</span>-dollar increase in <span class="math-inline">\\(t\\)</span>, the predicted tip increases by <span class="math-inline">\\(10m=10(0.1050245174)\approx1.05\\)</span> dollars. The slope is the increase in the predicted tip for each additional dollar on the bill.
</details>

</div></li>
<li class="assignment-task" markdown="1">
<div class="assignment-enumeration-label"><strong>Task 3.</strong></div>
<div class="assignment-enumeration-content" markdown="1">

(2 points) Complete `predict_tip` and predict the tip for a <span class="currency tex2jax_ignore">$38.50</span> bill.

<details markdown="1"><summary>Solution</summary>

The missing line in the supplied function is

```python
prediction = np.dot(a_new, x_star)
```
For <span class="math-inline">\\(t=38.50\\)</span>, the predicted tip is <span class="math-inline">\\(y=0.9202696136+0.1050245174(38.50)\approx4.9637135329\\)</span>, or <span class="currency tex2jax_ignore">$4.96</span> to the nearest cent.
</details>

</div></li>
<li class="assignment-task" markdown="1">
<div class="assignment-enumeration-label"><strong>Task 4.</strong></div>
<div class="assignment-enumeration-content" markdown="1">

(2 points) Assess whether the prediction for a <span class="currency tex2jax_ignore">$3,000</span> bill is accurate.

<details markdown="1"><summary>Solution</summary>

For a <span class="currency tex2jax_ignore">$3,000</span> bill, the function predicts a tip of approximately <span class="currency tex2jax_ignore">$315.99</span>. The recorded bills range from <span class="currency tex2jax_ignore">$3.07</span> to <span class="currency tex2jax_ignore">$50.81</span>. A <span class="currency tex2jax_ignore">$3,000</span> bill is far outside this range, so these data give us little reason to trust that the same line will make accurate predictions there.
</details>

</div></li>
<li class="assignment-task" markdown="1">
<div class="assignment-enumeration-label"><strong>Task 5.</strong></div>
<div class="assignment-enumeration-content" markdown="1">

(2 points) Complete `compute_mse` and find the fitted line's mean squared error.

<details markdown="1"><summary>Solution</summary>

The missing line in the supplied function is

```python
mse = np.mean((b - A @ x) ** 2)
```
The least-squares MSE is approximately <span class="math-inline">\\(1.0360194420\\)</span>, or <span class="math-inline">\\(1.0360\\)</span> dollars squared.
</details>

</div></li>
<li class="assignment-task" markdown="1">
<div class="assignment-enumeration-label"><strong>Task 6.</strong></div>
<div class="assignment-enumeration-content" markdown="1">

(2 points) Use the sliders to compare another line with the least-squares line.

<details markdown="1"><summary>Solution</summary>

For example, <span class="math-inline">\\(c=1\\)</span> and <span class="math-inline">\\(m=0.15\\)</span> give MSE <span class="math-inline">\\(2.1358\\)</span> dollars squared, larger than the least-squares MSE of <span class="math-inline">\\(1.0360\\)</span>. Other trial lines are acceptable.
</details>

</div></li>
</ol>

{% endraw %}
