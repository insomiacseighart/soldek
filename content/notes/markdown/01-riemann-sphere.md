---
date: December 2026
title: The Riemann Sphere
---

# Why compactify?

The complex plane $\mathbb{C}$ is not compact, and many statements about holomorphic functions become cleaner once we add a single point at infinity. The resulting space, the *Riemann sphere*, is the simplest compact Riemann surface and the first example of a complex projective variety.

# Two charts

::: definition
**Definition 1**. The Riemann sphere is the set $\widehat{\mathbb{C}} = \mathbb{C}\cup \{\infty\}$ covered by the two open sets $U_0 = \mathbb{C}$ and $U_1 = \widehat{\mathbb{C}} \setminus \{0\}$, with charts $$\varphi_0(z) = z, \qquad \varphi_1(z) = \frac{1}{z}, \quad \varphi_1(\infty) = 0.$$
:::

On the overlap $U_0 \cap U_1 = \mathbb{C}^\times$ the transition map is $\varphi_1 \circ \varphi_0^{-1}(z) = 1/z$, which is holomorphic and has a holomorphic inverse. So $\widehat{\mathbb{C}}$ is a one-dimensional complex manifold.

::: remark
*Remark 2*. Equivalently, $\widehat{\mathbb{C}} \cong \mathbb{P}^1 = (\mathbb{C}^2 \setminus \{0\})/\mathbb{C}^\times$ via $z \mapsto [z : 1]$ and $\infty \mapsto [1 : 0]$.
:::

# Meromorphic functions are rational

A meromorphic function on $\widehat{\mathbb{C}}$ is the same thing as a holomorphic map $f \colon \widehat{\mathbb{C}} \to \widehat{\mathbb{C}}$ that is not identically $\infty$.

::: theorem
**Theorem 3**. *Every meromorphic function on $\widehat{\mathbb{C}}$ is a rational function $f(z) = p(z)/q(z)$ with $p, q \in \mathbb{C}[z]$.*
:::

::: proof
*Proof.* Since $\widehat{\mathbb{C}}$ is compact, $f$ has finitely many poles $a_1, \dots, a_k$ in $\mathbb{C}$. Let $P_j$ be the principal part of $f$ at $a_j$, a polynomial in $(z - a_j)^{-1}$. Then $$g = f - \sum_{j=1}^{k} P_j$$ is holomorphic on all of $\mathbb{C}$ and has at worst a pole at $\infty$, so $g$ is a polynomial by Liouville's theorem applied to $g(z)/z^{n}$ for large $n$. Hence $f = g + \sum_j P_j$ is rational. ◻
:::

# Degree

::: proposition
**Proposition 4**. *If $f = p/q$ is in lowest terms, every point of $\widehat{\mathbb{C}}$ has exactly $\deg f = \max(\deg p, \deg q)$ preimages, counted with multiplicity.*
:::

This is the simplest instance of a general fact: a non-constant holomorphic map between compact Riemann surfaces has a well-defined degree.
