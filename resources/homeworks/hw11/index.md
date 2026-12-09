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

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(15 pts) Find all eigenvalues of <span class="math-inline">\\(B=\begin{bmatrix}1&amp;3&amp;0\\\\3&amp;1&amp;4\\\\0&amp;4&amp;1\end{bmatrix}\\)</span>. **For the largest eigenvalue only**, find one eigenvector.

<em>Hint: One of <span class="math-inline">\\(B\\)</span>'s eigenvalues is <span class="math-inline">\\(1\\)</span>.</em>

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

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(3 pts)
<span class="math-inline">\\(\displaystyle A=\begin{bmatrix}3&amp;1\\\\0&amp;3\end{bmatrix}\\)</span>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(3 pts)
<span class="math-inline">\\(\displaystyle A=\begin{bmatrix}2&amp;0&amp;0\\\\-1&amp;2&amp;0\\\\4&amp;1&amp;3\end{bmatrix}\\)</span>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(6 pts)
<span class="math-inline">\\(\displaystyle A=\begin{bmatrix}2&amp;1&amp;0&amp;0\\\\1&amp;2&amp;0&amp;0\\\\0&amp;0&amp;3&amp;0\\\\0&amp;0&amp;0&amp;5\end{bmatrix}\\)</span>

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

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) We say the **complex conjugate** of <span class="math-inline">\\(z=a+bi\\)</span> is <span class="math-inline">\\(\overline z=a-bi\\)</span>. The **magnitude** of <span class="math-inline">\\(z\\)</span> is <span class="math-inline">\\(|z|=\sqrt{a^2+b^2}\\)</span>. Let <span class="math-inline">\\(\lambda&#95;1\\)</span> be the eigenvalue with positive imaginary part and <span class="math-inline">\\(\lambda&#95;2\\)</span> the other eigenvalue. Find <span class="math-inline">\\(\overline{\lambda&#95;1}\\)</span>, <span class="math-inline">\\(\overline{\lambda&#95;2}\\)</span>, <span class="math-inline">\\(|\lambda&#95;1|\\)</span>, and <span class="math-inline">\\(|\lambda&#95;2|\\)</span>.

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

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(10 pts) Find a probability vector <span class="math-inline">\\(\vec s\\)</span> that stays the same after one step. Use <span class="math-inline">\\(T\vec s=\vec s\\)</span> and the fact that its entries sum to one. Where does the Wolverine spend most of its time in the long run?

</div>
</div>

</div>

---

## Problem 6: Symmetric matrices (24 pts)

<em>Read: <a href="https://notes.math124.org/ch09/09-04/">Chapter 9.4</a></em>

Consider the symmetric matrix <span class="math-inline">\\(S=\begin{bmatrix}1&amp;3\\\\3&amp;1\end{bmatrix}\\)</span>. Below, we see what happens to the unit square when we multiply each of its corners by <span class="math-inline">\\(S\\)</span>. The arrows on the left are <span class="math-inline">\\(\vec e&#95;1=\begin{bmatrix}1\\\\0\end{bmatrix}\\)</span> and <span class="math-inline">\\(\vec e&#95;2=\begin{bmatrix}0\\\\1\end{bmatrix}\\)</span>.

<div style="text-align: center;">
<img src="imgs/hw11-plot-01.png" alt="Coordinate diagram" class="assignment-vector-plot">
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(8 pts) Find both eigenvalues of <span class="math-inline">\\(S\\)</span>. For each eigenvalue, find a **unit eigenvector** (i.e., an eigenvector with length 1).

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

The **spectral theorem** tells us that every real symmetric matrix has an orthonormal basis of eigenvectors. This lets us write any <span class="math-inline">\\(\vec x\\)</span> as a linear combination of those eigenvectors. To find <span class="math-inline">\\(S\vec x\\)</span>, multiply the amount of each eigenvector by its eigenvalue and put the pieces back together.
</div>
</div>

</div>

{% endraw %}
