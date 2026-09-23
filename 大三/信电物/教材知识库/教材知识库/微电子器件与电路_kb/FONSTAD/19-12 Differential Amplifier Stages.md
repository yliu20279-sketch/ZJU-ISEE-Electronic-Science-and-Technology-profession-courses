---
book: "Microelectronic Devices and Circuits"
code: "FONSTAD"
chapter: "12 Differential Amplifier Stages"
sid: "19"
start_page: 385
---

## 12 Differential Amplifier Stages

> 页码 385–407

迄今为止，我们研究的放大器电路都有一个输入和一个输出。现在转向一种根本不同的放大器拓扑结构，它具有两个输入和两个输出。输出主要与两个输入之间的差值有关，因此我们将这类放大器称为差值放大器或差分放大器。由于其拓扑结构，当使用双极晶体管作为有源器件时，它也被称为发射极耦合对，当使用 FET 时则称为源极耦合对。我们将首先考察基本的差分放大器级。接下来考虑该电路的大信号行为，然后讨论其小信号线性分析。最后，在 12.4 节中，我们将讨论用于偏置这些放大器的电流源电路的设计。12.1 基本拓扑 基本差分放大器拓扑如图 12.1 所示；图 12.1a 中的电路由双极晶体管构成，而图 12.1b 中的电路使用

MOSFET。这两种电路的定性行为相同。差分放大器电路是完全对称的拓扑结构；两个晶体管完全相同，每一对电阻也完全相同。偏置通过电流源实现，并且由于对称性，一半的偏置电流流过每个晶体管。图12.1中电路的工作可以通过首先考虑当两个输入电压vll和v12相同时会发生什么来理解。由于电路的对称性，流过两个晶体管Q或流过输出电阻Ro的电流显然不会有变化，因为373$$
2^{+V_{C\dot{C}}}
$$2 +V C C$$
0+v_{0}-\phi_{0}}\\ {+\quad+
$$0+v 0 - 0 + +

VI- I P + vcc + Y o -

Y

r$$
\frac{p+V_{D D}}{\cdots}
$$p+V D D

P +vDD$$
\frac{p+V_{D D}}{\cdots}
$$p+V D D

Ro？

(b)图12.1 基本差分放大器拓扑：(a) 使用双极晶体管作为有源元件的电路，也称为发射极耦合对；(b) 同一电路的MOSFET版本，也称为源极耦合对。

$$
2^{+V_{C\dot{C}}}
$$

> 原图：![公式](assets/formula/p0385_f1.png)

$$
0+v_{0}-\phi_{0}}\\ {+\quad+
$$

> 原图：![公式](assets/formula/p0385_f2.png)

$$
\frac{p+V_{D D}}{\cdots}
$$

> 原图：![公式](assets/formula/p0385_f3.png)

v11 和 v12 会变化，只要 v11 = v12 即可。因此，两个输出电压也都不会发生变化。在双极电路中，它们将固定在 VCC - R o l ~ 1, 4 ~ / 2，在 MOSFET 电路中则固定在 VDD - R o I B ~ s / ~。如果两个输入不同，则电路的对称性被破坏，电流 I B I A ~不再在两半电路之间均匀分配。其中一个输出电压将增大，另一个将减小。

差分放大器级 375

图 12.2 基本差分放大器的两种变型：(a) 带发射极负反馈的差分级；(b) 差分源极跟随器。

我们通常会将两个输出电压 vo1 与 v02 之差作为输出 v g。显然，如果 vrl = v T 2，该差值为零；只有当 v ~ 1# v T 2 时才非零。基本差分放大器有许多变型。然而，所有变型都是对称的，并且都使用电流源偏置；大多数对应于第 11 章中讨论的各种单晶体管级配置之一。例如，图 12.la 和 b 的电路分别对应于共发射极级和共源极级。与带发射极负反馈的单晶体管级和源极跟随器级类似的差分放大器级分别如图 1 2. 2 ~和 b 所示。我们将把分析重点放在图 12.1 的电路上，但在我们进行过程中，你们应当会清楚，这些分析可以很容易地扩展到其他配置，例如图 12.2 中的那些配置。12.2 大信号分析 为了量化我们对差分放大器 s 的理解

![插图](assets/figure/p0386_g1.png)

tages 我们将首先使用 Ebers-Moll 模型考虑图 1 2. 1 中双极级的较大信号分析，然后对图 12.1b 中的 MOSFET 差分放大器进行同样的练习。在两种情况下，我们都将从考虑一对 general 输入开始，这些输入可以具有任何值，只要晶体管 Q 1 和 Q 2 保持在其正向有源区。在为 general 输入集计算传输特性（即输出电压作为输入电压的函数）之后，我们将研究一种定义具有重要对称性质的新输入集的方法，这将简化差分放大器级的分析。我们将称这些为差模和共模输入。$$
2^{9+V_{C C}}
$$2 9+V C C$$
b-\gamma_{E E}
$$b- E E

12.2.1 双极差分放大器传输特性 在图 12.3 中，图 12.1 放大器中晶体管 Q l 和 Q 2 已被图 8.18 中的 Ebers-Moll 模型等效电路替换。我们现在的目标是计算 v01 和 v 0 2，以及稍后的 V O，即 vu1 - v 0 2，各自作为 v11 和 v 1 2 的函数。电路中的 vo 与 V I 之间的关系称为其传输特性。首先将输出电压用 i 和 i F 2 表示：~1~= Vcc - R c ~ F ~ F ~(12.la)0 1 v0.2 VCC - R C a F i F 2(12. lb)V O = - R c a ~ ( i ~ l - i F 2 )(12. IC)现在可以将电流 i F 1 和 i 用 V B E ~ 和 v g g 2 表示：~2( 12.' 2a)( 12.2b)其中我们假设 VBE >> k T / q，因此因子 1 可以忽略。将这些表达式用于 Eq. (1 2.1 a) 和 (1 2.1 b) 中得到 P +vcc fh - E2 - VEE 图 12.3 图 12. la 的差分放大器，其中 npn 双极晶体管采用 Ebers-Moll 模型。

![插图](assets/figure/p0387_g1.png)

$$
2^{9+V_{C C}}
$$

> 原图：![公式](assets/formula/p0387_f1.png)

$$
b-\gamma_{E E}
$$

> 原图：![公式](assets/formula/p0387_f3.png)

$$
\vdash\nu_{B E2}-\nu_{I2}=0
$$B E2 - I2 =0

i F 1 f i F 2 = ZBIAS(12.4)在此式中使用式(12.2)可得 lBMs= IES ( e q V B € l l k T + eqvBE2/kT)(12.5)该方程可用于获得以 V B E ~ - v B E 2 表示的 vg1 和 voz 的表达式，这很重要，因为通过对经过两个发射极和地的回路电压求和，我们也可以写出 V I 1 - V B E l f v B E 2 - V I 2 = 0 或 V B E ~ - V B E Z = V I I - v12(12.6)这反过来让我们将 v 0 1 和 vg2 与 V I 1 和 v 1 2 联系起来，这正是我们的目标。继续进行，我们首先关注 V B E l 和 v g 1。对式(12.5)稍作代数运算可得 e 4 v ~ ~ i / k T=IBIAS IEs [I + e - ( I ( V E E I - V B E Z ) / k T 1 将其代入式(12.3a)并使用式(12.6)，我们得到( 12.7a)对式(12.3b)的类似考察可得(12.7b)最后，从式(12.7b)中减去式(12.7a)，经过更多代数运算后，我们发现 v g 可以写成(12.7~)关于式(12.7)中各个输出电压需要注意的重要一点是

$$
\vdash\nu_{B E2}-\nu_{I2}=0
$$

> 原图：![公式](assets/formula/p0388_f1.png)

所有这些输出电压仅取决于输入电压之间的差。如果 V I 1 等于 v 1 2，则 vgl 和 v o 2 等于它们的静态值，VCC - RCIBIAS/~，且 vg 为零。只有当 v11 不等于 V I Z 时，输出才会发生变化，正如我们在第 12.1 节中定性论证的那样。将式 (12.7c)——vg 的表达式——绘制为 ( V I 1 - V I Z ) 的函数是有启发性的，如图 12.4 所示。首先要注意的是，对于 I(vI1 - ~ 1 2 ) ) >> kT/q，输出电压饱和于 ~ ~ F R C I B I A S，这表明

378 微电子器件与电路

VO c

2kT q 银银 4kT q

- - 4kT 2kT

2kT q 银银 4kT q

4 4

array r l f o r | I1 - I2 | k T/q。注意 a F I D L A S array

![公式 - -](assets/formula/p0389_f1.png)

$$
\begin{array}{r l}&{\mathrm{f o r}\left|(\nu_{I1}-\nu_{I2})\right|\lesssim k T/q.}\\ &{\quad\mathrm{N o t i c e\_t h a t}\quad a\alpha_{F}I_{\mathrm{D L A S}}}\end{array}
$$

> 原图：![公式](assets/formula/p0389_f2.png)

$$
\dot{\nu}_{O}}&{{}\approx-g_{m}R_{C}\left(\nu_{I1}-\nu_{I2}\right)}\\ {\nu_{I1}}&{{}\approx-g_{m}R_{C}\left(\nu_{I1}-\nu_{I2}\right)

\left\{\begin{array}{l}{\nu_{O}=-R_{D}(i_{D1}-i_{D2})}\\ {\quad\ldots\quad\ldots\quad}\end{array}\right.
$$图12.4 图12.la中电路的大信号转移特性，使用图12.3的模型计算。当(vf1 - v 1 2) >> 0时，所有电流源电流已完全切换为流过Ql，或者当(v11 - v 1 2) << 0时流过Q 2。另一方面，对于/(VI1 - v12)1较小的情况，vo随( V I 1 - v ~ z )线性变化，即，( 1 2.8a)对于/( V I 1 - v12)I 5 kT/q。注意q a ~ l ~ ~ s l 2 k T是晶体管Q l和Q 2在静态偏置点IC =(YFIBI,4S/2附近工作的小信号跨导g,n。因此式(12.8a)也可写为vo = -grnRc ( V I 1 - v z 2 )(1 2.8b)对于I(vI1- v12)1 5 kT/ q。我们将在研究差分放大器的小信号分析时回到这一点。12.2.2 MOSFET差分放大器转移特性为了计算图12. lb中共源MOSFET差分放大器级的转移特性，我们使用第10.1.1节的大信号模型来

$$
\dot{\nu}_{O}}&{{}\approx-g_{m}R_{C}\left(\nu_{I1}-\nu_{I2}\right)}\\ {\nu_{I1}}&{{}\approx-g_{m}R_{C}\left(\nu_{I1}-\nu_{I2}\right)
$$

> 原图：![公式](assets/formula/p0389_f3.png)

$$
\left\{\begin{array}{l}{\nu_{O}=-R_{D}(i_{D1}-i_{D2})}\\ {\quad\ldots\quad\ldots\quad}\end{array}\right.
$$

> 原图：![公式](assets/formula/p0389_f4.png)

得到图 12.5 的电路。观察该电路，我们首先看到，输出电压 vo 由下式给出：vo = -RD (iD1 - iD2)。假设 Q1 和 Q2 均工作在饱和区，则有 K iD1 =(VGSI - V T I 2(12.9a)K 2 i D 2 =( v G S 2 - 6)( 12.9b)

差动放大器级 379$$
\begin{array}{cccc}\bar{V}_{\mathrm{DR1}}&&\bar{V}_{\mathrm{DR1}}&\quad\bar{V}_{\mathrm{DR2}}\\\uparrow&&\downarrow&\downarrow\\\bar{V}_{\mathrm{DR1}}&&\quad\downarrow\\\uparrow&&\downarrow\\\uparrow&&\downarrow\\\uparrow&\uparrow&\downarrow\\\uparrow&\uparrow&\downarrow\\\end{array}\rightleftharpoons\begin{array}{c}\bar{V}_{\mathrm{DR1}}\\\uparrow\\\downarrow\\\downarrow\\\downarrow\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\bar{V}_{\mathrm{C}}\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\bar{V}_{\mathrm{C}}\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\uparrow\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\uparrow\\\downarrow\\\uparrow\\\downarrow\\\uparrow\\\downarrow\\\downarrow\\\downarrow\\\downarr\cdots
$$ cccc V DR1 V DR1 V DR2 V DR1 c V DR1 c V C V C c V C V C c V C c V C

![插图](assets/figure/p0390_g1.png)

![公式 - q?; - - "ss](assets/formula/p0390_f1.png)

$$
\begin{array}{cccc}\bar{V}_{\mathrm{DR1}}&&\bar{V}_{\mathrm{DR1}}&\quad\bar{V}_{\mathrm{DR2}}\\\uparrow&&\downarrow&\downarrow\\\bar{V}_{\mathrm{DR1}}&&\quad\downarrow\\\uparrow&&\downarrow\\\uparrow&&\downarrow\\\uparrow&\uparrow&\downarrow\\\uparrow&\uparrow&\downarrow\\\end{array}\rightleftharpoons\begin{array}{c}\bar{V}_{\mathrm{DR1}}\\\uparrow\\\downarrow\\\downarrow\\\downarrow\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\bar{V}_{\mathrm{C}}\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\bar{V}_{\mathrm{C}}\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\uparrow\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\uparrow\\\downarrow\\\uparrow\\\downarrow\\\uparrow\\\downarrow\\\downarrow\\\downarrow\\\downarr\cdots
$$ cccc V DR1 V DR1 V DR2 V DR1 c V DR1 c V C V C c V C V C c V C c V C

![插图](assets/figure/p0390_g1.png)

![公式 - q?; - - "ss](assets/formula/p0390_f1.png)

$$
\begin{array}{cccc}\bar{V}_{\mathrm{DR1}}&&\bar{V}_{\mathrm{DR1}}&\quad\bar{V}_{\mathrm{DR2}}\\\uparrow&&\downarrow&\downarrow\\\bar{V}_{\mathrm{DR1}}&&\quad\downarrow\\\uparrow&&\downarrow\\\uparrow&&\downarrow\\\uparrow&\uparrow&\downarrow\\\uparrow&\uparrow&\downarrow\\\end{array}\rightleftharpoons\begin{array}{c}\bar{V}_{\mathrm{DR1}}\\\uparrow\\\downarrow\\\downarrow\\\downarrow\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\bar{V}_{\mathrm{C}}\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\bar{V}_{\mathrm{C}}\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\uparrow\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\uparrow\\\downarrow\\\uparrow\\\downarrow\\\uparrow\\\downarrow\\\downarrow\\\downarrow\\\downarr\cdots
$$ cccc V DR1 V DR1 V DR2 V DR1 c V DR1 c V C V C c V C V C c V C c V C

![插图](assets/figure/p0390_g1.png)

![公式 - q?; - - "ss](assets/formula/p0390_f1.png)

$$
\begin{array}{cccc}\bar{V}_{\mathrm{DR1}}&&\bar{V}_{\mathrm{DR1}}&\quad\bar{V}_{\mathrm{DR2}}\\\uparrow&&\downarrow&\downarrow\\\bar{V}_{\mathrm{DR1}}&&\quad\downarrow\\\uparrow&&\downarrow\\\uparrow&&\downarrow\\\uparrow&\uparrow&\downarrow\\\uparrow&\uparrow&\downarrow\\\end{array}\rightleftharpoons\begin{array}{c}\bar{V}_{\mathrm{DR1}}\\\uparrow\\\downarrow\\\downarrow\\\downarrow\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\bar{V}_{\mathrm{C}}\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\bar{V}_{\mathrm{C}}\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\uparrow\\\downarrow\\\end{array}\quad\begin{array}{c}\bar{V}_{\mathrm{C}}\\\uparrow\\\downarrow\\\uparrow\\\downarrow\\\uparrow\\\downarrow\\\downarrow\\\downarrow\\\downarr\cdots
$$ cccc V DR1 V DR1 V DR2 V DR1 c V DR1 c V C V C c V C V C c V C c V C

![插图](assets/figure/p0390_g1.png)

![公式 - q?; - - "ss](assets/formula/p0390_f1.png)

$$
\begin{aligned}&(a,b),\quad\nu_{O}=-\frac{R_{D}K}{2}\left(a^{2}-b^{2}\right)\\&\quad and b is(\nu_{GS2}-V_{T}).We can next write\\&\quad\nu_{O}=-\frac{R_{D}K}{2}\left(a-b\right)(a+b)\end{aligned}

\boxed{\begin{array}{l}{(a-b)=\nu_{G S1}-V_{T}-\nu_{G S2}+V_{T}=\nu_{G S1}-\nu_{G S2}}\end{array}}

\nu_{G S1}-\nu_{G S2}=\nu_{I1}-\nu_{I2}
$$G S1 - G S2 = I1 - I2

- "ss 图 12.5 图 12.1b 的差分放大器，其中插入了第 10.1.1 节的 n 沟道增强型 MOSFET 大信号模型。因此我们可以写出 在继续之前，重要的是要理解为什么我们可以假设 Q1 和 Q2 具有相同的阈值电压 VT，考虑到 VT 取决于 V B S 这一事实。在集成电路中，也就是该电路将被实现的语境中，两个晶体管共享一个公共衬底，并且它们的源极在电路中已经连接在一起，因此显然这两个晶体管的 VBS 相同。因此我们不需要写出 V T ~和 V T ~；只有一个 VT。回到 方程 (12.10)，我们观察到它具有如下形式 vu = --(a 2 - b 2 )RDK 2，其中 a 是 ( V G S I - V,)，b 是 ( v G S 2 - VT)。接下来我们可以将 方程 12.11a 中的 v g 写为 vo = -- RDK (a - b)(a + b)(12.1 lb)2 这是有用的，因为第一个因子 (a - b) 与输入电压 1'11 和 1112 有关。为了看清这一点，我们首先写出(a - b) = V G S l

$$
\begin{aligned}&(a,b),\quad\nu_{O}=-\frac{R_{D}K}{2}\left(a^{2}-b^{2}\right)\\&\quad and b is(\nu_{GS2}-V_{T}).We can next write\\&\quad\nu_{O}=-\frac{R_{D}K}{2}\left(a-b\right)(a+b)\end{aligned}
$$

> 原图：![公式](assets/formula/p0390_f2.png)

$$
\boxed{\begin{array}{l}{(a-b)=\nu_{G S1}-V_{T}-\nu_{G S2}+V_{T}=\nu_{G S1}-\nu_{G S2}}\end{array}}
$$

> 原图：![公式](assets/formula/p0390_f3.png)

$$
\nu_{G S1}-\nu_{G S2}=\nu_{I1}-\nu_{I2}
$$

> 原图：![公式](assets/formula/p0390_f5.png)

- VT - v G S 2 + VT = v G S 1 - v G S 2(12.12a)然后，利用基尔霍夫电压定律，并沿包含两个输入端且经过公共源极端的路径求和，我们得到 - 因此，v G S 1 - vGS2 = V I 1 - V I 2(12.12c)$$
\begin{array}{r}{\mathrm{~\boldmath~\cdot~}\mathrm{~\boldmath~\cdot~}\mathrm{~\boldmath~\cdot~}\mathrm{~\boldmath~\cdot~}\mathrm{~\boldmath~\cdot~}\mathrm{~\boldmath~\cdot~}\mathrm{~\boldmath~\cdot~}\mathrm{~\boldmath~\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath~\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot~}\mathrm{~\boldmath\cdot\cdots
$$array r ~ ~

![公式 (a - b) = ( V I 1 - V I 2 1 (a + b) = J2(a2 + b 2 ) - ( a - ](assets/formula/p0391_f1.png)

$$
\begin{aligned}&\frac{\left(a^{2}+b^{2}\right)=\frac{2I_{\mathrm{BIAS}}}{K}}{\left(a+b\right)=\sqrt{\frac{4I_{\mathrm{BIAS}}}{K}+\left(\nu_{I1}-\nu_{I2}\right)^{2}}}\\ \end{aligned}
$$对齐 a 2 +b 2 = 2I BIAS K a+b = 4I BIAS K + I1 - I2 2 对齐

于是我们有(a - b) = ( V I 1 - V I 2 1(12.12d)另一个因子，(a + b)，可以写为(a + b) = J2(a2 + b 2 ) - ( a - b ) 2(12.13a)（一个冷僻的恒等式，但成立）。我们已经知道(a -b)；关于(a2+ b2)的表达式可以通过利用 i 和 i D 2 之和必须等于 IBIAS 这一约束条件得到。也~1 就是，"[21 2]BIAS =(VGSI - vT> f ( v G S 2 - V T )(12.14a)这用我们的记号表示，具有以下形式(12.14b)所以(a' + b 2 ) = -~IBIAS(12.14~)K 从而(a + b) = Jy + ( V I 1 - v12)2(12.13b)将式(12.12d)和式(12.13b)代入式(12.11b)得到我们的最终结果：我们首先注意到 v g 同样只取决于两个输入电压之差，正如我们在第 12.1 节中所论证的必然情形。这一大信号转移特性绘制于图 12.6 中。当 vll 远大于 v 1 2 时，vg 饱和于 -RD I B I A ~，这对应于全部偏置电流都流过 Q 1'b I 图 12.6 图 12.lb 中电路按图 中所建模型的大信号转移特性

![插图](assets/figure/p0391_g1.png)

$$
\begin{aligned}&\frac{\left(a^{2}+b^{2}\right)=\frac{2I_{\mathrm{BIAS}}}{K}}{\left(a+b\right)=\sqrt{\frac{4I_{\mathrm{BIAS}}}{K}+\left(\nu_{I1}-\nu_{I2}\right)^{2}}}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0391_f3.png)

$$
where0<\nu<3\mathrm{a n d},when|(\nu_{I1}-\nu_{I2})|\ll(I_{\mathrm{B I A S}}/K)^{1/2}.Noting,when the two input voltages are equal,and

=-g_{m}R_{D}\left(\nu_{I1}-\nu_{I2}\right)

\begin{aligned}{\nu_{I D}}&{{}{~a n d~t h e~c o i n m o n~m o d}}\\ {\nu_{I1}}&{{}=\nu_{I C}+\frac{\nu_{I D}}{2}}\\ {\nu_{I2}}&{{}=\nu_{I C}-\frac{\nu_{I D}}{2}}\\ \end{aligned}
$$对齐 I D ~并且~共模 I1 = I C + I D 2 I2 = I C - I D 2 对齐

而没有电流流过 Q 2。在相反的极端情况下，当 v12 远大于 V I 1 时，vo 饱和于 RD ZBIAS，因为 Z B I A ~ 现在完全流过 Q2。对于 V I N ~ 类似于 V I N 2，使得 ](VI1 - VI^)} 很小，vo 近似线性地依赖于这个差值。即，(12.16a)当 [(VI1 - v12)I << ( I B I A s / K ) ~ / ~ 时。接下来注意，当两个输入电压相等时，漏极电流为 IBIAS/2，并回顾 方程 10.2b 将 g, 与 Z D Q 联系起来，我们看到 ( I B I A ~ K ) ' / ~ 是 Ql 和 Q 2 在该偏置点处的小信号跨导；因此我们有 VCJ - g d D (VI1 - VI21(12.16b)，这与双极型结果 方程 (12.8) 相同。如果对于 I(vI1 - v12)1 小于 (21BIAS/K)1/2 时，晶体管离开饱和区并进入其线性区，则 Fig.12.6 中的转移特性将必须修改。然而，转移特性仍然是对称的，将仅依赖于 VI^ - VI^)，并且将在原点处具有相同的斜率 a

$$
where0<\nu<3\mathrm{a n d},when|(\nu_{I1}-\nu_{I2})|\ll(I_{\mathrm{B I A S}}/K)^{1/2}.Noting,when the two input voltages are equal,and
$$

> 原图：![公式](assets/formula/p0392_f1.png)

$$
=-g_{m}R_{D}\left(\nu_{I1}-\nu_{I2}\right)
$$

> 原图：![公式](assets/formula/p0392_f2.png)

$$
\begin{aligned}{\nu_{I D}}&{{}{~a n d~t h e~c o i n m o n~m o d}}\\ {\nu_{I1}}&{{}=\nu_{I C}+\frac{\nu_{I D}}{2}}\\ {\nu_{I2}}&{{}=\nu_{I C}-\frac{\nu_{I D}}{2}}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0392_f3.png)

对于[(VI1 - v12)I 大时，具有相同的最大值。12.2.3 差模与共模输入我们刚刚看到，首先定性然后定量地，差分放大器的输出电压仅取决于两个输入之间的差。这一观察结果引导我们定义差模输入电压和共模输入电压，分别为 V I D 和 V I C，即 V I D E v11 - v12(12.17a)(12.17b)L 我们注意到，任意一组两个输入 v11 和 v12 都可以用差模输入 V I D 和共模输入 V Z C 表示如下：V I 1 = V I C + -( 12.1 8a)V I D 2 V I 2 = V I C - - V I D(1 2.18b)2 以这种方式看待输入，我们可以说差分放大器的输出与共模输入信号 V I C 无关。它仅取决于差模输入信号 V I D。转移特性，即式(12.7)和(12.15)以及图12.4和图12.6，告诉我们差模输入的幅度

信号 V I D 对于双极差分放大器必须小于 2kT/q，对于 MOSFET 差分放大器必须小于 (IBIAS/K)*/~，否则输出电压将饱和并变得与 V I D 无关。这通常不是一种很有用的情况，因此我们倾向于在较小的 V I D 下工作，$$
\stackrel{\rightharpoonup}{\nu_{O1}}=\nu_{O2}\equiv\nu_{O C}
$$O1 = O2 O C

对共模电压信号 V I C 的幅度也有一个限制，但它不是通过观察传输特性得到的。相反，它源于晶体管必须保持在其正向有源区的要求。例如，观察图 1 2. 1 ~的双极电路，我们看到如果两个输入端被偏置得过正，晶体管将饱和，因为它们的集电极电压相对于地固定为 VCC - R c I ~ l ~ s / 2。显然，假设 VCE,SAT ==: 0.2 V 且 VBE,ON =3 0.6 V，我们必须有 V I C < Vcc - R c I B I A ~ / ~+ 0.4 V。当两个输入端被负向偏置时，V I C 的限制源于构成偏置电流源的晶体管（即提供 IBIAS 的晶体管）。对于足够负的 V I C，这些晶体管中的一个将饱和（当我们讨论第 12.5 节中的电流源电路时，哪一个将是显而易见的），并且电流源电路将不再工作

$$
\mathtt{S i s t o r s}}\\ {\mathtt{2r e l a-}}\\ {\mathtt{s i m i n o r}
$$

> 原图：![公式](assets/formula/p0393_f1.png)

$$
\stackrel{\rightharpoonup}{\nu_{O1}}=\nu_{O2}\equiv\nu_{O C}
$$

> 原图：![公式](assets/formula/p0393_f2.png)

适当。共模电压的允许范围称为共模电压摆幅，是差分放大器级经常引用的性能参数之一。12.3 小信号线性分析 在差分放大器的小信号分析中，我们将大量使用差模和共模输入信号的概念。这些输入的对称性以及电路的对称性和线性可以结合起来，产生非常强大的分析技术。我们将首先以相当一般、抽象的方式讨论这些技术，称为半电路技术。然后我们将应用它们来计算差分放大器的小信号线性增益以及输入和输出电阻。12.3.1 半电路技术 考虑一个具有两个输入端和两个输出端的对称电路，如图12.7a所示。该电路可以分为两个相同的半电路，并通过若干连接线相连，如图12.7b所示。如果 th

当相同的电压 V I C 施加到两个输入端时，如图 12.8 所示，我们可以立即根据对称性看出两个输出端子上的电压必定相等；即，"01 = v02 = voc 当(12.19)v11 = vI2 = V I C 此外，根据对称性我们可以说，连接电路两半的任何链路中必定没有电流流动。论据是，由于电路中的完全对称性，没有任何理由使任何链路中的电流沿一个方向流动而不是另一个方向。唯一一致的条件是电流为零。如果在任何链路中都没有电流流动，那么它们可以在不影响电路的情况下被切断。因此，给定 V I C，我们可以通过断开所有链路并求解电路的一半来确定 voc 将是什么。这在

差分放大器级 383

v$$
\coprod_{\frac{1}{2}}^{9}
$$1 2 9

"il Q$$
\coprod_{\frac{1}{2}}^{9}
$$1 2 9

半电路 E'01 's - - - R L 半电路

![插图](assets/figure/p0394_g1.png)

$$
\coprod_{\frac{1}{2}}^{9}
$$

> 原图：![公式](assets/formula/p0394_f2.png)

FIGURE 12.7(a) 对称电路；(b) 由若干导电连接相连的两个相同半电路。Fig. 12.8. 这一观察具有实际意义，因为新创建的用于共模输入的半电路通常比原始完整电路更容易求解。如果分别将大小相等但极性相反的电压 V ID 和 -VID 施加到输入端 v11 和 v12，那么通常只有在电路为线性且不含独立源的特定情况下，我们才能对对称电路实现类似的简化。这听起来有些限制性，但当你意识到这正是我们进行小信号分析时所遇到的那类电路时，就不会这么认为了。那么，考虑一个对称的线性小信号等效电路，它具有两个输入端、两个输出端且不含独立源。当分别将大小相等但极性相反的电压 vid 和 -vid 施加到输入端 vi1 和 vi2 时，根据对称性，输出端也必须大小相等且极性相反；即 V

$$
\sum\limits_{i=1}^{\infty<i}
$$i=1 <i

图12.8(a) 施加共模输入信号的对称电路；(b) 半电路等效。

( 12.2 1 a)(1 2.2 1 b)

要求电路是线性的意味着最高阶项至多只能是线性项；要求没有独立源意味着不会有常数项；要求电路是对称的意味着这些表达式是对称的。现在，如果 V i 1 = - V ~ Z = V i d，我们由式(12.21a)和(12.21b)直接得到 v,1 = -v02 = V O d。我们还可以对两个半电路之间任何连接处的电压差作出一些论断。特别地，它们必定为零，因为在没有任何输入电压时它们为零，并且当右侧的输入电压增加一定量而左侧的输入电压减少相同量时，没有理由它们应当增大或减小。唯一一致的情形是它们保持在0 V。从数学上讲，必定有：在对称电路中，任何对称点处相对于某一参考点（例如地）测得的电压

$$
\sum\limits_{i=1}^{\infty<i}
$$

> 原图：![公式](assets/formula/p0395_f4.png)

差分放大器级 385

1 1 亏 1 1 R L c

中 od + R L 中

以完全相同的方式取决于两个输入信号。也就是说，如果所讨论的对称点标记为“a”，则必须有(12.22a)或简记为(12.22b)因此，如果 V i 1 = - ~ i 2，则显然 va = 0。这一结果就是差模输入等效于说在共模输入下链路中的电流为零。它对电路有类似的含义。特别地，如果当 V i 1 = - v i 2 时所有链路都保持在 0 V（即地电势），则它们可以全部连接在一起并接地，而不影响电路工作。因此，我们可以通过将所有链路短接到地并求解其中一个所得半电路中的电压，来用 v i d 表示 v,d。该过程如图 12.9 所示。不难想象，将所有链路短接在一起可以极大地简化对剩余新半电路的分析。vid 0 - - I 0~Linear v h half- circuit - - - - 0 - -

![公式 - -](assets/formula/p0396_f1.png)

![公式 - - - - - -](assets/formula/p0396_f3.png)

$$
\begin{aligned}{}&{{}\nu_{i1}=\nu_{i c}+\frac{\nu_{i d}}{2},}\\ {}&{{}\nu_{i2}=\nu_{i c}-\frac{\nu_{i d}}{2},}\\ {}&{{}\nu_{i3}=\nu_{i c}-\frac{\nu_{i d}}{2}.}\\ \end{aligned}

Thus we can first use half-circuit techniques to solve for the output voltages with\nu_{l1}=\nu_{l c}\;\mathrm{a n d}\;\nu_{l2}=\nu_{l c}.In this case,as we have said,we find\nu_{o1}=\nu_{o2}=\nu_{o c}.Then we use half-circuit techniques to solve for the output voltage's with\nu_{l1}=\nu_{l d},and\nu_{l2}=-\nu_{l d}.In this case we obtain\nu_{o1}=-\nu_{o2}=\nu_{o d}.Having\nu_{o d}and\nu_{o c},we superimpose these results to obtain the total output voltages\begin{array}{r}{\nu_{o1}=\nu_{o c}+\frac{\nu_{o d}}{2}}\end{array}(12.25a)
$$因此，我们可以首先使用半电路技术求解当 l1 = l c 且 l2 = l c 时的输出电压。在这种情况下，如我们所说，我们得到 o1 = o2 = o c。然后我们使用半电路技术求解当 l1 = l d 且 l2 = - l d 时的输出电压。在这种情况下，我们得到 o1 = - o2 = o d。得到 o d 和 o c 后，我们将这些结果叠加，得到总输出电压阵列 r o1 = o c + o d 2 array 12.25a

$$
\begin{aligned}{}&{{}\nu_{i1}=\nu_{i c}+\frac{\nu_{i d}}{2},}\\ {}&{{}\nu_{i2}=\nu_{i c}-\frac{\nu_{i d}}{2},}\\ {}&{{}\nu_{i3}=\nu_{i c}-\frac{\nu_{i d}}{2}.}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0397_f1.png)

$$
Thus we can first use half-circuit techniques to solve for the output voltages with\nu_{l1}=\nu_{l c}\;\mathrm{a n d}\;\nu_{l2}=\nu_{l c}.In this case,as we have said,we find\nu_{o1}=\nu_{o2}=\nu_{o c}.Then we use half-circuit techniques to solve for the output voltage's with\nu_{l1}=\nu_{l d},and\nu_{l2}=-\nu_{l d}.In this case we obtain\nu_{o1}=-\nu_{o2}=\nu_{o d}.Having\nu_{o d}and\nu_{o c},we superimpose these results to obtain the total output voltages\begin{array}{r}{\nu_{o1}=\nu_{o c}+\frac{\nu_{o d}}{2}}\end{array}(12.25a)
$$

> 原图：![公式](assets/formula/p0397_f2.png)

在分析差分放大器时，这些半电路观察结果在几个方面都很有用，而差分放大器往往是非常对称的电路。第一个应用是用于偏置分析。从偏置的角度来看，输入为零，这当然意味着它们相等，即共模，这意味着我们可以使用共模半电路技术来计算电路中的静态电流和电压。这有时很有用，我们已经在说差分对每一半各流过一半偏置电流时用到了它。半电路技术在差分放大器设计中的第二个应用是用于小信号线性等效电路分析。在这里，半电路技术的影响要显著得多，因为我们现在还可以利用叠加。也就是说，一般而言，两个任意输入 V I 1 和 v I 2 可以用共模和差模输入来表示，正如我们在第 12.2.3 节中所看到的。如果我们处理

在处理线性电路时，我们可以分别求出由这些输入（即共模和差模输入）各自产生的输出信号，并利用叠加原理重构总响应。为了进行这类分析，我们首先用 v i 1 和 v i 2 定义小信号差模和共模信号：( 1 2.23 a)将输入用这些量表示，我们直接有 v i 1 = vic + 2 v i d(12.23b)( 1 2.24a)V i d v i 2 = vic - -(1 2.24b)2 因此我们可以首先使用半电路技术求解当 V i 1 - - vic 且 v i 2 = Vie 时的输出电压。在这种情况下，如我们所说，我们得到 vol = v o 2 = voc。然后我们使用半电路技术求解当= v i d 且 v i 2 = - V i d 时的输出电压。在这种情况下我们得到 v o l = -vo2 = v o d。有了 v o d 和 voc，我们将这些结果叠加得到总输出电压 VOl = v o c + -( 1 2.25 a)v o d 2( 12.25 b)这种方法的优点是，通常更容易 f

使用半电路技术，在给定 vid 和 vic 的情况下求 V o d 和 voc，比使用整个电路、在给定 Vi1 和 v i 2 的情况下计算 v01 和 v 0 2 而不利用问题的对称性更容易。所有这些要点最好通过几个例子来理解，我们接下来将转向这些例子。

差分放大器级 387

12.3.2 差模和共模电压$$
\begin{aligned}&A_{\nu d}\equiv\frac{\nu_{od}}{\nu_{id}}\\&A_{\nu c}=\frac{\nu_{oc}}{\nu_{ic}}\\ \end{aligned}

\begin{aligned}&\nu_{o1}=\nu_{oc}+\frac{\nu_{od}}{2}\\ &\\ &(6)and(12.27)this becomes\\ &\quad\nu_{o1}=A_{\nu c}\nu_{ic}+A_{\nu d}\frac{\nu_{id}}{2}\\ &definitions of\nu_{ic}and\nu_{id},we find\\ &\quad\nu_{o1}=A_{\nu c}\frac{(\nu_{i1}+\nu_{i2})}{2}+A_{\nu d}\frac{(\nu_{i1}-\nu_{i2})}{2}\\ &\\ &\nu_{o1}=\left[\frac{(A_{\nu c}+A_{\nu d})}{2}\right]\nu_{i1}+\left[\frac{(A_{\nu c}-A_{\nu d})}{2}\right]\nu_{i2}\\ \end{aligned}
$$

$$
\begin{aligned}&A_{\nu d}\equiv\frac{\nu_{od}}{\nu_{id}}\\&A_{\nu c}=\frac{\nu_{oc}}{\nu_{ic}}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0398_f1.png)

$$
\begin{aligned}&\nu_{o1}=\nu_{oc}+\frac{\nu_{od}}{2}\\ &\\ &(6)and(12.27)this becomes\\ &\quad\nu_{o1}=A_{\nu c}\nu_{ic}+A_{\nu d}\frac{\nu_{id}}{2}\\ &definitions of\nu_{ic}and\nu_{id},we find\\ &\quad\nu_{o1}=A_{\nu c}\frac{(\nu_{i1}+\nu_{i2})}{2}+A_{\nu d}\frac{(\nu_{i1}-\nu_{i2})}{2}\\ &\\ &\nu_{o1}=\left[\frac{(A_{\nu c}+A_{\nu d})}{2}\right]\nu_{i1}+\left[\frac{(A_{\nu c}-A_{\nu d})}{2}\right]\nu_{i2}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0398_f2.png)

增益 我们已经知道，差分放大器对差模输入信号的响应与对共模输入信号的响应不同。为了量化这一差异，我们定义两个电压增益，即差模电压增益 A v d 和共模电压增益 A,,，如下： A v d - v o d(12.26)V i d v o c A,, E -( 12.27)VLC 如果我们知道一个电路的 A v d 和 A,,，那么对于给定的一组输入电压，就可以求出其输出电压。例如考虑 v o l： v o d(12.28a)Vol = v o c + 2 由式(12.26)和(12.27)，这变为 v i d Vo1 = A v c V i c + A v d - 2(I 2.28b)然后，利用 vi, 和 v i d 的定义，我们得到( 1 2.28~)或者，重新整理后，vo1 = [ ( A v c -I- A v d ) ] V i 1 + [(Avc - A v d )( 1 2.2 8d)] V i *类似地，我们可以求出 v 0 2 =(12.29)V i 2 2(12.30)细心的读者会注意到，我们在前面的大信号分析中说过，输出电压不依赖于共模输入信号[例如见式(12.7)]，然而式(12.2

$$
\mathrm{{\bf{\cal C}}MRR}\equiv\frac{A_{vd}}{A_{vc}}
$$C MRR A vd A vc

上述讨论可以通过引入所谓的共模抑制比（CMRR）来定量描述。CMRR 定义为由差模输入信号 vid 产生的输出电压 v,1 与由相同的共模输入信号 vic 产生的输出电压之比。我们有 CMRR - A v d(12.31)A,, 目标是使这个量尽可能大。现在我们来看一些特定电路的 A,, 和 Avd 的计算，以此作为对前述讨论的说明。作为第一个例子，考虑图 12.1a 的双极电路。对于在偏置点 61 = 6 2 和 IC = I B I A ~ / ~ 附近的中频小信号工作，线性等效电路如图 12.10 所示。注意，我们假设偏置电流源具有有限的输出电阻 RI。RI 大概很大。还要注意，为了获得对称电路，有必要将单个电阻 RI 画成两个值为 2111 的并联电阻。在图 12.1 中

![插图](assets/figure/p0399_g1.png)

$$
\mathrm{{\bf{\cal C}}MRR}\equiv\frac{A_{vd}}{A_{vc}}
$$

> 原图：![公式](assets/formula/p0399_f1.png)

图12.10中分别画出了差分输入信号和共模输入信号的半电路模型，分别对应图12.11a和12.11b。剩下的就是分析我们在第11章单晶体管放大器级工作中非常熟悉的电路。我们可以通过观察直接写出(12.32)和(12.33)。

图12.10 图12.1~中双极差分放大器电路的小信号中频段线性等效电路。

差分放大器级 389

图12.1a和12.10电路的一半电路模型：(a) 用于差模输入信号；(b) 用于共模输入信号。

其中Rt是RL和Rc的并联组合。显然，如果RI非常大，A,,将非常小（即<< 1），而Avd将相对较大。共模抑制比为g,,,RI。接下来考虑图12.2的两个电路。差模输入信号的半电路模型画在图12.12中。这些电路与带有退化发射极级的单晶体管级以及源极跟随器级的相似性是显而易见的。同样，差模电压增益可以通过观察直接写出。对于图12.12a中的电路，我们有(12.34)，对于图12.12b中的电路，我们有Avd 1(12.35)。你应该能够自己证明，图12.12~电路的共模电压增益为-Rc/(RE + 2R1)，而图12.12b的共模电压增益约为1。也许令人惊讶的是，就共模电压增益而言，这最后一个共模电压增益是大的，但这没有实际后果，因为该级总是用在其他差分级之后

![插图](assets/figure/p0400_g1.png)

![插图](assets/figure/p0400_g2.png)

具有非常小的共模输出。也就是说，没有共模信号残留，因此不衰减地通过它不会引起任何问题。

W

Vid

-L - - -

(b)图12.12 半电路差模输入模型：(a)图12.2~中电路的；(b)图12.2b中电路的。

这几个例子应当向你提供了直观证明：半电路分析技术极大地简化了分析差分放大器小信号电压增益性能的问题。在接下来的几节中，我们将把讨论扩展到电流增益以及输入和输出电阻，并将看到半电路技术实用性的进一步证据。12.3.3 电流增益 迄今为止，我们一直专注于将电压信号作为差分放大器的输入和输出。这是我们通常思考差分放大器的方式，但我们也可以考察电流输入和输出。我们选择电压在很大程度上是基于便利性，以及认识到我们通常将电流流过负载所引起的电压降视为我们的信号。尽管如此，重要的是要认识到，任意一组输入电流 i i l 和 ii2，也可以用共模输入电流 ii 和差模

![插图](assets/figure/p0401_g1.png)

![公式 -L - - -](assets/formula/p0401_f1.png)

共模输入电流 iid；即，

差分放大器级 391$$
i_{i2}=i_{i c}-\frac{i_{i d}}{2}
$$i i2 =i i c - i i d 2

( 12.3 6a)$$
i_{i2}=i_{i c}-\frac{i_{i d}}{2}
$$i i2 =i i c - i i d 2

ii2 = ii, - - i i d(1 2.36b)$$
i_{i2}=i_{i c}-\frac{i_{i d}}{2}
$$i i2 =i i c - i i d 2$$
\displaystyle{\begin{array}{l}{\displaystyle i_{o1}=i_{o c}+\frac{i_{o d}}{2}}\\ {\displaystyle i_{o2}=i_{o c}-\frac{i_{o d}}{2}}\end{array}}
$$array l i o1 =i o c + i o d 2 i o2 =i o c - i o d 2 array$$
\left\{\begin{array}{l}{A_{i c}=\frac{i_{o c}}{i_{i c}},}\\ {}\\ {A_{i d}=\frac{i_{o d}}{i_{i d}},}\end{array}\right.
$$array l A i c = i o c i i c, A i d = i o d i i d, array.

2 其中 itc 和 i i d 的定义与 V i c 和 V i d 的定义类似且一致：iic( i i l + i i 2 )(12.37a)2 i j d E i i l - i i 2(12.37b)当共模输入电流 i ic 施加到两个输入端时，输出电流 i ol 和 i 02 均为 i oc。当差模输入电流 i id 施加到输入端 1、其负值施加到输入端 2 时，输出电流大小相等，为 l i o d l，且符号相反（即 i,l = i o d 和 i 0 2 = - i o d ）。利用叠加，我们发现总输出电流由下式给出：iol = io, + -(1 2.3 8a)i o d 2 io:! = io, - 7 i o d(1 2.3 8b)L 我们如下定义共模电流增益 A i, 和差模电流增益 A i d：Ai, 5 -. i oc( 1 2.3 9a)i i c Aid = - od( 1 2.3 9b)i i d 正如设计良好的差分放大器的共模电压增益通常非常小一样，其共模电流增益也非常小。差模电流增益通常

$$
i_{i2}=i_{i c}-\frac{i_{i d}}{2}
$$

> 原图：![公式](assets/formula/p0402_f1.png)

$$
\displaystyle{\begin{array}{l}{\displaystyle i_{o1}=i_{o c}+\frac{i_{o d}}{2}}\\ {\displaystyle i_{o2}=i_{o c}-\frac{i_{o d}}{2}}\end{array}}
$$

> 原图：![公式](assets/formula/p0402_f2.png)

$$
\left\{\begin{array}{l}{A_{i c}=\frac{i_{o c}}{i_{i c}},}\\ {}\\ {A_{i d}=\frac{i_{o d}}{i_{i d}},}\end{array}\right.
$$

> 原图：![公式](assets/formula/p0402_f3.png)

$$
R_{i c}\equiv\frac{v}{i_{i c}}\quad,\quad
$$而共模输入电阻 Ri 定义为 R. = - vie(1 2.41)I C - iic 半电路技术可用于计算这些量。由于半电路模型类似于第 11 章中讨论的单晶体管放大器级的模型，你们已经熟悉它们。例如，对于图 1 2. 1 1 ~和 b 的电路，Rid 为 rn，Ric 为 rn + ( p + 1) 21R1。后者基本上就是 2pRI。观察这两个结果，我们看到 Ric 显然极其大，而 Rid 则相对小得多。类似地，由于输出主要来自差模信号，几乎只有差模输出电阻 Rod 才是令人感兴趣的。该电阻使用差模半电路来计算。将输入置为零（即短接到地），并计算从输出端子看回去所看到的电阻。该电阻定义为 Rod。对于上述定义，Rod 是 ou

$$
R_{i c}\equiv\frac{v}{i_{i c}}\quad,\quad
$$

> 原图：![公式](assets/formula/p0403_f1.png)

对于单端输出，即当取 v1 或 v02（或 iol 或 i02）作为输出时，输出电阻即为该端口的输出电阻。如果改为在两个输出之间取输出（即双端输出），则 vo 将为 (vel - v02)，即 Vod，而 io 仍为 iod/2。因此，从两个输出端看回去所见的输出电阻为 2v0d/iod，即 2R0d。12.4 输出、电流镜和有源负载 差分放大器提供输出电压的选择，这一问题值得稍作讨论。我们已经确定了三种输出信号：vol、v02 和 vo。在本领域的行话中，vol 和 vo2 被称为单端输出。出于很快将变得显而易见的原因，vol 被称为正常（或同相）单端输出，而 v02 被称为反相单端输出。同样地，v 被称为双端输出。注意，对于我们在 12.3.2 节中分析的电路（即图 12.2 以及图 12.10 至 12.12 所示的电路），我们

假设我们取的是单端输出。现在我们要说明，如果共模电压增益小到可以忽略——而在设计良好的差分放大器中总是如此——那么这三个信号都以一种简单的方式相互关联。为此，我们分别参考关于 vO1 和 vO2 的式 (12.28d) 和式 (12.29)。我们假设所处理的是一个设计良好的电路，其共模电压增益非常小（即 A,, 0），首先从式 (12.28d) 得到 v i d vo1 % Avd 2( 12.42a)我们也可以将其写为( 12.42b)

差分放大器级 393

 2 为 o2 C with o2 -A vd id 2 o2 - o1

接下来，我们从式 (12.29) 看到，v02 可以写为 - A v d 2 v 0 2 V i d，因此 v 0 2 = -Val 或 最后，v, 是 v O l v 0 2，所以我们有 v o == 2 V 0 ]因此 v o A v d v i d 或等价地，( 12.43a)(12.43b)( 12.43 c)(1 2.44a)(12.44b)比较式 (12.42b)、(12.43c) 和 (12.44~) 表明，这三个信号都包含相同的信息；v O l 和 v 0 2 只是相位相差 180°，而 vo 的幅度是 v O l 和 v 0 2 的两倍。在其他条件相同的情况下，你逻辑上会选择 vo 作为输出信号，因为它看起来更大。它通常确实更大，但需要提醒一句，因为这里涉及一个相当微妙的问题。为了看清它是什么，让我们假设我们感兴趣的是将输出加到同一个负载 RL 上。在观察双端输出的情况下，该负载将连接在两个输出端子之间。当我们画出差模半电路时，该负载将变为一个电阻

![公式 - A v d 2 v 0 2 = -Val](assets/formula/p0404_f1.png)

在输出节点与地之间具有量值 R L / ~（即图 12.11 和图 12.12 中所画电路中 RL 出现的位置），这些电路是为单端输出而画的。这可能意味着 A v d 会减小，这就是我们需要谨慎的原因。如果我们处理的是发射极或源极跟随器级，在处理输出级时通常就是这种情况，那么 A v d 不会因这一改变而显著减小，而且我们确实能获得两倍的增益。然而，如果我们处理的是任何其他级，A v d 就会减小，我们就不会获得这么大的增益。通常需要接地输出，在这种情况下 vo 不是有用的输出。在这种情形下，必须取 v o l 或 v02 作为输出。除非采取一些措施，否则这会导致增益减小两倍。为重新获得这两倍增益可以采取的一种措施是使用电流镜将双端输出 vo 转换为接地的单端输出。电流镜电路

如图 12.13 所示，连同常规共发射极差分级一起。在常规级中，信号电流 i（等于 g, i f V j d / 2）产生输出电压 v,d，等于 i R ~ R c / (l i ~ + Rc)。在电流镜电路中，用作集电极“电阻”的两个 pnp 晶体管的电流通过将这两个晶体管的基极和发射极连接在一起而被约束为相等。由于差分对中的电流增加和减少 i（等于 g m v i d / 2），因此负载中被迫流过电流 2i，产生$$
\sum_{i=1}^{\frac{n}{2}+V_{CC}}\left|\int_{0}^{1}I_{BIAS}/2+i\right.\quad\left.\int_{\frac{n}{2}}^{\frac{n}{2}+V_{CC}}\right|_{R_{C}}^{\frac{n}{2}}
$$i=1 n 2 +V CC | 0 1 I BIAS /2+i.. n 2 n 2 +V CC | R C n 2

P + vcc$$
\sum_{i=1}^{\frac{n}{2}+V_{CC}}\left|\int_{0}^{1}I_{BIAS}/2+i\right.\quad\left.\int_{\frac{n}{2}}^{\frac{n}{2}+V_{CC}}\right|_{R_{C}}^{\frac{n}{2}}
$$i=1 n 2 +V CC | 0 1 I BIAS /2+i.. n 2 n 2 +V CC | R C n 2

$$
\sum_{i=1}^{\frac{n}{2}+V_{CC}}\left|\int_{0}^{1}I_{BIAS}/2+i\right.\quad\left.\int_{\frac{n}{2}}^{\frac{n}{2}+V_{CC}}\right|_{R_{C}}^{\frac{n}{2}}
$$

> 原图：![公式](assets/formula/p0405_f1.png)

$$
\frac{b-V_{E E}}{(b)}
$$ d m d i e f g m -side c c i d i s p =- g mn id /2 g on +g mp +2 g p +g op - g mn g mp 0 0 i d i e f i d d i d d i d d i d d i

(3 -VEE(4(b)图 12.13(a) 电流镜输出级；(b) 传统的单端输出。输出电压 v，等于 2 i R ~。现在输出电压甚至比之前的两倍还要大，因为 RL 总是大于 RL 与 Rc 并联。如果你回想起我们在第 11 章关于有源负载的讨论，你就会认识到这最后的结果是电流镜也涉及使用有源负载这一事实的结果。将图 12.13 的电流镜电路与图 11.7b 中带 pnp 有源负载的电路进行比较，我们看到它们是相同的基本思想。然而，重要的是，在目前的差分放大器实现中，负载甚至更有源，并使我们的增益加倍。物理上发生的情况是，我们正在向 npn 晶体管和 pnp 有源负载晶体管两者施加信号，正如我们上面所讨论的，并且如下文我们将再次看到的。正如我们从第 11 章的讨论中所知，使用有源负载使我们有可能使用一个 v

$$
\frac{b-V_{E E}}{(b)}
$$

> 原图：![公式](assets/formula/p0405_f2.png)

![公式 - _ --- V7rp - k o n + g m p -t 2'gTp + gap)](assets/formula/p0405_f3.png)

非常大的负载电阻并获得非常大的增益。在这种情况下，我们需要研究器件的输出电导在限制增益方面所起的作用。为探讨这一点，考虑图12.14所示的小信号线性等效电路，它们对应于图12.13~中的电流镜。图中示出了两个电路，一个用于电流镜的左侧，一个用于右侧。下标n和p分别指npn和pnp晶体管。首先看左侧电路，我们看到右侧电路所需的v，，为 - _g m n ( ~ i d / 2 )g m n V i d --- V7rp -(12.45)k o n + g m p -t 2'gTp + gap)g m p 2 其中我们利用了gon、g，，远小于grnp和g，，这一事实来简化表达式。我们立即看到，中的gmpvnp发生器

差分放大器级 395

(b)图12.14 用于分析图12.13~中电流镜电路的小信号线性等效电路：(a)电路左侧；(b)电路右侧。

![插图](assets/figure/p0406_g1.png)

$$
\begin{aligned}&\nu_{o}=\frac{g_{mn}\left(\nu_{id}/2\right)-g_{mp}\nu_{\pi p}}{g_{on}+g_{op}+G_{L}}\approx\frac{g_{mn}\nu_{id}}{g_{on}+g_{op}+G_{L}}\\ &\approx\left(1-\right)\\ \end{aligned}
$$右侧电路与 V i d 成正比；它为 -gm,vid/2。现在关注右侧电路，我们看到有 v, = gmn (Vid / 2 ) - gmpV.rrp g m n v i d(1 2.46)~go, + g o p + GL go, + g o p + GL 因此差模电压增益AVd为 g m n / ( g o n + go, + GL)。如果 RL 相对较小，且 GL 远大于 go, 或 go,，则该电压增益就是 g,RL。如果 RL 较大，最大增益将受 go, 和 go, 限制；我们熟悉的 g m r o（或 g m / g o）因子再次出现。重要的是要认识到，只有当我们愿意接受单端输出时，才能使用电流镜，但这通常正是我们想要的，并且一般没有问题。12.5 电流源设计 在 11.1.1 节讨论单晶体管放大器级的偏置时，我们看到，只要晶体管处于正向有源区，晶体管中的静态集电极电流就可以独立于输出电阻和负载电阻而建立。我们可以说

![插图](assets/figure/p0406_g1.png)

![公式 v, = gmn (Vid / 2 ) - gmpV.rrp go, + g o p + GL go, + g o p ](assets/formula/p0406_f1.png)

是另一种方式：例如，在双极晶体管中，大信号模型的输出部分（即共基极连接中的基极-集电极电路或共发射极连接中的集电极-发射极电路）只是一个电流源（分别为 (YF i~ 或 PF i~），它仅取决于输入而不取决于负载。MOSFET 也是如此，饱和状态下的输出电流为 K ( v ~ s - V T > ~ / ~，与输出 V D S 无关。我们现在利用这一特性来获得偏置我们的差分对所需的电流源 1 ~ 1 ~ s。我们将研究若干设计，既有双极型的也有 MOSFET 的。


