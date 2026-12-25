---
title: Homological Algebra
---

Note that we study homological algebra to study how far things are from being "perfect".

For example, assume that we have vector spaces and maps $V \xrightarrow{T} W \xrightarrow{U} Z$. Then if $Uv = 0$, does there exist $w \in V \mid Tw = v$?

This is a basic question, but Hom algebra gives us the right framework to talk about them.

::: definition
**Definition.** A chain complex $(C)$ of ($R$-modules) is a family of $R$-modules $\{C_n\}_{n \in \mathbb{Z}}$, along with $\{d_n : C_n \to C_{n-1}\}_{n \in \mathbb{Z}}$, such that $d_n^2 = 0, \ \forall n$.
:::

We define $$\begin{aligned} Z_n(C) &= \ker d_n \\ B_n(C) &= \operatorname{im} d_{n+1} \end{aligned}$$

Since $d_n^2 = 0$, we have that $0 \subseteq B_n(C) \subseteq Z_n(C) \subseteq C_n$.

But is $Z_n(C) \overset{?}{\subseteq} B_n(C)$? This is what Hom algebra concerns.

$$H_n(C) = \frac{Z_n(C)}{B_n(C)}$$ is called the $n$-homology group.

Now note that this category of chain complexes is indeed a category!

The objects are of course the chain complexes, and the morphism is $u : C \to D$ such that we have $\{u_n : C_n \to D_n\}$ ($R$-mod Hom) such that the below diagram commutes

$$\begin{array}{ccccccccc}
\rightarrow & C_{n-1} & \xleftarrow{\ d_n\ } & C_n & \xleftarrow{\ d_{n+1}\ } & C_{n+1} & \xleftarrow{\ d_{n+1}\ } & C_{n+2} & \cdots \\
 & \big\downarrow {\scriptstyle u_{n-1}} & & \big\downarrow {\scriptstyle u_n} & & \big\downarrow {\scriptstyle u_{n+1}} & & \big\downarrow {\scriptstyle u_{n+2}} & \\
\leftarrow & D_{n-1} & \xleftarrow[\ \tilde d_n\ ]{} & D_n & \xleftarrow[\ \tilde d_{n+1}\ ]{} & D_{n+1} & \xleftarrow[\ \tilde d_{n+1}\ ]{} & D_{n+2} & \rightarrow
\end{array}$$

Now WTS that $u_n(Z_n(C)) = Z_n(D)$. Indeed, let $\alpha \in Z_n(C)$, then $$\begin{aligned} d_n(\alpha) = 0 &\Rightarrow u_n(d_n \alpha) = 0 \\ &\Rightarrow \tilde d_n(u_n \alpha) = 0 \\ &\Rightarrow u_n \alpha \in Z_n(D) \end{aligned}$$

Hence $\operatorname{im}_{u_n}(Z_n(C)) \subseteq Z_n(D)$. But similarly $Z_n(D) \subseteq \operatorname{im}(Z_n(D))$, similarly for the boundaries.

Not quite: only the first inclusion holds in general. It does work the same way for the boundaries: if $\beta = d_{n+1}(\gamma) \in B_n(C)$, then $$u_n(\beta) = u_n(d_{n+1}\gamma) = \tilde d_{n+1}(u_{n+1}\gamma) \in B_n(D),$$ so $u_n(B_n(C)) \subseteq B_n(D)$. The reverse inclusions can fail for both. Take $C = 0$, and let $D$ have $D_{n+1} = D_n = R \neq 0$ with $\tilde d_{n+1} = \mathrm{id}$ and all other modules $0$. Then $Z_n(D) = B_n(D) = R$, but the image of $u_n$ is $0$. So what we have is $$u_n(Z_n(C)) \subseteq Z_n(D), \qquad u_n(B_n(C)) \subseteq B_n(D),$$ and not equality.

Now note that we define $H_n(C) \to H_n(D)$ such that $[\alpha] \mapsto [u_n \alpha]$. This is well defined because if $\alpha' - \alpha \in Z_n(C)$, then $$u_n(\alpha' - \alpha) \in Z_n(D) \Rightarrow [u_n \alpha'] = [u_n \alpha].$$

We can also check it's an $R$-mod Hom!

Now we look at an example. Assume that $C$ is a chain complex $\{C_n\}_{n \in \mathbb{Z}}$, then consider another chain complex with modules as $\{\operatorname{Hom}_R(A, C_n)\}_{n \in \mathbb{Z}}$. Then note that if $A = Z_n(C)$ and $H_n(\operatorname{Hom}_R(A, C)) = 0, \ \forall n \in \mathbb{Z}$, then $Z_n(\tilde C) \subseteq B_n(\tilde C), \ \forall n \in \mathbb{Z}$.

Hence WTS that $Z_n(C) \subseteq B_n(C)$. Now if $\alpha \in Z_n(C)$, then $\exists\, \varphi \in \operatorname{Hom}_R(Z_n(C), C_n) \mid \varphi(\alpha) = \alpha$.

Then $\varphi \in Z_n(\operatorname{Hom}_R(A, C))$, hence $\varphi = \tilde d_{n+1}(\psi)$.

Hence we are done.

In detail: write $\tilde C = \operatorname{Hom}_R(A, C)$, whose differential is composition with that of $C$, $$\tilde d_n : \operatorname{Hom}_R(A, C_n) \to \operatorname{Hom}_R(A, C_{n-1}), \qquad \tilde d_n(f) = d_n \circ f.$$ This is a chain complex, since $\tilde d_n \tilde d_{n+1}(f) = d_n \circ d_{n+1} \circ f = 0$. Fix $n$, let $A = Z_n(C)$, and take $\varphi : Z_n(C) \to C_n$ to be the inclusion, so $\varphi(\alpha) = \alpha$ for every $\alpha \in Z_n(C)$. Then $$\tilde d_n(\varphi)(\alpha) = d_n(\varphi(\alpha)) = d_n(\alpha) = 0 \quad \text{for all } \alpha \in Z_n(C),$$ so $\varphi \in Z_n(\tilde C)$. Since $H_n(\tilde C) = 0$, we have $Z_n(\tilde C) = B_n(\tilde C)$, so there is some $\psi \in \operatorname{Hom}_R(Z_n(C), C_{n+1})$ with $\varphi = \tilde d_{n+1}(\psi) = d_{n+1} \circ \psi$. Now for any $\alpha \in Z_n(C)$, $$\alpha = \varphi(\alpha) = d_{n+1}(\psi(\alpha)) \in \operatorname{im} d_{n+1} = B_n(C).$$ Hence $Z_n(C) \subseteq B_n(C)$, that is, $H_n(C) = 0$. If the hypothesis holds with $A = Z_n(C)$ for every $n$, then $H_n(C) = 0$ for every $n$.

Now note that a category is said to be an Ab-category if every Hom set $\operatorname{Hom}(A, B)$ has a structure of abelian group which is compatible with composition in a bilinear way.

A category is said to be an additive category if it's an Ab-category, and if it contains a zero object and co/products always exist.

It's obvious to see why the chain complex category is additive.

Now note that $$\bigoplus_{\alpha \in \mathcal{A}} H_n(A_\alpha) = H_n\Big(\bigoplus_{\alpha \in \mathcal{A}} A_\alpha\Big)$$

Note that in an additive category, we define the kernel of a map $f : A \to B$ as follows:

It's any map $i : T \to A$ such that $f \circ i = 0$, and for any $\alpha : K \to A \mid f \circ \alpha = 0$, we have a unique $g : K \to T \mid i \circ g = \alpha$.

In diagram

$$\begin{array}{ccccc}
T & \xrightarrow{\ i\ } & A & \xrightarrow{\ f\ } & B \\
 & {\scriptstyle \exists!\, g} \nwarrow & \big\uparrow {\scriptstyle \alpha} & & \\
 & & K & &
\end{array}$$

And for the cokernel, the arrows are reversed.

For any additive category, $i : A \to B$ is called monic if $ig = 0 \Rightarrow g = 0$, for all $g$ (left cancellation). And $f$ is called epi if $he = 0 \Rightarrow h = 0$ (right cancellation).

::: definition
**Definition.** An additive category is called abelian if

(i) Every morphism has a kernel and cokernel
(ii) Every monic in $\mathcal{A}$ is the kernel of its cokernel
(iii) Every epi is the cokernel of its kernel
:::
