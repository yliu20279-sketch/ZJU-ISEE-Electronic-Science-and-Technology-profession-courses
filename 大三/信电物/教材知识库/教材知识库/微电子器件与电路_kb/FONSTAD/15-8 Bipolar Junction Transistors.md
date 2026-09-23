---
book: "Microelectronic Devices and Circuits"
code: "FONSTAD"
chapter: "8 Bipolar Junction Transistors"
sid: "15"
start_page: 197
---

## 8 Bipolar Junction Transistors

> 页码 197–257

在完成了对 pn 结二极管的建模之后，我们现在将注意力转向双极结型晶体管，即 BJT。BJT 有两种类型，pnp 和 npn，其中一种结构只是另一种结构将 n 换成 p、将 p 换成 n 的变换。我们将首先把注意力集中在 npn BJT 上。之后，处理 pnp BJT 将会很直接。图 8.1 展示了 npn 双极结型晶体管可能的外观示例。该器件工作的“心脏”是直接位于接触 E（发射极接触）下方并延伸至背接触 C（集电极接触）的部分。接触 B 表示基极接触。该器件的这一部分如图 8.2 所示。这就是我们将在本章中分析的结构，以建立 BJT 端特性的模型。然而，在此之前，我们将首先尝试定性地理解该器件是如何工作的。BJT 可以从多个角度来理解。一种方式是将其视为两

紧密排列且相互作用的 pn 结，这基本上就是本章模型将要呈现的方式。其中一个结，即基极-集电极结，处于反向偏置，其电流（集电极电流）通常应小到可忽略。然而在 BJT 中，该结非常靠近第二个结，即发射极-基极结。如果发射极-基极结正向偏置，电子将穿过它从发射极注入到基极，并朝向基极-集电极结；其结果将产生集电极电流，因为这些电子将容易地穿过反向偏置的基极-集电极结。此外，该集电极电流的大小将直接取决于注入基极的电子数目（即取决于发射极电流），而后者又直接取决于发射极-基极电压。因此我们将集电极电流视为受发射极-基极电压控制，并与发射极电流成正比，或者同样地 1

$$
\operatorname{o n m i c}^{\sum1}L
$$n si I A1 图8.1 使用所谓平面工艺在硅中制备的基本npn双极晶体管的横截面。以及基极电流（即发射极电流与集电极电流之差）。理解npn BJT的另一种方式是将其视为被p型势垒隔开的两个n型半导体区域。在一个n型区域（发射极）与另一个n型区域（集电极）之间施加正偏置，使发射极中的电子被吸引到集电极。然而，由于介于其间的p型区域（基极）阻挡电子，因此没有电流流动。但是，通过在第一个n型区域（发射极）与p型区域（基极）之间施加第二偏置，基极区域对电子流所呈现的势垒可以被降低，从而将有电流流动。如果处理得当，基极到发射极电压的微小变化将导致从发射极流向集电极的电流发生很大变化，并且该晶体管将具有可观的

$$
\operatorname{o n m i c}^{\sum1}L
$$

> 原图：![公式](assets/formula/p0197_f1.png)

![公式 - - + wC](assets/formula/p0197_f2.png)

$$
\begin{array}{r l}&{\underset{E}{\mathrm{~i s~a s s u n e d~}}(}\\ &{\underset{\mathrm{~n d~}}{\mathrm{~i s~a s s u n e d~}}(}\end{array}
$$（在第IO章中）我们将看到另一种类型的器件，即场效应晶体管，在其中我们将与阻挡区形成电容性接触。在讨论该器件之后，比较和对比这两种器件将是有趣的。在本章中，我们将从双极结型晶体管中端电压与电流之间静态关系的定量模型开始；我们将要开发的模型称为Ebers-Moll模型。在讨论该模型及其局限性之后，我们将为双极结型晶体管开发若干大信号电路模型，包括时变信号模型。我们还将为BJT开发各种线性电路模型，适用于描述该器件对静态工作点附近小信号变化的响应。我们所开发的模型在复杂性和推导时所做假设方面差异很大；我们的目标之一是理解何时使用哪种模型。我们将

$$
\begin{array}{r l}&{\underset{E}{\mathrm{~i s~a s s u n e d~}}(}\\ &{\underset{\mathrm{~n d~}}{\mathrm{~i s~a s s u n e d~}}(}\end{array}
$$

> 原图：![公式](assets/formula/p0198_f1.png)

本章最后将考察光激发 BJT，即我们称为光电晶体管的器件。8.1 均匀掺杂一维 BJT 的 Ebers-Moll 模型 图 8.1 所示 BJT 的核心是发射极接触下方的区域，该区域在很大程度上可建模为如图 8.2 所示的准一维晶体管。该器件由三个均匀掺杂区域——发射极、基极和集电极——组成，其掺杂浓度分别为 NDE、NAB 和 N ~ c，宽度分别为 W E、wg 和 W C，如图 8.2 所示。注意，我们添加了下标 E、B 或 C，以表示我们分别处理的是发射极、基极或集电极。我们还将为某些其他参数添加这样的下标（E、B 或 C），以表示它们属于哪个区域。例如，de^ 是基极中的电子扩散常数。最后，假定每个区域中的少数载流子扩散长度远大于有效宽度

该区域（例如，L ~ E>> w;）。我们在器件端子上施加任意电压 V B E 和 v ~ c，并求电流 i~ 和 ic 是多少。也就是说，我们想要确定 i ~ ( v g ~, V B C ) 和 E ' c ( v ~ E, vgc)。注意第三个电流 ig 并不独立于这两个电流；也就是说，iB 为 -(iE + ic)。类似地，第三个电压 V C E 也不独立；也就是说，V C E 为 -(vgc - ~ B E )。8.1.1 叠加
直接求解这个问题是可能的，甚至并不特别困难。一旦 V B E 和 vgc 被指定，所有边界条件就都已知，并且*我们称该器件为准一维的，因为基极电流，即流入端子 B 的电流，显然必须从侧面流入，所以该问题不可能真正是一维的。尽管如此，忽略由该电流引起的横向电阻电压降是一个良好的初步近似，理由是它在大多数晶体管的大多数工作范围内都会很小。

MICROELECrROMC DEVICES AND CIRCUITS

$$
n^{\prime}(0^{+})=\frac{n_{i}^{2}}{N_{A B}}(e^{q\nu_{B E}/k T}-1)\eqno(8.2)
$$相应的流动问题都是良定义且可解的。然而，如果我们首先通过一次施加一个电压将问题分解为两部分，求解由此产生的电流，然后利用叠加将两个解合并为总解，就能对 BJT 有更深入的理解。因此，我们将问题分为“正向”部分，其中施加 V B E ，并将 v ~ c 设为零；以及“反向”部分，其中施加 VBC ，并将 V 设为 B~零。此时你应当感到有些不自在，因为我们谈论的是在包含各种非线性因素的问题中使用叠加。首先，边界条件是与结电压呈非线性关系（指数）的函数。然而，每个结上只有一个非零电压施加于其上，因此这种非线性从不成为问题，叠加是适用的。更严重的非线性是空间电荷层宽度的依赖性，以及随之而来的

$$
n^{\prime}(0^{+})=\frac{n_{i}^{2}}{N_{A B}}(e^{q\nu_{B E}/k T}-1)\eqno(8.2)
$$

> 原图：![公式](assets/formula/p0199_f1.png)

准中性区宽度与结电压的关系。我们暂时通过假设可以忽略空间电荷层宽度相对于 wg、wi 和 wl 的影响来避免这个问题，因此准中性区宽度不随结偏置的变化而改变（即不是 vBE 和 vBc 的函数）。我们将在第 8.1.5 节回到这一点，并讨论如何设计器件以确保这是一个好的假设。我们还将看到当这一假设开始失效时，器件特性会受到怎样的影响。8.1.2 正向部分（vgc = 0）在正向问题中，我们有 VBC = 0，并希望获得 I' E ( V B E, 0)，我们将其标记为 I'EF，以及 i C ( v B E, 0)，我们将其标记为 i C F。基极-集电极结两侧的过剩少数载流子浓度为零，因为 vBc = 0。我们将其表示为 n'(w,) = 0 和 p'(w2) = 0，其中 + 和 - 上标表示结两侧的空间电荷层边缘。此外，过剩浓度

$$
\delta_{E}=\frac{D}{D}

i_{C F}=-i_{F e}(1-\delta_{B})
$$i C F =-i F e 1- B

该电流由从基极流入发射极的空穴（第一个括号中的第一项）和从发射极流入基极的电子（第二项）组成。也就是说，i E F = i F h f i F e(8.5a)发射极电子电流 i F e 是 npn 晶体管中发射极电流最重要的分量，我们将把注意力集中在它上面。参考式 (8.4)，我们看到 i F e 可以写为 利用这一点，我们可以写为~ ' E F = iFe(1 + 8,)(8.5b)其中 S E 定义为 i F h / i F e，称为发射极缺陷。由式 (8.4) 我们看到 D h N A B W i 8, =(8.7)D e N D E W E i F e 中的一些电子在基极中与空穴复合，但绝大多数穿过基极并流出集电极。因此，集电极电流可以写为 i C F = -iFe(l - 8,)，其中 8~ 表示在发射极处进入的电子在基极中复合的比例。8, 这一项称为基极缺陷。乘积 S B i F e 是基极复合电

$$
\delta_{E}=\frac{D}{D}
$$

> 原图：![公式](assets/formula/p0200_f1.png)

$$
i_{C F}=-i_{F e}(1-\delta_{B})
$$

> 原图：![公式](assets/formula/p0200_f2.png)

电流，我们将其写为 iBr。

在 E 中对齐的总量 IS =-I ES e q BE /kT -1 e IS，中心基极偶极子饱和 c i =q An i 2 D h /N DE w E * +D e /N AB w B * 对齐

为了计算 SB，我们注意到在基极中任意平面 x 上发生的复合为 A ~ ‘ ( x ) / ~ ~ B，其中 7eB 是基极中的少数载流子寿命。因此，基极中的总复合是该量从 Of 到 wg 的积分，将此积分乘以 - q 得到基极复合电流 iB,.:(8.9a)或者，因为 A 和 reB 是常数，(8,9b)由于过剩载流子分布是三角形的，该积分很容易计算。我们通过观察发现它是 n’(OS)wi/2，并且(8.9~)认识到 i F e = -qA D e ~ ~’(Of )/ ~ [;;[见式 (8.3) 和 (8.5a)]，我们可以写出(8.10)因此，因为 ig, = 6~ i F e，我们立即有 这也可以写成(8.11a)(8.11b)回到端电流，我们首先将式 (8.4) 重写为 iEF = -IES p V B E I k T - 1)(8.12a)其中我们定义了 I E S，即发射极-基极二极管饱和电流，为 IES + De/NmW;I)q A n ? ( D i, / N ~ ~ w i(8.12b)使用式 (8.12) 于式 (8.6) 中，我们发现可以写出 i F

$$
\begin{aligned}&\mathrm{total}in\mathrm{E}_{IS}=-I_{ES}\left(e^{q\nu_{BE}/kT}-1\right)\\&\quad\mathrm{e}_{IS},the center-base dipole saturation\mathrm{c}_{i}\\&=q An_{i}^{2}(D_{h}/N_{DE}w_{E}^{*}+D_{e}/N_{AB}w_{B}^{*})\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0201_f1.png)

$$
\begin{array}{r l}&{i_{\mathrm{\tiny~{~\cal~M~S~C~M~S~W~H~C~H~C~B~}}},}\\ &{i_{\mathrm{\tiny~{~\cal~B~F~}}}=-i_{F e}(\delta_{E}+\delta_{B}),}\\ &{i_{\mathrm{\tiny~{~\cal~B~F~}}},i_{\mathrm{\tiny~{~\cal~B~F~}}},i_{\mathrm{\tiny~{~\cal~B~F~}}},}\end{array}

\beta_{F}\equiv\frac{i_{C F}}{i_{B F}}
$$注意，如果 8~ 和 SB 很小，CYF 将非常接近 1，但它总是小于 1。第三个电流，即正向基极电流部分 i ~ p，由下式给出。利用式(8.6)和式(8.8)，这可写为 i B F = - i F e ( S E + 8,)(8.15b)在这一点上，我们应考虑这些结果意味着什么。我们要考察的三个方程是式(8.6)、式(8.8)和式(8.15b)，我们将其汇集于此：i B F = - i F e ( 8 E -k 8,)(8.15b)发射极电流由从发射极流入基区区域的电子 i F e 和从基极流入发射极的空穴组成。式(8.6)将我们的注意力集中在发射极电子电流上，因为电子是能够导致集电极电流的载流子。空穴电流是“损耗的”，因此期望保持 8~ 很小。集电极电流是发射极电子电流减去在基极中复合的电子。显然我们也希望保持 8~ 很小。基极电流由构成 e 的空穴部分的空穴组成

$$
\begin{array}{r l}&{i_{\mathrm{\tiny~{~\cal~M~S~C~M~S~W~H~C~H~C~B~}}},}\\ &{i_{\mathrm{\tiny~{~\cal~B~F~}}}=-i_{F e}(\delta_{E}+\delta_{B}),}\\ &{i_{\mathrm{\tiny~{~\cal~B~F~}}},i_{\mathrm{\tiny~{~\cal~B~F~}}},i_{\mathrm{\tiny~{~\cal~B~F~}}},}\end{array}
$$

> 原图：![公式](assets/formula/p0202_f1.png)

$$
\beta_{F}\equiv\frac{i_{C F}}{i_{B F}}
$$

> 原图：![公式](assets/formula/p0202_f2.png)

发射极电流，iF，， = - 8 E i F e，以及空穴在基极中与电子复合，Z ' B ~ = - 8 ~ i F ~。通过使 8~ 和 SB 很小，我们保持 i g F 的幅度相对于 i C F 和 i E F 很小。所有端电流及其各种分量示于图 8.4 中。你可以参考它并在继续之前回顾前面的讨论。我们经常用基极电流来表示集电极电流，并将基极电流视为信号电流，或控制电流。从式 (8.8) 和 (8.15b) 可以看出，I'CF 和 i g ~ 成正比，我们将比例因子称为正向 beta，PF。我们写出 p - ' C F F = -(8.16)~ B F，从式 (8.8) 和 (8.15b) 可以看出，它可以写成 (8.17a)$$
\begin{array}{cccc}&\begin{array}{cccc}\mathsf{E}&\frac{1}{1}&\mathsf{B}&\frac{1}{1}&\mathsf{C}\\\vdots&\vdots&&\vdots&\\\mathsf{I}_{E}\backslash l_{Fe}\quad&\frac{1}{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\vdots&\vdots&&\vdots&\\\mathsf{I}_{Fe}\quad&\frac{1}{1}&-\mathsf{I}_{CF}=(1-\delta_{0})l_{Fe}&\mathsf{I}_{1}\\\vdots&\vdots&\vdots&\vdots\\\vdots&\vdots&\vdots&\\\mathsf{I}_{Fe}\quad&\mathsf{E}\backslash l_{Fe}\quad&\vdots\\\end{array}&&&\\\begin{array}{cccc}\mathsf{E}&\frac{1}{1}&\mathsf{B}&\mathsf{Key}&\mathsf{I}_{Fey}\\\vdots&\vdots&&\vdots\\\mathsf{I}_{Fe}&\mathsf{I}_{Fe}=(\delta_{E}+\delta_{B})l_{Fe}&\mathsf{I}_{Fey}&\mathsf{I}_{Fey}\\\end{array}&&\\\end{array}\\&\begin{array}{cccc}\mathsf{B}.4&\mathsf{I}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\mathsf{I}_{3}&\mathsf{I}_{3}&\mathsf{I}_{3}&\mathsf{I}_{3}\\\end{array}\\&\begin{array}{cccc}\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\end{array}\\&\begin{array}{cccc}\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\end\cdots
$$ cccc cccc E 1 1 B 1 1 C I E l Fe 1 1 I 1 I 1 I Fe 1 1 - I CF = 1- 0 l Fe I 1 I Fe E l Fe cccc E 1 1 B Key I Fey I Fe I Fe = E + B l Fe I Fey I Fey cccc B.4 I I 1 I 1 I 1 I 2 I 2 I 2 I 2 I 3 I 3 I 3 I 3 cccc I 1 I 1 I 1 I 1 I 2 I 2 I 2 I 2 cccc I 1 I 1 I 1 I 1 I 2 I 2 I 2 I 2

$$
\begin{array}{cccc}&\begin{array}{cccc}\mathsf{E}&\frac{1}{1}&\mathsf{B}&\frac{1}{1}&\mathsf{C}\\\vdots&\vdots&&\vdots&\\\mathsf{I}_{E}\backslash l_{Fe}\quad&\frac{1}{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\vdots&\vdots&&\vdots&\\\mathsf{I}_{Fe}\quad&\frac{1}{1}&-\mathsf{I}_{CF}=(1-\delta_{0})l_{Fe}&\mathsf{I}_{1}\\\vdots&\vdots&\vdots&\vdots\\\vdots&\vdots&\vdots&\\\mathsf{I}_{Fe}\quad&\mathsf{E}\backslash l_{Fe}\quad&\vdots\\\end{array}&&&\\\begin{array}{cccc}\mathsf{E}&\frac{1}{1}&\mathsf{B}&\mathsf{Key}&\mathsf{I}_{Fey}\\\vdots&\vdots&&\vdots\\\mathsf{I}_{Fe}&\mathsf{I}_{Fe}=(\delta_{E}+\delta_{B})l_{Fe}&\mathsf{I}_{Fey}&\mathsf{I}_{Fey}\\\end{array}&&\\\end{array}\\&\begin{array}{cccc}\mathsf{B}.4&\mathsf{I}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\mathsf{I}_{3}&\mathsf{I}_{3}&\mathsf{I}_{3}&\mathsf{I}_{3}\\\end{array}\\&\begin{array}{cccc}\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\end{array}\\&\begin{array}{cccc}\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\end\cdots
$$

> 原图：![公式](assets/formula/p0203_f1.png)

$$
\begin{array}{cccc}&\begin{array}{cccc}\mathsf{E}&\frac{1}{1}&\mathsf{B}&\frac{1}{1}&\mathsf{C}\\\vdots&\vdots&&\vdots&\\\mathsf{I}_{E}\backslash l_{Fe}\quad&\frac{1}{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\vdots&\vdots&&\vdots&\\\mathsf{I}_{Fe}\quad&\frac{1}{1}&-\mathsf{I}_{CF}=(1-\delta_{0})l_{Fe}&\mathsf{I}_{1}\\\vdots&\vdots&\vdots&\vdots\\\vdots&\vdots&\vdots&\\\mathsf{I}_{Fe}\quad&\mathsf{E}\backslash l_{Fe}\quad&\vdots\\\end{array}&&&\\\begin{array}{cccc}\mathsf{E}&\frac{1}{1}&\mathsf{B}&\mathsf{Key}&\mathsf{I}_{Fey}\\\vdots&\vdots&&\vdots\\\mathsf{I}_{Fe}&\mathsf{I}_{Fe}=(\delta_{E}+\delta_{B})l_{Fe}&\mathsf{I}_{Fey}&\mathsf{I}_{Fey}\\\end{array}&&\\\end{array}\\&\begin{array}{cccc}\mathsf{B}.4&\mathsf{I}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\mathsf{I}_{3}&\mathsf{I}_{3}&\mathsf{I}_{3}&\mathsf{I}_{3}\\\end{array}\\&\begin{array}{cccc}\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\end{array}\\&\begin{array}{cccc}\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\end\cdots
$$ cccc cccc E 1 1 B 1 1 C I E l Fe 1 1 I 1 I 1 I Fe 1 1 - I CF = 1- 0 l Fe I 1 I Fe E l Fe cccc E 1 1 B Key I Fey I Fe I Fe = E + B l Fe I Fey I Fey cccc B.4 I I 1 I 1 I 1 I 2 I 2 I 2 I 2 I 3 I 3 I 3 I 3 cccc I 1 I 1 I 1 I 1 I 2 I 2 I 2 I 2 cccc I 1 I 1 I 1 I 1 I 2 I 2 I 2 I 2

$$
\begin{array}{cccc}&\begin{array}{cccc}\mathsf{E}&\frac{1}{1}&\mathsf{B}&\frac{1}{1}&\mathsf{C}\\\vdots&\vdots&&\vdots&\\\mathsf{I}_{E}\backslash l_{Fe}\quad&\frac{1}{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\vdots&\vdots&&\vdots&\\\mathsf{I}_{Fe}\quad&\frac{1}{1}&-\mathsf{I}_{CF}=(1-\delta_{0})l_{Fe}&\mathsf{I}_{1}\\\vdots&\vdots&\vdots&\vdots\\\vdots&\vdots&\vdots&\\\mathsf{I}_{Fe}\quad&\mathsf{E}\backslash l_{Fe}\quad&\vdots\\\end{array}&&&\\\begin{array}{cccc}\mathsf{E}&\frac{1}{1}&\mathsf{B}&\mathsf{Key}&\mathsf{I}_{Fey}\\\vdots&\vdots&&\vdots\\\mathsf{I}_{Fe}&\mathsf{I}_{Fe}=(\delta_{E}+\delta_{B})l_{Fe}&\mathsf{I}_{Fey}&\mathsf{I}_{Fey}\\\end{array}&&\\\end{array}\\&\begin{array}{cccc}\mathsf{B}.4&\mathsf{I}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\mathsf{I}_{3}&\mathsf{I}_{3}&\mathsf{I}_{3}&\mathsf{I}_{3}\\\end{array}\\&\begin{array}{cccc}\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\end{array}\\&\begin{array}{cccc}\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}&\mathsf{I}_{1}\\\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}&\mathsf{I}_{2}\\\end\cdots
$$

> 原图：![公式](assets/formula/p0203_f1.png)

$$
i_{E F}=-I_{E S}(e^{q\nu_{B E}/k T}-1)\equiv-i_{F}
$$I 6i?iFr I Key -iBF = (6, + 6D)iFL, 空穴 图8.4 npn双极晶体管中电流通量分量的示意图，其中VBE > 0且VBC = 0。PF与LYF的关系为(8.17b)反之，(8.17~)我们从式(8.17a)注意到，如果8~和SB很小，PF将很大。这当然与式(8.17b)以及我们早先的观察完全一致，即如果8~和8~很小，a~非常接近1。总结，对于晶体管特性的正向部分，我们有iEF = -IES(eql'BE/kT - 1)-iF(8.12')其中(8.18)图8.5示出了一个具有相同端特性的电路模型。该电路中的二极管是理想指数二极管。8.1.3 反向部分 (VBE = 0)在对BJT一般端特性分解的反向部分中，我们有V B E = 0，并寻求iE(0, V B C ) = ~ E R 和

"BE

$$
i_{E F}=-I_{E S}(e^{q\nu_{B E}/k T}-1)\equiv-i_{F}
$$

> 原图：![公式](assets/formula/p0203_f2.png)

FIGURE 8.5 施加 $V_{BE}$ 且 $V_{BC}=0$ 时 npn 双极晶体管端子特性的电路表示。$$
{\mathrm{~a t e~}}}\\ {{\quad i_{C R}=i_{R e}(1+\delta_{C})}
$$~a t e~ $i_{CR}=i_{Re}1+C$$$
\dot{\cdot i_{E R}}=-i_{R e}(1-\dot{\delta}_{B})
$$$i_{ER}=-i_{Re}1-B$

$i_c(0, V_{BC})$、$i_{CR}$。处理方式与正向部分完全相同。我们发现(8.19a)将其写为，我们定义集电极缺陷 $S_c$，为 由式(8.19a)，利用式(8.20a)我们可以写为 $i_{CR} = i_R(1 + \delta_c)$此外，我们发现 $i_{ER} = -i_{Re}(1 - \delta_B)$其中基极缺陷 $S_B$ 与式(8.11)中定义的相同。我们定义反向 alpha $\alpha_R$ 为 利用式(8.21)和(8.22)，为 我们还可以定义反向 beta $\beta_R$ 为(8.19b)(8.20a)(8.20b)(8.21)(8.22)(8.23)(8.24)(8.25a)

可以写为$$
\begin{aligned}&\beta_{R}=\frac{\alpha_{R}}{(1-\alpha_{R})}\\ &\max\{\alpha_{R},\alpha_{R},\alpha_{R},\alpha_{R}\}\\ \end{aligned}
$$

$$
{\mathrm{~a t e~}}}\\ {{\quad i_{C R}=i_{R e}(1+\delta_{C})}
$$

> 原图：![公式](assets/formula/p0204_f1.png)

$$
\dot{\cdot i_{E R}}=-i_{R e}(1-\dot{\delta}_{B})
$$

> 原图：![公式](assets/formula/p0204_f2.png)

$$
\begin{aligned}&\beta_{R}=\frac{\alpha_{R}}{(1-\alpha_{R})}\\ &\max\{\alpha_{R},\alpha_{R},\alpha_{R},\alpha_{R}\}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0205_f1.png)

或利用式(8.24)，得 aR PR = (1 -aR)$$
\begin{aligned}&\beta_{R}=\frac{\alpha_{R}}{(1-\alpha_{R})}\\ &\max\{\alpha_{R},\alpha_{R},\alpha_{R},\alpha_{R}\}\\ \end{aligned}

i_{C}=i_{C F}+i_{C R}
$$i C =i C F +i C R

总结反向部分的端电流，我们有(8.2%)(8.2%)(8.26)(8.27)反向部分的等效电路如图8.6所示。注意在该图中，为方便起见我们定义了一个新电流 i~，我们将其取为 - i C R。8.1.4. 完整解：Ebers-Moll 模型在求解了端口的电流-电压关系之后，首先仅施加 V B E，然后仅施加 V B C，我们现在准备利用叠加来获得当 V B E 和 vBc 同时存在时的端特性。我们只需将电流相加即可得到 i E = i E F f i E R 利用式(8.12)和(8.28)，我们得到 ig(vgg, vBC) = -IES(eql’BE’kT - 1) + aRZcs(eq1’8clkT - 1)(8.29a)类似地，ic = i C F + I‘CR I’BC B 图8.6 当施加 VBC 且 VBE = 0 时 t7pn 双极晶体管端特性的电路表示。

$$
\begin{aligned}&\beta_{R}=\frac{\alpha_{R}}{(1-\alpha_{R})}\\ &\max\{\alpha_{R},\alpha_{R},\alpha_{R},\alpha_{R}\}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0205_f1.png)

$$
i_{C}=i_{C F}+i_{C R}
$$

> 原图：![公式](assets/formula/p0205_f2.png)

$$
\begin{aligned}&(8.26),\mathrm{IS}\quad\cdots\quad\\ &(e^{q\nu_{BE}/kT}-1)-I_{CS}(e^{q\nu_{BC}/kT}-1)\\ \end{aligned}
$$B 图 8.7 npn 双极晶体管 Ebers-Moll 模型方程的电路表示。利用式 (8.13) 和 (8.26)，即 i C ( v B E, V B C ) = aFIES(e q V B E / k T - 1) - ICS(eqVBC/kT - 1)(8.29b) 式 (8.29a) 和 (8.29b) 表示双极结型晶体管的 Ebers-Moll 模型。其电路表示如图 8.7 所示。该电路通常被称为双极晶体管的 Ebers-Moll 模型，当然，该模型也包括了在其推导过程中所作的假设和近似。Ebers-Moll 模型中的四个参数并非全部独立。利用我们之前的表达式，很容易证明 ~ F I E S= ~ R I C S(8.30) 这一点必须成立，这是由互易性所要求的，互易性是可实现系统的一个特性，8.1.5 特性与工作区 现在我们已经获得了 BJT 端特性的表达式，我们应当看看这些特性是什么样的，并考虑它们

![插图](assets/figure/p0206_g1.png)

$$
\begin{aligned}&(8.26),\mathrm{IS}\quad\cdots\quad\\ &(e^{q\nu_{BE}/kT}-1)-I_{CS}(e^{q\nu_{BC}/kT}-1)\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0206_f1.png)

能教给我们如何最好地使用这一器件。BJT 是三端器件。我们通常将其视为一个二端口网络，其中一个端子与输入端口和输出端口共用。例如，我们在推导 Ebers-Moll 模型时就是这样做的；我们取基极作为公共端子，但也可以选择发射极或集电极，尽管后者意义不大。本节我们将考察两种工作模式下的特性，即共基极和共发射极。对于端子变量（即电流和电压），我们同样需要做出选择。我们必须选择哪些变量作为因变量、哪些作为自变量。例如，在 Ebers-Moll 模型中，我们取发射极电流和集电极电流依赖于基极-发射极电压和基极-集电极电压。下面我们将考虑其他可能性。

MICROELECTRONIC DEVICES AND CIRCUITS

a) 共基极工作。在 Ebers-Moll 模型中，基极端子为正向部分和反向部分所共用，因此我们将该模型称为共基极配置，我们将首先考察这一工作模式下的端子特性。先考虑集电极电流。Ebers-Moll 表达式告诉我们，它由两个分量组成：基极-集电极指数二极管电流，以及基极-发射极指数二极管电流的一部分。这两个分量分别作为基极-集电极电压 VBC 的函数、并在几个 vBE 值下绘制于图 8.8a 和 b 中。总集电极电流是这两个分量之和，绘制于图 8.8c 中。该图表示(c)图 8.8 一个 npn BJT 的共基极输出特性：(a) 基极-集电极指数二极管特性；(b) 由基极-发射极二极管电流引起的集电极电流，在选取若干 VBE 值以给出线性增量时的情况

![插图](assets/figure/p0207_g1.png)

$$
\frac{1}{1}+\frac{2}{1}
$$1 1 + 2 1

共基极输出特性，因为基极端对两个电压参数 VBC 和 VBE 是公共的，并且因为集电极端通常被视为输出端，而在这种情况下发射极端被视为输入端。我们在上文指出，图 8.8 中的曲线族是通过改变 VBE 产生的，严格来说这是正确的。然而，考虑通过改变 iE 来产生一个曲线族要合理得多，因为在相当大的范围内 ic 线性依赖于 iE（即，当 VBC < 0 时，ic = -a~i~）。相比之下，iE 以及因此 ic 都指数依赖于 VBE，而指数依赖关系难以处理；处理线性变化要容易得多。因此，诸如 图 8.8~ 中的那些曲线族是以 iE 而非 VBE 作为输入参数给出的。在数学上，我们从 ic(i~, VBC) 的角度来考虑，而不是 ic(VBE, VBC)。共基极输入特性（即，iE 对

$$
\frac{1}{1}+\frac{2}{1}
$$

> 原图：![公式](assets/formula/p0208_f1.png)

s 的 VBE（以 ic 或 VBC 为参数）在形状上与输出特性完全相同。然而，它在数量上有所不同，因为 IES 和 ICS、以及 a~ 和 CYR 在数值上不同。两种特性的示例分别示于图 8.9a 和 b。（注意横轴为 -VBE 和 -VBC。这与图 8.8 不同，是绘制这些曲线更常用的方式。）尽管共基极输入和输出特性看起来相似，但重要的是要认识到，我们通常在每个特性上使用不同的区域来操作 BJT。也就是说，在本 npn 示例中，我们通常在发射极-基极结正向偏置（VBE > 0）下操作，并在基极-集电极结反向偏置（VBC < 0）下操作。因此，我们在输出特性的第一象限（图 8.9b）以及输入特性的第三象限（图 8.9a）中操作。注意，对于输入特性，我们并未将自变量从 VBE 改变

以及 VBC 到 VBE 和 ic。因为我们通常让 BJT 的基极-集电极结反向偏置，所以 ic 非常小，意义也较小。基极-集电极正向偏置 t:'- I/*vCB(0)(b)图 8.9 BJT 共基极特性的输入族和输出族 (a) 输入族；(b) 输出族。（每组特性中的正常工作区由实线曲线表示。）$$
\mathrm{c a s e~t h e~c o l l e c t o}}\\ {i E\approx-\alpha_{R}i_{C}).\mathrm{~F~}}\\ {\mathrm{t o~1~t h a n~}\alpha_{R}\mathrm{~i s~}
$$比 vgc 更重要，这对于计算基极-集电极结耗尽电容很有用。* 无论如何，良好器件的输入特性基本上与输出变量无关，无论是 ic 还是 vgc。总之，要使 BJT 工作在共基极模式下，我们首先通过调整输入电压 V 来建立发射极二极管电流 iE；只要基极-集电极结保持反向偏置，输出电流~E ic 就会基本上匹配该输入电流，而与输出电压 V 无关。在该工作~C 区，输出电流跟随输入电流。注意，我们也可以考虑让该器件工作在发射极-基极结反向偏置、集电极-基极结正向偏置的情况下，此时集电极将用作输入，发射极用作输出（即 i E = - a ~ic）。然而，正如我们将在第 8.1.6 节中看到的，a~ 通常比 aR 更接近 1，因此这种替代偏置配置显然更

$$
\mathrm{c a s e~t h e~c o l l e c t o}}\\ {i E\approx-\alpha_{R}i_{C}).\mathrm{~F~}}\\ {\mathrm{t o~1~t h a n~}\alpha_{R}\mathrm{~i s~}
$$

> 原图：![公式](assets/formula/p0209_f1.png)

ss 颇具吸引力。b) 共发射极工作。BJT 的第二种重要工作模式是共发射极工作，其输出取自集电极-发射极对，输入施加于基极。如果我们使用 Ebers-Moll 表达式来计算共发射极特性，就得到图 8.10 所示的曲线。输入特性族是 ig 作为 V 和 V C E 的函数，而~E 输出特性族是 ic 作为 iB 和 V C E 的函数。施加于基极的电压也可以视为输入控制信号，但输出控制参数的最佳选择是基极电流 ig。之所以如此，是因为当 V C E 为正且大于几十分之一伏时，ic 基本上为,BF ig，而当其为负时，ic 为 -(PR + 1 ) i ~。这些依赖关系如图 8.10 所示。图 8.10b 的输出特性有几个不同的区域。首先，有源区，即输出电流

与ig成正比。正向有源区对应于基极-发射极结正向偏置的工作状态，使得基极电流为正，且集电极-发射极电压为正的零点几伏（此时基极-集电极结为反向偏置）。该区域对应于第一象限，其中ic = @Fig，与VCE无关。反向有源区对应于第三象限中的工作状态，其中ic为-(PR + l)iB，或等价地，i~ = PR~B。在该区域中，集电极-发射极电压为负的零点几伏或更负，且基极-集电极结为正向偏置，因此基极电流再次为正，而发射极-基极为反向偏置。在这两个有源区中，正向有源区是通常使用的区域。正如我们将在第8.1.6节中看到的，BJT通常被设计为在该区域中优化其性能。作为一个有用的经验法则，当pn结正向偏置时，我们通常关心

关于通过它的电流，因为那才是大范围变化的部分（即电压保持在0.6 V的十分之一伏左右范围内）。对于反向偏置的pn结，其两端的电压更受关注，因为通过反向偏置二极管的电流在很大程度上与结电压无关。

I 双极结型晶体管 199 iC t 正向有源 饱和 %y/I

"CE

I I 反向有源 I(a)(b)图8.10 共发射极特性，其中标出了各个工作区：(a) 输入特性族（虚线曲线显示了负值的代表性输入曲线）；(b) 输出特性族。

偏置在正向有源区的BJT的输入特性（见图8.10a）就是基极-发射极二极管的特性，并且基本上与VCE无关，只要VCE大于零点几伏的正值。这对应于基极-集电极结处于反向偏置，或者至少正向偏置不足以导通。（注意，基极-集电极结上的偏置VBC等于基极-发射极电压VBE减去VCE，因此即使是很小的正VCE也足以确保基极-集电极结截止。）

BJT 特性曲线上的另一个重要区域是 i~ 为零或为负的区域（在 npn 器件中）。该区域称为截止区，对应于图 8.10b 中沿水平轴 ic 和 iE 极小的那部分特性曲线。在该区域中，两个结要么处于反向偏置，要么正向偏置不足以使其开启。

最后，BJT 特性曲线上靠近纵轴的区域，其中输出电流不再与 i~ 成正比且与 V C E 无关，称为饱和区。在该区域中，BJT 的两个结均处于正向偏置。它们无需正向偏置到强烈导通的程度，但必须正向偏置到足以使其有所导通（例如，硅器件中为 0.4 V）。

截止区和饱和区通常代表将 BJT 作为开关使用时的极限（我们将在第 15 章研究的应用）。截止的 BJT 在其输出端看起来像一个断开的开关；饱和的 BJT 看起来像一个闭合的开关。另一方面，如果我们想将 BJT 用作线性放大器（第 11 章至第 14 章的主题），则应将其工作在正向有源区。我们很少工作在反向有源区，因为在设计良好的 BJT 中 PR 通常远小于 PF，

表8.1 BJT中两个结的四种可能偏置条件组合及其对应的操作区的列表。发射极-基极结 基极-集电极结 操作区 反向偏置 截止 反向偏置 正向偏置 正向有源 反向偏置 反向偏置 反向有源 正向偏置 正向偏置 饱和 正如我们所强调的，BJT的各种操作区在两个结二极管偏置状态方面有所不同。因此，总结我们讨论的一种方便方法是制作一个小的图表，列出结上正向和反向偏置的所有可能组合，并将每种组合与一个操作区对应起来。这在表8.1中进行了说明。另一种巩固我们对操作区理解的有用方法是，绘制在四个区域中每个区域偏置的BJT中的过剩少数载流子分布图。这样一组图的示例如图8.11所示。除了帮助你可视化

理解器件在四个区域中每个区域发生的情况并培养你的BJT直觉，这些图在我们讨论晶体管能多快从一个工作区域切换到另一个区域时（正如我们将在第16章中所做的那样）也将具有实际意义。过剩电荷分布在从一个工作区域转到另一个区域时变化很大，而构成这些过剩分布的电荷在切换过程中必须被供应或移除。必须供应或移除的电荷量将决定切换发生的快慢。8.1.6 基本晶体管设计 现在我们转向Ebers-Moll模型能教给我们什么关于设计更好晶体管的内容。首先考虑我们在建立该模型时定义的那些缺陷。从它们的名称判断，人们会猜想在设计双极晶体管时，希望保持缺陷8 ~、8,和6~很小。我们现在将看到，我们确实可以构造一个器件来保持

8~ 和 8~ 很小，但我们也会看到，如果我们不坚持把 6~ 做得很小，就能获得更好的器件特性。基极缺陷 8~ [式 (8.11a)] 在 wg 远小于 L ~ B 时会很小，这实际上是我们最初的假设之一。作为这一要求的结果，BJT 被构造成具有窄基区，即 wB 为 0.1 至 1.0 pm。使 wg 变小的一项限制是该层的横向电阻。回想一下，我们忽略了基极电流从侧面流入所引起的任何电压降（见图 8.1）。在基区非常薄的器件中，当基极电流变大时，这一电压降可能不再可以忽略，这会严重限制 BJT 在高电流水平下的工作。对 w g 的另一项限制是我们的假设，即结耗尽宽度及其随

-WE p', n'I I I I I I 1 I I I I I 0 wB(a) 截止

P', n''C X WB t WC 双极结型晶体管 1 P', n'I I I I I 0 wB(6) 正向有源 p', /I1 t. s -WE 0 0 wB WB WB + WC(c) 反向有源(d) 饱和 图 8.11 偏置在 (a) 截止、(b) 正向有源区、(c) 反向有源区和 (d) 饱和状态下的 BJT 中的少数载流子分布。（假设基区中的掺杂水平是发射区中的五分之一，是集电区中的两倍。所有情况下均假设相同的正向偏置水平。）V E B 和 V C B 相对于 wg 可以忽略。w g 的值越小，这一假设就越弱。发射极缺陷 SE [式 (8.7)] 取决于许多参数，但最重要的是发射区和基区的掺杂水平。显然，最好使 NDE 远大于 NAB，因此硅 BJT 被制造成发射区掺杂比基区重得多。器件设计者在影响 SE 的其他因素上灵活性较小。Dh 与 De 之比由材料决定；事实上，

![插图](assets/figure/p0212_g1.png)

在npn中它小于1，这是偏爱npn而非pnp的原因之一。wi与wi之比通常被限制在2至5的范围内，因为制造具有厚W E的器件以及在重掺杂材料中保持Lh较大存在实际困难。集电极缺陷SC［式(8.20b)］是与S E类似的函数。通过使NDC远大于NAB可以将其减小，但这会导致一个问题。BJT通常工作在基极-集电极结反偏的条件下，但耗尽区随反偏而增大，主要向轻掺杂一侧$$
\gamma_{B}=1-\delta_{B}
$$B =1- B$$
\beta_{F}=\frac{\gamma_{E}\gamma_{B}}{1-\gamma_{E}\gamma_{B}}\;.
$$F = E B 1- E B;.

扩展（即，如果NAB < NDC则向基极扩展）。这是非常不期望的，因为它导致有效基区宽度wi对V B C非常敏感。在极端情况下，耗尽区将完全贯穿基极，导致一种称为穿通的状态，实际上是将集电极与发射极短路。为了避免这些问题，必须使NAB远大于NDC。当N u远大于NDC时，8~将很大，因而PR将很小（事实上小于1）。按照这些准则设计的双极晶体管显然具有不对称性和优选的工作方向。也就是说，这种晶体管被设计为在发射极-基极结正偏、基极-集电极结反偏的条件下工作，从而产生大的正向电流增益PF以及不敏感于V B C的集电极电流。这两者对于设计用于线性放大器和其他

$$
\gamma_{B}=1-\delta_{B}
$$

> 原图：![公式](assets/formula/p0213_f2.png)

$$
\beta_{F}=\frac{\gamma_{E}\gamma_{B}}{1-\gamma_{E}\gamma_{B}}\;.
$$

> 原图：![公式](assets/formula/p0213_f3.png)

在模拟电路中，一些器件设计者并不按照我们这里所定义的缺陷来思考；相反，他们使用一组密切相关的参数。例如，我们可以等价地用发射极效率 γ_E 来代替发射极缺陷 δ_E，其定义为在 npn 中从发射极流入基极的电流 i_Fe 与总发射极电流 I_EF 之比：(8.31a)——利用式 (8.6) 可以用 δ_E 将其写为 (8.31b)。显然，如果我们希望发射极缺陷 δ_E 尽可能小，我们也希望发射极效率尽可能接近 1。类似地，一些设计者还定义基区输运因子为从发射极注入基极的少数载流子 i_Ee 中流入集电极的部分 −I_CF：(8.32a)。利用式 (8.8) 我们发现，用 δ_E 表示时，γ_B 为 γ_B = 1 − δ_B (8.32b)。同样明显的是，这是我们希望设计得尽可能接近 1 的因子。当用 γ 表示时

E 和 γ ～，正向 α<sub>F</sub> 呈现出特别简单的形式：α<sub>F</sub> = γ<sub>E</sub>γ<sub>B</sub>(8.33a)而 β<sub>F</sub> 则稍复杂一些：γ<sub>E</sub>γ<sub>B</sub>(8.33b)β<sub>F</sub> = 1 - γ<sub>E</sub>γ<sub>B</sub>

BIPOLAR JUNCTION TRANSISTORS 203

从这两个表达式可以清楚地看出，使 γ<sub>E</sub> 和 γ<sub>B</sub> 尽可能接近于 1 是可取的。例题。考虑一个硅 npn 晶体管，其结构与图 8.2 所示器件类似，具有以下尺寸和特性。发射极、基极和集电极的掺杂——N<sub>DE</sub>、N<sub>AB</sub> 和 N<sub>DC</sub>——分别为 5 × 10<sup>18</sup> cm<sup>-3</sup>、1 × 10<sup>16</sup> cm<sup>-3</sup> 和 1 × 10<sup>15</sup> cm<sup>-3</sup>。发射极、基极和集电极的有效宽度——w<sub>E</sub>、w<sub>B</sub> 和 w<sub>C</sub>——分别为 1 μm、0.25 μm 和 5 μm。电子和空穴扩散系数分别为 40 cm²/s 和 15 cm²/s。基极中的少数载流子寿命为 1 μs。器件处于室温，n<sub>i</sub> = 1 × 10<sup>10</sup> cm<sup>-3</sup>。缺陷 δ<sub>E</sub>、δ<sub>B</sub> 和 δ<sub>C</sub> 是什么；发射极效率和基极输运因子 γ<sub>E</sub> 和 γ<sub>B</sub> 是什么；正向和反向 α，α<sub>F</sub> 和 α<sub>R</sub> 是什么？此外，正向和反向 β，β<sub>F</sub> 和 β<sub>R</sub> 是什么？最后，发射极和集电极饱和电流

ent densities，JES 和 JcS？讨论。我们首先计算缺陷，使用式 (8.7)、(8.11) 和 (8.20b)，发现 SE 为 2 X，SB 为 8 X，6~ 为 0.2。我们发现 YE 为 0.998，Y B 为 0.999992（或者，实际上就是 1，因为它比 Y E 更接近 1）。注意基极缺陷非常小；这是现代窄基极晶体管中非常典型的结果。利用缺陷计算正向和反向 alpha，我们发现 aF 为 0.998，CLR 为 0.83。相应的正向和反向 beta，,BF 和,BR，分别为 500 和 5。正如我们因器件不对称性所预期的那样，反向增益远低于正向增益。还要注意，正向 beta 由发射极缺陷主导，这与极小的基极缺陷一致。最后，我们计算发射极和集电极饱和电流密度，JES 和 J C S，分别为 1.25 X low9 A/cm² 和 1.5 X A/cm²。8.1.7 超越 Ebers-Moll：th 的局限性

模型 我们为双极结型晶体管所给出的模型非常简单。因此，尽管它在描述 BJT 方面做得非常出色，并阐明了 BJT 设计中的许多基本问题，但它确实忽略了许多效应。这些效应在器件的正常正向有源区中并不那么重要，而是在限定给定结构的正常工作区范围方面更为重要。接下来我们将简要考察以下问题：(1) 基区宽度调制，(2) 穿通，(3) 基极-集电极结击穿，(4) 空间电荷层复合，(5) 大注入，(6) 发射极集边效应，(7) 串联电阻，以及 (8) 非均匀掺杂分布。a) 基区宽度调制。在 NAB 大于 NDC 的晶体管中，工作在正向有源区时，基极-集电极结基区侧的耗尽区宽度随 V C B 变化很小（但确实有一些变化），且 HJ 随 I V C B 增大而减小

I. 因此，8~ 和 8~ 也都减小，PF 增大。这导致晶体管输出特性曲线族发散，如图 8.12 所示。[该效应在此

图 8.12 具有严重基区宽度调制或厄利效应的双极晶体管输出特性。如图所示，器件中的厄利效应通常通过将曲线外推到电压轴上的一个公共电压点来表征；该电压 V' 称为器件的厄利电压。图中；可以制造出（例如通过对基极重掺杂）在特性中几乎观察不到基区宽度调制的器件。]b) 穿通。穿通是基区宽度调制的极端情况，此时基极-集电极结空间电荷层一直延伸到发射极，wi 趋近于零。此时集电极电流不受控制地增大，所有晶体管作用丧失。这本身不是破坏性过程，但如果晶体管所在电路未限制电流，器件可能因过大的焦耳（i2R）发热而损坏。c) 基极-集电极结击穿。基极-集电极结 w

![插图](assets/figure/p0215_g1.png)

最终会随着其反向偏置不断增大而击穿。一旦发生这种情况，对集电极电流的所有控制再次丧失，晶体管不再有用。穿通和基极-集电极结击穿在晶体管特性中都表现为在某个临界 v ~ c（或 V C E ）处 ic 出现急剧的、基本上与 iB 无关的增加；图 8.13 显示了一个出现基极-集电极结击穿的器件的特性。这两种过程本身都不具有破坏性，但由此产生的过度器件发热则可能具有破坏性。在大多数器件中，结击穿将是决定晶体管最大电压额定值的因素。因此，在设计具有某一电压额定值的晶体管时，集电极的掺杂被选择为刚好足够低，使结击穿电压超过所期望的额定值。将掺杂水平取得更低只会无谓地增加集电极区的电阻。类似地，

集电极的厚度仅需做得足够大，以容纳最大反向偏置下的耗尽区。再做得更厚又会增加不必要的电阻，而做得更薄则会降低击穿电压。

‘e 4 双极结型晶体管 205

I

vCE 图 8.13 双极结型晶体管的输出特性，示出在大 VCE 9 下的基极-集电极结击穿

d) 空间电荷层复合。在低正向偏置下，发射极-基极结电流可能含有可观的空间电荷层复合电流分量，发射极缺陷将显得比在电流受扩散限制的区域中大得多。因此，在低电流水平下 αF 和 βF 将较小。如果我们将 βF（通过测量 ic 和 i~ 并计算 ic-i~ 得到）作为 ic 的函数作图，典型变化可能如图 8.14 所示（我们将在下一节讨论高电流下 βF 的下降）。另一种常用于观察此效应的图称为 Gummel 图。在 Gummel 图中，集电极和基极电流 ic 和 ig 以对数标度相对于线性标度的基极-发射极电压 V 作图。一个例子~E 如图 8.15 所示，其中虚线直线代表理想的指数行为，实线为测量数据。由于 ic 和 ig 均作图 I I I I I 10⁵ 1 0 -

![插图](assets/figure/p0216_g1.png)

![插图](assets/figure/p0216_g2.png)

$$
\begin{array}{r}{\left[\begin{array}{c}{10^{-1}}\\ {}\\ {10^{-2}}\\ {}\\ {10^{-3}}\\ {}\\ {10^{-4}}\\ {}\\ {10^{-5}}\\ {}\\ {10^{-6}}\\ {}\\ {10^{-7}}\\ \end{array}\right]-}\\ {\left[\begin{array}{c}{}\\ {}\\ {10^{-7}}\\ {}\\ \end{array}\right]-}\\ \end{array}
$$

$$
\begin{array}{r}{\left[\begin{array}{c}{10^{-1}}\\ {}\\ {10^{-2}}\\ {}\\ {10^{-3}}\\ {}\\ {10^{-4}}\\ {}\\ {10^{-5}}\\ {}\\ {10^{-6}}\\ {}\\ {10^{-7}}\\ \end{array}\right]-}\\ {\left[\begin{array}{c}{}\\ {}\\ {10^{-7}}\\ {}\\ \end{array}\right]-}\\ \end{array}
$$

> 原图：![公式](assets/formula/p0217_f1.png)

$$
\begin{array}{r}{\left[\begin{array}{c}{10^{-1}}\\ {}\\ {10^{-2}}\\ {}\\ {10^{-3}}\\ {}\\ {10^{-4}}\\ {}\\ {10^{-5}}\\ {}\\ {10^{-6}}\\ {}\\ {10^{-7}}\\ \end{array}\right]-}\\ {\left[\begin{array}{c}{}\\ {}\\ {10^{-7}}\\ {}\\ \end{array}\right]-}\\ \end{array}
$$

$$
\begin{array}{r}{\left[\begin{array}{c}{10^{-1}}\\ {}\\ {10^{-2}}\\ {}\\ {10^{-3}}\\ {}\\ {10^{-4}}\\ {}\\ {10^{-5}}\\ {}\\ {10^{-6}}\\ {}\\ {10^{-7}}\\ \end{array}\right]-}\\ {\left[\begin{array}{c}{}\\ {}\\ {10^{-7}}\\ {}\\ \end{array}\right]-}\\ \end{array}
$$

> 原图：![公式](assets/formula/p0217_f1.png)

- 1 个数量级160 mV)

图8.15 集电极电流与基极电流对基极-发射极电压的半对数坐标Gummel图。在低电流水平下空间电荷层复合的影响，以及在高电流水平下大注入和串联电阻的影响，清楚地表现为对理想（虚线）曲线的偏离。

在对数坐标下，它们的比值PF与这两条曲线之间的垂直距离成正比。在ic的高值和低值处（等价地，VBE），曲线彼此靠近，显示出与图8.14中相同的PF下降。空间电荷层复合的影响在低VBE处很明显，此时基极电流高于指数模型所预期的值；而在较高VBE值处的偏离则归因于我们将在接下来的小节中讨论的效应。e) 大注入。在高正向偏置下，发射极-基极结电流再次偏离我们的理想扩散限制行为。由于基极是该结中掺杂较轻的一侧，在基极中达到大注入条件，空穴电流首先如此。空穴电流随VEB增加的速度不如电子电流快，发射极缺陷再次增加而PF下降。这与下一节讨论的发射极拥挤效应相结合，

子节，导致图 8.14 和图 8.15 中在高集电极电流下 PF 的下降。它也解释了在高 V B E 下 ic 和 i~ 曲线的弯曲（另见图 7.8）。f) 发射极拥挤。基于上述讨论，似乎为了制造更高电流的晶体管，我们只需制造一个具有更大面积发射极-基极结的器件，但仅仅增加结面积并不能奏效。相反，必须增加的是周长。问题在于，在高电流水平下，由于基极层的电阻，基区中会出现可观的横向电压降。因此，当从外边缘向基区下方移动时，发射极-基极结上的正向偏置量会减小。由于偏置量一开始就很小（即硅晶体管中为 0.6 至 0.7 V），且电流是偏置的指数函数，如果横向电阻电压降超过 0.1 或 0.2 V，发射极-基极结的内部部分甚至不会开启。只有边缘会活跃。这种效应称为发射极拥挤。在高水平下，发射极电流基本上被拥挤到结的外边缘，即周边，因此是结的周长而非总结面积决定了高电流性能

nce。因此，功率晶体管设计为发射极由许多细指状结构组成，每个指状结构足够窄，使得结的任何部分距离较厚的基极接触区都不超过几微米。g) 串联电阻。在 Ebers-Moll 模型中，准中性区中的电阻性电压降被忽略。特别是在高电流水平下，集电极中准中性区的电阻以及基极的薄层电阻都必须考虑在内。我们已经讨论了集电极区的设计以最小化集电极电阻，以及基极电阻在限制晶体管电流中的作用。在 BJT 的大信号建模中我们不再进一步处理这些电阻，但在讨论增量晶体管模型时我们会有更多关于它们的讨论。h) 非均匀掺杂分布。均匀掺杂的发射极和基极区在双极晶体管中很少遇到，而均匀

在Ebers-Moll模型发展过程中所做的NE和NB的假设，并不真正适用于许多实际器件。幸运的是，事实证明，相当准确地考虑非均匀掺杂并“修正”该模型相对简单。在Ebers-Moll表达式中出现乘积NEW;和NEW;的地方，我们分别将它们替换为0- NE(x)dx和这些分别只是发射极层和基极层中每单位面积的总掺杂浓度。非均匀掺杂区域以及我们所指出的Ebers-Moll模型中的许多其他局限性，都已纳入双极晶体管的Gummel-Poon模型，这是在大信号建模中比Ebers-Moll更进一步的复杂化。

8.2 双极$$
\boxed{i_{E}}\boxed{\quad\quad}}}}}}}}
$$i E

结晶体管的电路模型 Ebers-Moll方程描述理想准一维双极结型晶体管的大信号端特性。我们已经看到，它们可以方便地由理想指数二极管和受控电流源组成的电路来表示（即图8.7）。以这种表示作为起点，我们现在想要开发可用于电路分析的模型。8.2.1 大信号模型 Ebers-Moll方程将是我们开发双极结型晶体管大信号电路模型的起点。我们还将超越该模型，并介绍Gummel-Poon模型的基本要素。我们还将向模型添加非线性电荷存储，作为分析BJT对快速时变输入响应的第一步。a) 基于Ebers-Moll的静态模型。图8.7中Ebers-Moll方程的电路表示，我们在此于图8.16~~中重复，是我们用于端特性的基本模型

![插图](assets/figure/p0219_g1.png)

![公式 - - - -](assets/formula/p0219_f1.png)

双极结型晶体管的特性。它特别—— - - E O IEO IC0 - - o c b B(b)图8.16 针对（a）端子电压已知；（b）端子电流已知时使用而配置的npn晶体管Ebers-Moll模型方程的电路表示。

双极结型晶体管 209$$
\begin{aligned}&i_{C}=-\alpha_{F}I_{ES}(e^{q\nu_{EB}/kT}-1)+I_{CS}(e^{q\nu_{CB}/kT}-1)\\ &i_{C}=-\alpha_{F}I_{ES}(e^{q\nu_{EB}/kT}-1)+I_{CS}(e^{q\nu_{CB}/kT}-1)\\ \end{aligned}

\begin{array}{l}\boxed{\quad}\quad\boxed{\quad}\quad\boxed{\quad}\quad\boxed{\quad}\quad\boxed{\quad}\quad\boxed{\quad}\end{array}
$$array l array

当端子电压V EB和V CB已知时有用。然而，如果端子电流iE和ic已知，则使用图8.16b所示的等效电路更为方便。在此图中，受控源取决于端子电流而非二极管电流。稍加代数运算将表明，图8.16a和b中的模型是等效的，如果(8.34a)I C 0 = I C S ( 1 - a F 4(8.34b)对于pnp晶体管，我们只需将电路表示中的二极管反接，即可得到图8.17a和b中的模型。注意，按照惯例，iF和i~的定义以及受控电流源的极性也改变了。pnp晶体管的Ebers-Moll方程变为 i~ = I E S ( e qvEB/kT - 1) - a R I C S ( e q v C B / k T - 1)(8.35a)ic = - a F I E S ( e q v m / k T - 1) + ICS(eqVCB/kT - 1)(8.35b)例题。考虑一个pnp晶体管，其发射极、基极和集电极掺杂水平与前一

$$
\begin{aligned}&i_{C}=-\alpha_{F}I_{ES}(e^{q\nu_{EB}/kT}-1)+I_{CS}(e^{q\nu_{CB}/kT}-1)\\ &i_{C}=-\alpha_{F}I_{ES}(e^{q\nu_{EB}/kT}-1)+I_{CS}(e^{q\nu_{CB}/kT}-1)\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0220_f1.png)

$$
\begin{array}{l}\boxed{\quad}\quad\boxed{\quad}\quad\boxed{\quad}\quad\boxed{\quad}\quad\boxed{\quad}\quad\boxed{\quad}\end{array}
$$

> 原图：![公式](assets/formula/p0220_f2.png)

$$
i_{C}\approx-\alpha_{F}i_{E}}\\ {i_{F}\approx-\alpha_{F}i_{E}.

(1-c}\\ {1-\alpha_{F})\quad[\mathrm{s e e}\quad\mathrm{E q}
$$在所有其他相关方面也相同。该器件中的发射极、基极和集电极缺陷，6 ~、和 6c、6 ~、是什么，正向和反向 alpha 和 beta 又是什么？讨论。我们的计算与之前一样进行，只是电子和空穴扩散系数互换了角色，这一变化降低了增益并增加了缺陷。我们现在计算出 8~ 为 1.3 X lov2，8, 为 2 X，6~ 为 6.7。相应地，'YF 为 0.987，LYR 为 0.13；PF 现在为 76，PR 为 0.15。与 npn 结构相比，pnp 结构特性较差，这是 npn 成为首选双极晶体管类型的主要原因之一。如果我们要处理完全一般的端子电压，完整的 Ebers-Moll 模型是必要的，但我们通常在更受限的区域内工作；在这种情况下，通常可以简化模型。例如，我们经常关注基极-集电极结反偏且发射极-基极结

$$
i_{C}\approx-\alpha_{F}i_{E}}\\ {i_{F}\approx-\alpha_{F}i_{E}.
$$

> 原图：![公式](assets/formula/p0221_f1.png)

![公式 i B = - i E - ic !!B = -(I - a F ) i E](assets/formula/p0221_f2.png)

$$
(1-c}\\ {1-\alpha_{F})\quad[\mathrm{s e e}\quad\mathrm{E q}
$$

> 原图：![公式](assets/formula/p0221_f3.png)

结是正向偏置的。在这种情况下，电流 i R 基本上为 - ICS，并且相对于 i F 和 a~ i F 可以忽略不计。于是 Ebers-Moll 模型电路可以近似为图 8.18~ ~ 所示。对于 PnP，我们有 iE B I E S e q v E B / k T(8.36)和 ic = - a F i E(8.37)将集电极电流与基极电流联系起来也很方便。我们可以将 i B 写为 i B = - i E - ic(8,3 8a)利用式 (8.37)，它变为!!B = -(I - a F ) i E(8.3 8 b)将式 (8.36) 代入此式得到 i B = -( 1 - a F ) I E S eqVEBlkT(8.3 8c)我们将其写为 iB = - I B S e q v E B / k T(8.38d)其中在最后一个方程中我们将 (1 - CYF)IES 定义为 I B S，我们可以进一步写为(8.39a)回顾 PF = a ~ / ( 1 - a ~ )[见式 (8.17b)]，我们看到这可以写为 ic = P F i B(8.39b)式 (8.38) 和 (8.39) 的电路表示如图 8.18b 和 c 所示。所有这些表示都是等价的，并且每一种在某些

情况，

E

C

PFiS

PnP IE S E

9 0

C

PF i~B PFiB IES E C P

E E

PnP nPn(c)图8.18 基于Ebers-Moll模型的双极结型晶体管的近似大信号模型，当基极-集电极结反向偏置且(ZCS I可忽略时有效。右侧的图对应npn晶体管，左侧的图对应pnp晶体管。(a)中的模型是共基极模型，通过将ZCS设为零直接由Ebers-Moll模型导出。(b)中的模型是共发射极模型，仅通过将i C写为P F ~ B[式(8.39b)]而非- a F i E [式(8.37)]，直接由(a)中的模型导出。(c)中的模型将(b)中的模型进一步扩展，将二极管从电路的发射极支路移至基极支路，这要求我们同时将二极管的饱和电流从IES改为IBS [参见式(8.38d)之后的讨论]。211

在对双极晶体管电路进行大信号分析时，往往不必使用完整的指数二极管模型。0.6 V折点模型（图7.12e）通常就足够了。例如，对图8.18~中npn模型的基极-发射极二极管使用该模型，可得到图8.19~所示的晶体管模型。该npn模型被广泛用于大信号双极晶体管电路分析。相应的pnp模型应当显而易见。在大信号分析中，确定截止和饱和的起始点往往很重要。图8.19a的模型有助于处理截止问题（即基极-发射极二极管关断的点），但它没有提供任何关于饱和的信息，饱和即基极-集电极结开始导通的点。解决这一不足的方法是在基极与集电极端子之间向模型添加第二个折点二极管，如图8.19b所示。在正向有源区

![插图](assets/figure/p0223_g1.png)

gion 该二极管开路，不进入模型。然而，当基极-集电极结变为正向偏置时，它最终开始导通。基极-集电极结究竟何时开始导通以及晶体管何时进入饱和，是一个有趣的问题。参考图 8.196，注意硅晶体管的基极-集电极二极管的转折电压取为 0.4 V 而不是 0.6 V。如果你回想我们在第 7.4.1 节末尾附近的讨论，指数二极管中不存在 abrupt 开启电压；相反，选择只是一个程度问题。因此在这种情况下，我们想说一旦二极管开始导通“一点点”，我们就处于饱和，并且晶体管已离开其正向有源区。我们不想等到它被正向偏置 0.6 V 并真正“导通”；相反，我们说 0.4 V 已足够“导通”而值得关注。还要回想，ICS 通常远大于 I E ~，C P C P“BC，ON(0.4 V)图 8

.19 包含断点二极管模型的大信号 npn 晶体管模型：(a) 图 8.18 中模型的等效形式；(b) 经修改以预测饱和起始的模型。（本图中基极电流采用静态工作点记号，以强调这些模型主要用于偏置点分析。所给数值针对硅晶体管。）

双极结型晶体管 213

因此，偏置在 0.4 V 的基极-集电极二极管中的电流很可能与偏置在 0.6 V 的发射极-基极二极管中的电流相当。b) 超越 Ebers-Moll，走向 Gummel-Poon。在前面对简单 Ebers-Moll 模型局限性的讨论中，我们提到还有另一个模型，称为 Gummel-Poon 模型，其中考虑了发射极、基极和集电极区的非均匀掺杂以及空间电荷层复合等效应。尽管推导该模型并非超出我们的能力，但它超出了我们的需要，因此我们不进行推导。然而，我们可以从 Ebers-Moll 模型获得基本的 Gummel-Poon 模型，这值得一做。基本的 Gummel-Poon 模型如图 8.20 所示。它是通过一种允许我们处理非均匀掺杂区的电流流动问题表述而建立的，因此比 Ebers-Moll 模型中所用的方法更具一般性。但与此同时，对于

![插图](assets/figure/p0224_g1.png)

对于发射极、基极和集电极均为均匀掺杂的晶体管，均匀掺杂晶体管的基本Gummel-Poon模型可以很容易地从Ebers-Moll模型获得。该过程如图8.21所示，并在以下若干段落中进行描述。我们首先画出以发射极朝下的Ebers-Moll模型，如图8.21a所示。然后我们在原始受控源上并联添加两对等幅值、方向相反的受控电流源，如图8.21b所示。接下来，我们将这两对受控电流源中每一对最左侧的成员与原始发生器合并。完成这一步后，我们还认识到，由于最右侧的受控源相等且串联连接，因此连接这对发生器中点与电路其余部分的链路中必定没有电流流过。因此，可以断开该链路而不影响

E E(4(C)图8.21 Ebers-Moll模型向基本Gummel-Poon模型的变换：(a) 以发射极朝下、基极端子朝左画出的Ebers-Moll模型；(b) 添加到电路中的并联电流源对；(c) 将并联和串联的电流源对合并以重新简化电路；(6) 重新定义二极管和受控电流源以完成变换。

![插图](assets/figure/p0225_g1.png)

![插图](assets/figure/p0225_g2.png)

双极结型晶体管 215

b 1- R I C S e q B C /k T -1 =- R I C S e q B C /k T -1，我们立即看到 a ~i s~ F / 1- F，我们看到 t i; F;; a n d;b; i s; - R / 1- R，这正是 - R。其余 R,8,21d$$
\begin{aligned}&I_{F}i_{F}^{\prime}-\beta_{R}i_{R}^{\prime}=I_{S}(e^{q\nu_{BE}/kT}-1)-I_{S}(e^{q\nu_{BC}/kT}-1)\\&\quad sum simplifies to\quad\\ &\quad\beta_{F}i_{F}^{\prime}-\beta_{R}i_{R}^{\prime}=I_{S}(e^{q\nu_{BE}/kT}-1)-I_{S}(e^{q\nu_{BC}/kT}-1)\\&\quad sum simplifies to\quad\\ &\quad\beta_{F}i_{F}^{\prime}-\beta_{R}i_{R}^{\prime}=I_{S}(e^{q\nu_{BE}/kT}-e^{q\nu_{BC}/kT})\\ \end{aligned}
$$对齐 I F i F - R i R =I S e q BE /kT -1 -I S e q BC /kT -1 求和简化为 F i F - R i R =I S e q BE /kT -1 -I S e q BC /kT -1 求和简化为 F i F - R i R =I S e q BE /kT -e q BC /kT 对齐

$$
b(1-\overset{\cdot}{\alpha}_{R})I_{C S}(e^{q\nu_{B C}/k T}-1)=-\alpha_{R}I_{C S}(e^{q\nu_{B C}/k T}-1),we see immediately thata{\mathrm{~i s~}}\alpha_{F}/(1-\alpha_{F}),which we see\mathsf{t i}\;\beta_{F};\;\mathsf{a n d}\;b\;\mathsf{i s}\;\mathsf{-}\alpha_{R}/(1-\alpha_{R}),which is just-\beta_{R}.This rest\alpha_{R},8,21d
$$

> 原图：![公式](assets/formula/p0226_f1.png)

$$
\begin{aligned}&I_{F}i_{F}^{\prime}-\beta_{R}i_{R}^{\prime}=I_{S}(e^{q\nu_{BE}/kT}-1)-I_{S}(e^{q\nu_{BC}/kT}-1)\\&\quad sum simplifies to\quad\\ &\quad\beta_{F}i_{F}^{\prime}-\beta_{R}i_{R}^{\prime}=I_{S}(e^{q\nu_{BE}/kT}-1)-I_{S}(e^{q\nu_{BC}/kT}-1)\\&\quad sum simplifies to\quad\\ &\quad\beta_{F}i_{F}^{\prime}-\beta_{R}i_{R}^{\prime}=I_{S}(e^{q\nu_{BE}/kT}-e^{q\nu_{BC}/kT})\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0226_f2.png)

电路的性能。然而，断开这一联系确实简化了电路，因为最右侧的两个发生器完全相同且串联连接，现在显然可以合并为一个源。所得电路如图8.21~所示。下一步是注意到与二极管并联的受控电流源各自仅取决于其配对二极管中的电流，因此它们可以与二极管合并，而每个组合又可以再次建模为另一个理想指数二极管。基极与发射极之间二极管的饱和电流为(1 - c y ~ ) Z ~ s；基极与集电极之间二极管的饱和电流为(1 - a~)Z,-s。这如图8.21d所示。当我们将电流源和二极管合并以简化电路时，必须认识到另一个受控电流源（即集电极与发射极之间的那个）取决于原始二极管中的电流。如果那些二极管消失，w

我们必须根据某个仍能清晰辨识的电流或以端电压来重新计算电流源的依赖关系。为此并继续推进，我们接下来定义两个电流，ib 和 ik，如图 8.2ld 所示。集电极与发射极之间的电流源此时显然将同时依赖于 ib 和 ik；它可以写成 ai;, + bik。要看出 a 和 b 是什么，参考图 8.21c，从中可以清楚地看出 ai; 必定是 a F i F，而 bik 必定是 - C Y R ~ R。将 ik、i ik 和 iR 用 VBE、V B C,~, 以及二极管参数表示，我们有 a(1 - a F ) I E S ( e q V B E / k T - 1) = a F I E S ( e q v B E / k T - 1)(8.40)和 b(1 - aR)IfJ(eqVBc/kT - 1) = -aipIC’(eqvBc’kT - 1)(8.41)由此我们立即看出 a 是 a ~ / ( 1 我们从式 - a ~ ), 8.17b 看出这正好是,BF；这正好是 -PR。这一结果同样，而 b 是 - a ~ / ( 1 - a ~ ), 如图 8.21d 所示。我们采取的最终步骤是定义一个新的饱和电流 I s，由下式给出

E CYF IES = CYR ICS(8.42)并且注意到，就 1s 而言，基极与发射极之间以及基极与集电极之间的新二极管的饱和电流分别为 I s / P F 和 I S / @ R，我们于是可以将受控电流源 P F i k - P R i k 写为如下形式：PFik - P R i k = Is(e (IVBEIkT - 1) - Is(e4VBC/kT - 1)(8.43a)其进而简化为 P F i b - PRik = IS(eql’BE/kT - eqvBC/kT)(8.43b)这一定义的 Zs 以及这些二极管饱和电流和受控电流源的表达式，给出了图 8.20 中的基本 Gummel-Poon 模型。我们现在可以利用先前关于 IES、a ~、6 ~ 和 85 以器件尺寸和其他参数表示的表达式，即分别为式 (8,12)、(8.14)、(8,7) 和 (8 I 1 l)，来得到 Is 的类似方程。我们可以写出$$
\begin{aligned}&\texttt{ICROELBCTRONIC DEVICES AND clRC0ITs}\\ &\quad\\ &\quad I_{S}=q A n_{i}^{2}\frac{D_{e}}{N_{AB}w_{B}^{*}}(1-\delta_{B})=q A n_{i}^{2}\frac{D_{e}}{N_{AB}w_{B}^{*}}\left[1-\frac{\left(w_{B}^{*}\right)}{2L_{e}^{2}}\right]\\ \end{aligned}
$$ ICROELBCTRONIC DEVICES AND clRC0ITs I S =q A n i 2 D e N AB w B * 1- B =q A n i 2 D e N AB w B * 1- w B * 2L e 2

$$
\begin{aligned}&\texttt{ICROELBCTRONIC DEVICES AND clRC0ITs}\\ &\quad\\ &\quad I_{S}=q A n_{i}^{2}\frac{D_{e}}{N_{AB}w_{B}^{*}}(1-\delta_{B})=q A n_{i}^{2}\frac{D_{e}}{N_{AB}w_{B}^{*}}\left[1-\frac{\left(w_{B}^{*}\right)}{2L_{e}^{2}}\right]\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0227_f1.png)

$$
\begin{aligned}&\texttt{ICROELBCTRONIC DEVICES AND clRC0ITs}\\ &\quad\\ &\quad I_{S}=q A n_{i}^{2}\frac{D_{e}}{N_{AB}w_{B}^{*}}(1-\delta_{B})=q A n_{i}^{2}\frac{D_{e}}{N_{AB}w_{B}^{*}}\left[1-\frac{\left(w_{B}^{*}\right)}{2L_{e}^{2}}\right]\\ \end{aligned}
$$

$$
\begin{aligned}&\texttt{ICROELBCTRONIC DEVICES AND clRC0ITs}\\ &\quad\\ &\quad I_{S}=q A n_{i}^{2}\frac{D_{e}}{N_{AB}w_{B}^{*}}(1-\delta_{B})=q A n_{i}^{2}\frac{D_{e}}{N_{AB}w_{B}^{*}}\left[1-\frac{\left(w_{B}^{*}\right)}{2L_{e}^{2}}\right]\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0227_f1.png)

继续之前，请看式(8.43a)，并考虑它依据你所了解的双极晶体管物理是否合理：最靠近发射极的基极边缘处的过剩电子浓度正比于( e q Y B E I k T - l)，而集电极边缘处的过剩电子浓度正比于(eq”BclkT - 1)。因此，从发射极到集电极穿过基极的少数载流子扩散电流应正比于二者之差，这正是式(8.43a)所表述的。稍加思考还会使你看出，比例因子应为 qAnTD,/Nmwg 乘以(1 - a,)，后者是在发射极处注入并成功穿过基极的少数载流子所占的比例。当然，这正是式(8.44)所表述的。为双极结型晶体管的端特性模型添加“非理想”效应的努力通常从基本的Gummel-Poon模型开始。我们前面提到过，非均匀掺杂在变

器件的非均匀区域可以通过将 Ebers-Moll 模型中出现若干处的掺杂浓度/层宽乘积替换为该层上掺杂分布的积分来纳入。一个明显的例子是 方程 (8.44) 中 1s 的表达式。空间电荷层复合的影响很容易通过分别在基极与发射极之间以及基极与集电极之间添加两个 n = 2 的指数二极管来纳入，正如我们在 Sec. 7.4.lb 中对二极管所做的那样。高电平注入效应可以像我们在 Sec. 7.4.lb 中对二极管所做的那样添加到模型中，但更常见的是我们通过扩展 PF 的模型以包含对集电极电流的依赖来处理它们，因为高电平注入的主要影响无论如何都在于 PF。我们以一种经验性的方式说 PF 按(8.45)变化，其中 PFO 是零（即低）电流正向 beta，IKF 是 PF 降至其低电流值一半时的电流水平。对反向 beta 使用类似的模型

双极结型晶体管 217

B W t

iE - E 图 8.22 包含用于考虑空间电荷层复合和串联引线电阻的元件的 BJT 模型。最后，基区宽度调制，或称厄利效应*，通常通过 Is 随 wi 的变化来考虑[见式(8.44)]。wi 对 VBC 和 VBE 的依赖关系，如你所知，在数学上很复杂，但经验表明，通过以下相对简单的表达式可以获得对器件特性的有用拟合：(8.46)其中 VA 称为厄利电压，V, 称为反向厄利电压，或者，信不信由你，称为晚电压，VL 考虑了反向工作模式下的厄利效应。式(8.46)用于 wi 出现在式(8.44)中 Is 的第一个因子的地方，但在 SB 中 (wi)* 出现的地方，其随电压的变化被忽略。c) 带电荷存储的动态模型。为了将我们的双极晶体管模型扩展到动态情况，可能需要考虑存储在

早期电压以 James Early 博士命名，他首次解释了基区宽度调制。晚期电压则是由某个和那些给你带来电导单位“姆欧”和电容倒数单位“达拉夫”的人具有相同幽默感的人命名的。$$
-\frac{C}{\int\limits_{\alpha}^{\beta}i_{C}}
$$- C i C

器件，正如我们在第 7.4 节中对 pn 二极管所做的那样。在 BJT 中，最重要的电荷存储是与 pn 结相关的那些电荷存储。它们可以通过在 Ebers-Moll 和/或 Gummel-Poon 模型中表示两个结的二极管上并联非线性电容器来建模。为了说明起见，这在图 8.23 中针对图 8.22 的 BJT 模型进行了处理。8.2.2 静态小信号线性模型 我们建立双极结型晶体管小信号线性模型的主要动机是，如果我们能够找到端变量之间的线性关系，那么这些器件在诸如音频放大器等线性电路中就有许多可能的应用。此外，非线性方程也确实难以解析处理，而我们拥有大量线性电路分析技术，一旦有了线性模型就可以使用这些技术。这也是一个重要的考虑因素。a) 共发射极模型。W

![插图](assets/figure/p0229_g1.png)

$$
-\frac{C}{\int\limits_{\alpha}^{\beta}i_{C}}
$$

> 原图：![公式](assets/formula/p0229_f1.png)

我们以相当一般的方式进行，即在静态工作点附近对晶体管端子特性进行线性展开。对我们最有用的模型是发射极端对输入和输出电路共用的模型，因此我们选择 VBC C - p ic E 图8.23 由8.22中的BJT模型修改而来的BJT模型，并添加两个非线性电容器，以考虑与发射极-基极和基极-集电极p-n结相关的非线性电荷存储。

双极结型晶体管 219$$
\begin{aligned}&\dot{\hat{i}}=\left.\hat{i}+\partial i_{CE}\right|_{\hat{i}}=\left.\hat{\partial\nu_{BE}}\right.\\ &\left.\quad+\left.\frac{\partial i_{B}}{\partial\nu_{CE}}\right|_{\hat{Q}}\left(\nu_{CE}-V_{CE}\right)\right.\\ &\\ &\left.\quad\right|_{\hat{i}}\\ &\\ &\left.\quad\right|_{\hat{i}}=\left.i_{C}(V_{BE},V_{CE})+\left.\frac{\partial i_{C}}{\partial\nu_{BE}}\right|_{\hat{Q}}\right.\\ &\\ &\left.\quad+\left.\frac{\partial i_{C}}{\partial\nu_{CE}}\right|_{\hat{Q}}\left(\nu_{CE}-V_{CE}\right)\right.\\ \end{aligned}
$$

$$
\begin{aligned}&\dot{\hat{i}}=\left.\hat{i}+\partial i_{CE}\right|_{\hat{i}}=\left.\hat{\partial\nu_{BE}}\right.\\ &\left.\quad+\left.\frac{\partial i_{B}}{\partial\nu_{CE}}\right|_{\hat{Q}}\left(\nu_{CE}-V_{CE}\right)\right.\\ &\\ &\left.\quad\right|_{\hat{i}}\\ &\\ &\left.\quad\right|_{\hat{i}}=\left.i_{C}(V_{BE},V_{CE})+\left.\frac{\partial i_{C}}{\partial\nu_{BE}}\right|_{\hat{Q}}\right.\\ &\\ &\left.\quad+\left.\frac{\partial i_{C}}{\partial\nu_{CE}}\right|_{\hat{Q}}\left(\nu_{CE}-V_{CE}\right)\right.\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0230_f1.png)

$$
\begin{aligned}{\left.\frac{\partial\nu_{C}}{\partial\nu_{B E}}\right|_{\mathcal{Q}}=}\\ {\left.\frac{\partial i_{C}}{\partial\nu_{C E}}\right|_{\mathcal{Q}}=}\\ \end{aligned}
$$电压为 VBE 和 VCE，我们的电流为 i B ( V B E, V C E ) 和 i C ( V B E, V C E )。我们稍后将讨论其他变量选择。假设我们的静态工作点 Q 为 (VBE, VCE)，因此 i~ 和 ic 的展开为 以及 + a/( V C E - VCE) + 高阶项(8.47a)dVCE Q + */( V C E - VCE) + 高阶项(8.47b)dvCE Q 认识到 i B ( V B E, VCE) 为 Z B；i c ( V B E, VCE) 为 I C；(VBE - VBE) 为 V b e；(VCE - VCE) 为 V c e；(- I B ) 为 i b；以及 ( i c - I C ) 为 i,；并假设 V b e i~和 V,e 足够小以至于我们可以忽略高阶项，我们有(8.48a)和(8.48b)偏导数具有电导的单位，并被赋予以下名称：= g,, 输入电导(8.49)1 = g r, 反向跨导~ V B E Q(8.50)1 dVCE Q ss gm, 正向跨导(8.51)d'c/~ V B E Q go, 输出电导(8.52)dVCE Q 使用 g, 和 g m 分别表示输入电导和正向跨导，而不是 gi

$$
\begin{aligned}{\left.\frac{\partial\nu_{C}}{\partial\nu_{B E}}\right|_{\mathcal{Q}}=}\\ {\left.\frac{\partial i_{C}}{\partial\nu_{C E}}\right|_{\mathcal{Q}}=}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0230_f2.png)

$$
g_{\pi}=\frac{g_{m}}{\beta_{F}}
$$g = g m F

Q 处于晶体管特性的正向有源区。在这种情况下，大信号模型本质上简化为图 8.18b 所示。我们立即看到端子电流不依赖于 V C E，因此 g r 和 go 都恒为零。接下来转向 g，我们可以使用式 (8.38) 和 (8.39) 得到(8.5 3 a)，这可方便地写为(8.5 3b)。类似地我们发现 g 由(8 S4a)给出。我们可以将其写为 q l B / k T，但事实证明，一种更实用且更通用的写法是用 gm 表示。将这个最后的方程与我们为 gm 得到的第一个表达式比较，我们发现 g 和 g m 的关系为 g m g, = -(8.54b)P F。在本文中，我们将分别使用式 (8.53) 和 (8.54b) 来评估 gm 和 g。事实证明，在 p 随集电极电流变化的情况下，只要将 PF 替换为 pf E dic/diBlg，式 (8.54b) 就是 g 的有效表达式。这个问题在附录 E A l 中进一步讨论。

$$
g_{\pi}=\frac{g_{m}}{\beta_{F}}
$$

> 原图：![公式](assets/formula/p0231_f1.png)

图 8.24a 给出了我们为双极结型晶体管建立的小信号线性模型所对应的线性电路。该模型对 npn 和 pnp 晶体管均适用。你应当花些时间说服自己相信这一事实。例题。考虑一个 npn 双极晶体管，其正向 beta / 3 ~为 150，IC 为 1 mA。在该偏置点下，该器件的 g m 和 g, 分别是多少？假设在室温下工作。讨论。利用式 (8.53) 和 (8.54b)，我们求得跨导 g m 为 40 mS，输入电导 g, 为 0.267 mS。在处理器件输入端时，我们常常以电阻来思考；将 g, 取倒数，我们看到对应的输入电阻 r, 为 3.75 kCL。注意，如果 / 3 ~更大，则 r, 会更大（g, 更小）；而如果 PF 更小，则 r, 会更小（g, 更大）。假设 ICQ 保持不变，则 g,,l 的值不随 P F 变化 I 我们可以通过改变 depe 来稍微修改我们的模型

将依赖于 V b e（r, 两端的电压）的受控电流源改为依赖于 i b（流过 r, 的电流）的受控电流源。因为 i o 为 g,vbe，而 g, 为 g m / P，所以受控电流源 g m v b e 的大小也为 p i b；因此该模型可重绘为

BIPOLAR JUNCTION TRANSISTORS 221

e(c) 图 8.24 共发射极连接中双极晶体管的静态小信号线性等效电路：(a) g,(跨导)模型；(b) pf (电流增益)模型；(c) 具有零基极电阻的 /?-模型。等价地如图 8.24b 所示。如果 g, 很大，即如果 r, (E l/gT) 很小，这是一种特别有用的配置，而这种情况经常出现，因为通过对电路工作的一级粗略近似，通常可以通过令 r, = 0 来获得。该模型如图 8.24~ 所示。b) 共基极模型。有时双极晶体管连接为使其基极端子为输入和输出所共用。为了对这种所谓的共基极连接建模，方便的是选择 V e b 和 v,b 作为自变量，并选择 i, 和 i, 作为因变量。我们可以继续

$$
i_{c}=\alpha_{f}i_{e}+
$$i c = f i e +$$
r=\frac{\beta_{f}}{(\beta_{f}+1)}
$$r= f f +1

正如我们对共发射极模型所做的那样，取两个电流依赖于两个电压，但为了稍有变化，让我们首先写出 i e ( v e b, v c b ) 和 ic(ie, V c b )。我们选择使 i 依赖于 i e，而不是依赖于 v e b，因为我们基于器件的物理原理期望 i 与 i e 之间呈线性关系。由于 Z'e 是 v e b 和 VcD 的函数，当然也可以通过将 i e ( V e b, v c b ) 代入 ic(ie, VcD) 来将 ic 写为 veb 和 vcb 的函数。换一种方式陈述这些观察结果，我们在如何选择变量方面具有一定的数学灵活性；从物理上讲，某些选择比其他选择更有意义。你可能会问，在推导小信号共发射极电路时，我们为什么没有利用我们对器件物理的知识，最初就将 ic 写为依赖于 ij 和 V c e，而不是 VDe 和 v,,,，并直接得到图 8.246 的模型。严格基于静态建模，这是一个有效的批评

$$
i_{c}=\alpha_{f}i_{e}+
$$

> 原图：![公式](assets/formula/p0233_f1.png)

$$
r=\frac{\beta_{f}}{(\beta_{f}+1)}
$$

> 原图：![公式](assets/formula/p0233_f2.png)

ism。然而，我们将在下一节讨论动态模型时看到，我们最初的选择——它导致了图 8.24a 的模型——在某些情况下更优。我们还将在后面章节讨论其他类型的晶体管时看到，让输出端的受控电流源取决于输入电压而非输入电流，对这类三端类晶体管器件更为通用。回到获得共基极模型的问题，我们写出 i e = g e v e b + g r b v c b(8 55)和 i c = af i e + g o b v c b(8.56)其中我们有(8.57)(8.58)(8.59)(8.60)下标 b 被加上以将这些量中的一些与共发射极参数区分开。参考我们的大信号共基极模型，图 8.18a，我们看到 g r b 和 g o b 必须为零，且 af = a ~。基于这同一个基于 Ebers-Moll 的模型，小信号发射极电阻 g e 为 qllEl/kT。一个更通用的表达式，即使当 p 随 I E 变化时也有用，ca

可以通过处理图 8.24 中的共发射极模型来获得。这样做，我们发现可以用 g m 和 pf 来表示 a f 和 g e，即= (pf + 1)Pf(8.61)和(8.62)

双极结型晶体管

我们将使用这些表达式来计算 at 和 g,。这个共基极小信号模型如图 8.25a 所示。如果我们使用 ~ C ( V E B, V C B ) 而不是 i C ( i E, V C B )，我们将获得图 8.25b 的模型，其中 g,, 与共发射极模型中的相同。c) 寄生元件。我们已建立的小信号模型在大多数低频应用中令人满意，但在某些情况下，有必要包括我们迄今所忽略的小效应。我们将考虑两种这样的“寄生”元件：输出电导 go 和基极串联电阻 r x。在 Ebers-Moll 模型中，输出电导 go 为零，但在第 8.1.7 节中我们看到，Early 效应，或基区宽度调制，导致输出特性中有限的斜率。也就是说，dic/dvcs（即 go）并非恒等于零。在这种情况下，Early 电压是一个重要的器件参数，因为它使我们能够计算增量

output conductance go at any 偏置 point in the forward active region. This is illustrated in Fig. 8.26. Assuming that VA is much greater than VCE, we can approximate the slope of the characteristics (i.e., go) for a given quiescent output current IC as(8.63)e7 + rc b(b)FIGURE 8.25 Common-base static small-signal linear equivalent circuits for a 双极 transistor: (a) af model; (b) g,, model.

'CE vCE FIGURE 8.26 Output characteristics of an npn BJT illustrating the relationship between the Early voltage &, the quiescent 集电极 current IC, and the incremental output conductance go.

在精心设计的晶体管中，go 会非常小，通常可以近似为零。然而，在性能取决于 go 是否为零的情形下，必须考虑到它虽小但并非恰好为零这一事实。在概念上，通常更容易从 l/go 的角度来思考，我们将其定义为输出电阻 y o。ro 的典型值为 lo5 至 lo6 0。当晶体管所在的电路中有 lo4 SZ 或更小的电阻与 y o 并联时，则 ro 可以忽略。然而，如果有与 ro 相当或更大数量的电阻与其并联，则必须将 ro 包括在内。我们还在 Ebers-Moll 模型中假设基极电流从基极接触无阻碍地流入。然而，回顾图 8.1，我们看到该接触常常远在器件的一侧。此外，基极本身相当薄且仅适度掺杂。因此，基极中横向电流的流动存在一些电阻，并且 somet

![插图](assets/figure/p0235_g1.png)

乘以该电阻，我们将其称为寄生基极电阻 r x，就变得重要了。典型的 rx 值为 25 至 50 Ω。现在的问题是，还有哪些其他电阻与 r x 串联。在共发射极配置中，这个其他电阻是 rT。通常，该电阻约为 10^3 Ω，而 rx 小到可忽略不计。然而，在共基极配置中，rx 与 re（= 1/ge）串联出现，而 re 比 rT 小得多（大约相差 β 倍）。因此，在共基极应用中，rx 可能是一个重要因素。包含 go 和 rx 的低频共发射极小信号等效电路如图 8.27 所示。8.2.3 动态小信号晶体管模型按照我们在 pn 结中采用的相同逻辑，我们将通过添加适当的结电容，将静态小信号晶体管模型扩展到高频时变信号。双极晶体管中有两个 pn 结，发射极-基极结和基

集电极结。

双极结型晶体管 225

e 图 8.27 共发射极小信号等效电路，包括寄生基极电阻 rx 和输出电导 go。

在正向有源区，基极-集电极结为反向偏置，因此与该结相关的扩散电容可忽略不计。因此，基极-集电极电容仅为耗尽电容。按照惯例，我们将该电容器标记为 Cμ。发射极-基极结为正向偏置，发射极-基极结电压决定了注入基区的过剩载流子数量，因此在该结处同时存在扩散电容和耗尽电容。这两个电容之和构成发射极-基极电容，我们将其标记为 Cπ。Cπ 和 Cμ 与 gπ 和 go 一样，取决于静态工作点。它们中的耗尽电容贡献取决于相关的结电压。Cπ 的扩散电容分量最方便用静态集电极电流 IC 来表示。参考式 (7.44')，我们发现它可以写为(8.64)，其中我们假设 βF 很大，因此 IC = IE，并且过剩 2 min 可忽略不计

![插图](assets/figure/p0236_g1.png)

或少数载流子注入到发射极。将 (w;) /2D,i,,~ 定义为基区渡越时间 76，并认识到 q)Ic I/kT 即为 g m，我们可以将该贡献写为 C, 的 Ceb,df = g m r b(8.65)。注意，C, 的扩散电容贡献随 I C 增大而增大，而 I C 又随 VBE 指数增大，而耗尽电容仅略微增大。此外，扩散电容不依赖于二极管面积，而耗尽电容与该面积成正比。因此，在高电流水平下，C, 将由 Ceb,df 主导，并且在更小的器件中会更早占据主导。正如我们将在第 14 章看到的，出于这一原因，当高速工作很重要时，使晶体管在高电流密度下工作是有利的。

将 C, 和 C, 加到共发射极模型中，我们得到图 8.2 8 ~ 所示的电路。这个特定模型称为 hybrid-rr 模型。正如我们将在第 14 章看到的，电容器 C, 处于关键位置。它在输入和输出之间形成桥接，将部分输出信号耦合或反馈到输入。这种反馈既可能产生好的影响，也可能产生坏的影响，但在这种情况下，它主要倾向于成为一种不期望的耦合。还要注意，现在就很清楚，为什么我们在集电极中使用一个取决于 r, 两端电压而不是取决于基极电流的电流源。基极电流现在包括流入两个电容器 C, 和 C, 的电流，但只有通过 r, 的电流才会出现在集电极。正如我们将看到的，在实践中跟踪 v,, 即 r T 两端的电压，比计算通过它的电流要方便得多。在共基极配置中，加入 C, 和 C, 得到图 8 中的电路

![插图](assets/figure/p0237_g1.png)

.28b. 注意，在这种情况下，输出与输入之间没有反馈。与共发射极模型一样，由于发射极电流现在包含流入 C 的电流，最方便的是使用这样一种模型版本，其中受控电流源是 re 两端电压的函数，而不是通过它的电流的函数。最后，我们应当提醒自己，我们仍在对比极晶体管使用准静态模型，并且是以相当临时的方式在其中加入了结电容。严格来说，我们仍然需要证明我们的假设 b(b)图 8.28 高频小信号晶体管模型：(a) 共发射极模型，或称混合π模型；(b) 共基极模型。

双极结型晶体管 227$$
\begin{array}{r l}&{\mathrm{w h e r e~\mathit{f}~i s~o}}\\ &{(1-f).}\\ &{\mathrm{~\mathit{Y o u~s l}~}}\end{array}

\begin{array}{r}{0;\mathrm{~a n d~t h a t~i f~}x_{l}\mathrm{~f a l l s~w_l~}}\\ {w_{B}^{-}\leq x_{l}\leq w_{B}^{+}),\mathrm{~t h e n~}f}\\ {\mathrm{~i n~}\mathrm{~t h e~e m i t t e r~r e g i o n~(i.e.}}\\ {(-w_{E}-x_{l})/(-w_{E}-0^{-});}\\ {x_{l}\leq(w_{B}+w_{G})],\mathrm{~t h e n~}f}\end{array}
$$

$$
\begin{array}{r l}&{\mathrm{w h e r e~\mathit{f}~i s~o}}\\ &{(1-f).}\\ &{\mathrm{~\mathit{Y o u~s l}~}}\end{array}
$$

> 原图：![公式](assets/formula/p0238_f1.png)

$$
\begin{array}{r}{0;\mathrm{~a n d~t h a t~i f~}x_{l}\mathrm{~f a l l s~w_l~}}\\ {w_{B}^{-}\leq x_{l}\leq w_{B}^{+}),\mathrm{~t h e n~}f}\\ {\mathrm{~i n~}\mathrm{~t h e~e m i t t e r~r e g i o n~(i.e.}}\\ {(-w_{E}-x_{l})/(-w_{E}-0^{-});}\\ {x_{l}\leq(w_{B}+w_{G})],\mathrm{~t h e n~}f}\end{array}
$$

> 原图：![公式](assets/formula/p0238_f2.png)

这是一种有效的方法（即，本征双极晶体管物理的准静态描述仍然有效）。我们将在第 14 章回到这个问题，并在我们首先讨论低频电路分析并考察电路性能的高频极限之后，证明我们的建模确实是合理的。8.3 光电晶体管 在第 7 章中我们看到，当用光照射 p-n 二极管时，会发生有趣且有用的事情。当用光照射双极晶体管时，也会发生有趣且有用的事情。为响应光而设计的双极晶体管称为光电晶体管。本节我们将讨论它们如何工作以及如何构造。为了对光照对偏置双极晶体管的影响进行建模，我们将再次使用叠加。我们已经有一个模型，即 Ebers-Moll 模型，用于由外部施加电压激励的双极晶体管，因此我们接下来将建立一个由光激励的双极晶体管的模型。该模型

$$
i_{C}=A q M g
$$

> 原图：![公式](assets/formula/p0238_f3.png)

我们寻求一个同时受到外加电压和光照偏离平衡的晶体管，可以通过结合这两个模型来得到。考虑图8.29~所示的一维npn晶体管。假设晶体管的端子短接，使得结电压Y、O~和Y C B为零。进一步假设该晶体管受到光照，在x = X I处的平面上均匀产生每cm²·s的M个空穴-电子对。如果x1位于0'和wi之间的基区，则过剩少数载流子浓度分布如图8.29b所示，少数载流子电流密度如图8.29~所示。如果器件的横截面积为A，则发射极电流为AqMf，集电极电流为AqMg，其中f介于0和1之间，由(wg - xl)/(wi - 0')给出，而g为(1 - f)。你应该能够说服自己，如果X I落在发射极-基极结耗尽区内（即，如果0-

若 x1 落在基极-集电极结耗尽区内（即，- wg ≤ x1 ≤ w；），则 f 为 1 且 g 为 0；而若 x1 落在基极-集电极结耗尽区内（即，- wg ≤ x1 ≤ w；），则 f 为 0 且 g 为 1。此外，若光照落在发射极区内（即，若 -WE ≤ x1 ≤ 0-），则 g 等于 0，而 f 为 (-WE - x1)/(-w~ - 0-)；而若光落在集电极内［即，若 wg + x1 ≤ (wg + we)］，则 f 为 0，而 g 为 (WC + wg - x1)/(WC + wg - w，')。总之，当空间脉冲光照在 x1 处平面上均匀产生 qM 对/cm²·s 时，短路发射极电流和集电极电流分别为 iE = AqMf(8.66) 和 ic = AqMg(8.67)

I

Light

p’，12‘

I I I t X -WE 0(d 图 8.29(a) 短路的一维 npn 双极晶体管，用光照射，在 x = x1 处平面上均匀产生 M 空穴-电子对/cm²·s；(b) 假设 x1 位于基极区时的过剩少数载流子分布；(c) 相应的少数载流子电流分布。

双极结型晶体管 229

![插图](assets/figure/p0239_g1.png)

$$
\begin{array}{r l r}&{\quad}&{\quad\mathrm{f o r}\quad-w_{E}\leq x_{l}\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad-w_{E}\leq x_{l}\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad-w_{E}\leq x_{l}\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad-w_{E}\leq x_{l}\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad0\leq x_{l}\leq0\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad0\leq x_{l}\leq0\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad0\leq x_{l}\leq0\quad,}\end{array}

f=0,\quad}&{g=1}&{\quad\mathrm{f o r~}w_{B}^{-}\leq x_{I}\leq w_{B}^{+}}\\ &{}&{(w_{B}+w_{B}-x_{I}).
$$其中，当 x1 处于五个区域中的每一个时，因子 f 和 g 取以下值：(--WE - X I )X I s 0- for - W E I(8.68a)g = o f =(--WE - 0-)'f = l, g = o(8.68b)for 0- 5 X I 5 O+(8.68~)f = O, g = 1 for w i 5 X I I wB +(8.68d)这些特性的等效电路如图 8.30~ 所示。将图 8.30~ 的电路与 Ebers-Moll 模型（图 8.7）相结合，便得到图 8.30b 所示的完整大信号光电晶体管模型。VEL?"CB B(b)图 8.30(a) 受光照短路 npn 晶体管端特性的大信号等效电路；(b) 将 (a) 中的电路与 Ebers-Moll 模型相结合，给出 npn 双极光电晶体管的大信号等效电路。

![插图](assets/figure/p0240_g1.png)

$$
\begin{array}{r l r}&{\quad}&{\quad\mathrm{f o r}\quad-w_{E}\leq x_{l}\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad-w_{E}\leq x_{l}\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad-w_{E}\leq x_{l}\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad-w_{E}\leq x_{l}\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad0\leq x_{l}\leq0\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad0\leq x_{l}\leq0\quad,}\\ &{\quad}&{\quad\mathrm{f o r}\quad0\leq x_{l}\leq0\quad,}\end{array}
$$

> 原图：![公式](assets/formula/p0240_f1.png)

$$
f=0,\quad}&{g=1}&{\quad\mathrm{f o r~}w_{B}^{-}\leq x_{I}\leq w_{B}^{+}}\\ &{}&{(w_{B}+w_{B}-x_{I}).
$$

> 原图：![公式](assets/formula/p0240_f2.png)

$$
we can approximate this result as\begin{array}{r}{i_{C}=-i_{E}\approx\beta_{F}q M A(f+g)}\end{array},this result is that the photoncurrent.
$$我们可以将这个结果近似为 array r i C =-i E F q M A f+g array，这个结果就是光子电流。

![插图](assets/figure/p0241_g1.png)

$$
we can approximate this result as\begin{array}{r}{i_{C}=-i_{E}\approx\beta_{F}q M A(f+g)}\end{array},this result is that the photoncurrent.
$$

> 原图：![公式](assets/formula/p0241_f1.png)

光电晶体管，从而起到与基极接触相同的作用。在共发射极连接中，我们通过基极接触电学强制或注入载流子（电流）进入基极；如果器件被偏置在其正向有源区，则集电极电流为 PF 倍大。当我们将载流子光注入基极时，也会发生同样的事情。从我们迄今的结果可以看出，两个结中哪一个被照射并不重要。我们也不需要同时照射两者。这些观察结果，结合如图 8.1 所示的实用双极晶体管结构的物理现实（即薄且展开），导致真正的光电晶体管看起来像图 8.3 1 中横截面所示的器件。基极-集电极 AI E f AI C 图 8.31 使用平面工艺在硅中制造的 npn 双极光电晶体管的横截面图。

P P

C C

光 I

a

I h

I

E E(4(b)图 8.32(a) 如图 8.31 所示的光电晶体管的电路原理图，其中突出了该器件作为光电二极管与晶体管合并的本质；(b) 光电晶体管的电路原理图，其中 (a) 中的光电二极管表示为独立电流源。双极结型晶体管结被做得尽可能大以收集入射信号，而发射极-基极结保持很小，以尽可能少地阻挡下结。以这种方式构建，当然，该器件甚至在物理上看起来非常像光电二极管与双极晶体管合并成的复合器件，如图 8.32~ 所示。光电二极管看起来像一个电流源，其输出提供晶体管的基极电流；图 8.32b 强调了这一想法。光电晶体管在许多与光电二极管相似的应用中用作传感器和检测器。人们也很容易想到将它们用于太阳能电池应用

如果我们能从中获得 PF 乘以太阳能产生的电流，但稍加思考就会明白，这种方法是不合理的。要获得 / 3 ~ 的增益，我们需要将晶体管偏置到其正向有源区（即加入外部电源）。额外的电流和能量来自该电源，而非来自光，因此光电晶体管在将光能转换为电能方面并不比太阳能电池更好。8.4 总结 本章开始时我们推导了 Ebers-Moll 模型，这是一个用于描述双极结型晶体管端子特性的大信号模型。尽管它基于对实际器件结构的简化一维近似，但该模型使我们能够极好地洞察双极晶体管的内部工作机理，并为这些器件的设计提供重要指导。我们引入了发射极、基极和集电极缺陷的概念，并表明晶体管的操作被优化

通过最小化发射极和基极的缺陷来实现。我们已经看到，这可以通过使基极尽可能薄、并使发射极的掺杂比基极更重、而基极又比集电极掺杂更重来实现。我们已经指出，双极晶体管有两种类型，npn 和 pnp，并且我们已经为两者建立了 Ebers-Moll 模型。我们已经看到，由于电子的迁移率通常大于空穴的迁移率，npn 双极晶体管将比等效的 pnp 器件具有更低的缺陷和更高的增益。这一观察，连同我们将在第 14 章中关于其更高速度所作的观察，往往使 npn 晶体管成为首选器件，在其他条件相同的情况下。在为双极结型晶体管建立了基本的 Ebers-Moll 模型并讨论了其局限性之后，我们考虑了该模型在某些常见工作区域中的近似，特别是在正向有源区。我们已经表明，Ebers-Moll 模型的正向部分

在正向有源工作区支配晶体管特性，并且在该区域模型可以大大简化。我们还开发了该简化模型的变体，其中基极电流被视为控制集电极电流的信号；这种方法中关注的参数是正向共发射极电流增益 P F，我们已经表明通过最小化发射极和基极缺陷可以使其变得非常大。接下来我们开发了双极结型晶体管端子行为的线性等效电路模型。这些模型对于正向有源区中围绕固定静态点或偏置点的小信号工作很有用；我们发现这些模型中的参数值取决于所选的偏置点。我们开发了共发射极和共基极配置下的模型，其中特定的基极电流、发射极电流或基极-发射极电压被视为输入信号

控制输出信号，即集电极电流。我们已经看到，在所有情况下，npn 和 pnp 晶体管的小信号模型都是相同的。我们已经论证，可以通过添加与器件中每个结相关的能量存储元件，将在准静态条件下推导出的晶体管模型扩展到高频。我们已经在增量模型中做到了这一点，方法是在基极-发射极结上并联一个电容器，以表示在正向有源区（即当该结正向偏置时）与该结相关的扩散电荷存储和耗尽电荷存储；我们还在基极-集电极结上并联了第二个电容器，以表示该结的耗尽电荷存储，该结在正向有源区中为反向偏置。共发射极小信号高频模型称为 hybrid-.rr 模型，并广泛用于电路分析。最后，我们考虑了 bi 的光激发

极性晶体管。我们已经看到，光的作用是向基极端子注入电流，而如果晶体管偏置在其正向有源区，这一电流将被晶体管的正向共发射极电流增益 @ F 放大。这一过程可以非常有效地用作光学光传感器，而专门设计为对光敏感的晶体管称为光电晶体管。

BIPOLAR JUNCTION TRANSlSTORS 233

PROBLEMS$$
\begin{aligned}&\mu_{h},\tau_{hE}=0.1\mu s,\mu_{hE}=250cm^2/V\cdot s\\ &\mu_{m},\tau_{eB}=0.1\mu s,\mu_{eB}=1000cm^2/V\cdot s\\ &\mu_{cB},\mu_{cB}=0.1\mu s,\mu_{cB}=500cm^2/V\cdot s\\ \end{aligned}
$$8-1 图 P8.1 所示的 npn 硅晶体管具有以下参数：NDE = 5 ×10¹⁷/cm3，W E = 3 ThE = 0.1 /-bs，p h E = 250 Cm2/v * s NAB = 5 X 10 /cm，wg = 0.8 pm，7,g = 0.1 ps，p, ~16 3= 1000 cm²/V * s NDc = 5 x 1Oi5/Cm3，W c = 6 pin，T h c = 0.1 pS，phc = 500 Cln2/v * S 你不能假设长度 w 相对于扩散长度很小。相反，你必须检查这一点并相应地继续。晶体管的有源横截面积为 5 ×10⁻⁴cm²。使用 k T / q = 0.025 V 和 ni =1.0 ×10¹O/cm3。(a) 晶体管在正向模式下工作，v> 0 且 VBC = 0。获得基极和发射极缺陷的 g~数值，SEF 和 6 g~(b) 当 C R 晶体管在反向模式下工作且 VBC > 0 且 V B E = 0 时，获得相应缺陷 ~和 ~ B R 的数值。(c) 获得 PF 和 PR 的数值。(4 获得 Ebers-Moll 参数的数值：IES、ICS、c r ~、CUR。(e) Sho

![插图](assets/figure/p0244_g1.png)

$$
\begin{aligned}&\mu_{h},\tau_{hE}=0.1\mu s,\mu_{hE}=250cm^2/V\cdot s\\ &\mu_{m},\tau_{eB}=0.1\mu s,\mu_{eB}=1000cm^2/V\cdot s\\ &\mu_{cB},\mu_{cB}=0.1\mu s,\mu_{cB}=500cm^2/V\cdot s\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0244_f1.png)

$$
the onset of high-level\begin{array}{r}{n^{\prime}(0^{+})=0.1N_{A B}.}\end{array}-o)If the emitted viewed
$$高层阵列开始的 r n 0 + =0.1N A B。阵列 -o 如果发射的观察

$$
the onset of high-level\begin{array}{r}{n^{\prime}(0^{+})=0.1N_{A B}.}\end{array}-o)If the emitted viewed
$$

> 原图：![公式](assets/formula/p0245_f1.png)

$$
\begin{array}{l}\overbrace{n^{+}}^{\quad\quad\quad\quad}\\\quad\quad\quad\quad
$$array l n +

8.3 两个高增益双极晶体管具有相同的尺寸以及相同的发射极、基极和集电极掺杂分布，只是晶体管 A 为 npn，晶体管 B 为 pnp。指出哪个器件（如果有的话）具有下述性质，并解释原因。(a) 最大的正向电流增益 PF(b) 当 |Icl = 1 mA 时最小的跨导 g(c) 最大的基极-集电极二极管饱和电流 ICS(6) 最低的寄生基极电阻 r X 8.4 考虑一个 npn 双极结型晶体管，如图 8.2 所示，它由硅制造，并具有以下掺杂浓度和尺寸：NDE = 5 x 10" ~ m - ~, w i = 0.5 p m N~ = 2 ×10¹⁷ ~ r n - ~, w i = 0.2 pin NDC = 5 ×10¹⁵ w; = IO p m 假设 p e = 1600 cm²/V * s,, u ~ ~= 600 cm²/V s, ni = 1O'O ~ m - ~，且 7min = low4 s。还假设该器件将使用 Ebers-Moll 公式进行建模，(a) 该器件中的发射极、基极和集电极缺陷是什么？@) (YF 和 CUR 是什么？(c) JES 和 JCS 是什么？(

$$
\begin{array}{l}\overbrace{n^{+}}^{\quad\quad\quad\quad}\\\quad\quad\quad\quad
$$

> 原图：![公式](assets/formula/p0245_f2.png)

6) 确认 CUFJES = CUR Jcs(e) PF 是什么？8.5 (a) 对于习题 8.1 中的双极晶体管，计算基区中进入大注入起始点时的发射极电流密度，假设这对应于 n'(o+) = O.lNM，(b) 如果从顶部看发射极是宽 3 p m、长 L p in 的矩形条，若该晶体管设计为在集电极电流高达 2 rnA 下工作而不进入大注入，L 必须为多大？(c) 该晶体管在静态集电极电流为 1 mA 时的增量跨导 g 是多少？(6) (i) 计算基区的电阻（即从长边到长边、在 Ot 与 W B 之间）。(ii) 这种类型的晶体管通常会在发射极条两侧各构造两个基极接触条；每个接触将提供一半的基极电流，而该电流最多在发射极下方流动一半（见图 PS.5 E 2 n+ n P I I/

双极结型晶体管 235$$
\begin{aligned}\mu&=10\mu m,&D_{e}&=40cm^{2}/s\\\mu&=\mu&=\mu&=5\mu m,&D_{h}&=15cm^{2}/s\end{aligned}
$$

$$
\begin{aligned}\mu&=10\mu m,&D_{e}&=40cm^{2}/s\\\mu&=\mu&=\mu&=5\mu m,&D_{h}&=15cm^{2}/s\end{aligned}
$$

> 原图：![公式](assets/formula/p0246_f1.png)

$$
\begin{array}{r}{\mathtt{e a s}\;\mathtt{o f}\;\mathtt{e m i t t e r}\;\mathtt{a n d}\;\mathtt{c o l l e c t o r}\;\mathtt{s i d e s}\mathtt{:}\;10}\end{array}:\begin{array}{r}{p^{+}\mathrm{-r e g i o n s}\colon p_{o}=5\times10^{18}\;\mathtt{c m}^{-3}}\end{array}:n\mathrm{-r e g i o n};\;n_{o}=10^{16}\;\mathrm{c m}^{-3}:2=1\times10^{20}\;\mathrm{c m}^{-3}

\left\{\begin{array}{l}{\mathrm{T h e s t}}\\ {I_{S S^{+}}}\\ {\mathrm{T h e s e}}\end{array}\right.
$$图 P8.5）。当 IC = 1 mA 时，估算由基极电流引起的从基区边缘到中部的横向电压降。8.6 一个横向晶体管具有图 P8.6a 所示的结构（该图为理想化绘制，未按比例）。在电气上，该器件可建模为一个高+ pnp 晶体管 Q，并带有二极管 Dsl 和 D s ~ 分流发射极-基极结和基极-集电极结。本问题涉及这种横向 pnp 晶体管的 Ebers-Moll 模型。在回答 a 到 c 部分时，忽略空间电荷层宽度。同时假设所有结均可使用一维模型。做出适当的工程近似。器件尺寸和参数如下：w p = W B = 1.0 km，D e = 40 cm²/s L ~ B= 10 pm，ws = 100 pm，w: = wg = 5 pm，Dh = 15 cm²/s 发射极和集电极底部面积：5 X cm²（各）发射极和集电极侧面面积：low2 cm²（各）p+-区：po = 5 ×10¹⁸ cm-3 n-区：no = 10'6 cm-3 使用 n: = 1 ×10²⁰ ~ m - ~

![插图](assets/figure/p0246_g1.png)

$$
\begin{array}{r}{\mathtt{e a s}\;\mathtt{o f}\;\mathtt{e m i t t e r}\;\mathtt{a n d}\;\mathtt{c o l l e c t o r}\;\mathtt{s i d e s}\mathtt{:}\;10}\end{array}:\begin{array}{r}{p^{+}\mathrm{-r e g i o n s}\colon p_{o}=5\times10^{18}\;\mathtt{c m}^{-3}}\end{array}:n\mathrm{-r e g i o n};\;n_{o}=10^{16}\;\mathrm{c m}^{-3}:2=1\times10^{20}\;\mathrm{c m}^{-3}
$$

> 原图：![公式](assets/formula/p0246_f2.png)

$$
\left\{\begin{array}{l}{\mathrm{T h e s t}}\\ {I_{S S^{+}}}\\ {\mathrm{T h e s e}}\end{array}\right.
$$

> 原图：![公式](assets/formula/p0246_f3.png)

.(a) 以下二极管的饱和电流的数值是多少？(i) 分流二极管（即垂直二极管）。称此饱和电流为 Iss *(ii) 高 pnp 晶体管的 Ebers-Moll 模型二极管（即横向二极管）。这些是 ZES 和 ZCS。(b) 建立一个适用于复合晶体管的 Ebers-Moll 模型，即包括分流垂直二极管（见图 P8.6b）。(i) 用 IES、Ics、Zss、CIF 和 CIR 表示 Iks 和 I& 是什么？(ii) ab 和 ai 是什么？(iii) pk 大于、等于还是小于 PF？E P C P i 图 PS.6a 6 B$$
\int\limits_{0}^{\infty}a d x
$$0 a d x

--oC

B

图 P8.6b$$
{\mathrm{t r a n s i s t o r~c h a r a c t e r i s t i c s}}}\\ {{\mathrm{(i)}\quad N_{A E}>>N_{D B}}}\\ {{\mathrm{(i i)}\quad N_{A C}>>N_{D B}}}\\ {{\mathrm{p r o j e a r t u o~b i n o l o r~i u n o t i c}}

p^{+V_{C C}}
$$p +V C C

$$
\int\limits_{0}^{\infty}a d x
$$

> 原图：![公式](assets/formula/p0247_f1.png)

$$
{\mathrm{t r a n s i s t o r~c h a r a c t e r i s t i c s}}}\\ {{\mathrm{(i)}\quad N_{A E}>>N_{D B}}}\\ {{\mathrm{(i i)}\quad N_{A C}>>N_{D B}}}\\ {{\mathrm{p r o j e a r t u o~b i n o l o r~i u n o t i c}}
$$

> 原图：![公式](assets/formula/p0247_f2.png)

$$
p^{+V_{C C}}
$$

> 原图：![公式](assets/formula/p0247_f3.png)

(c) 横向晶体管具有对称的掺杂分布，因此有 NAE =NAC >> NDB。讨论以下每种情况对晶体管特性的影响，并说明它们是否理想：(i> NAE >>NDB(ii) NAC >> NDB 8.7 考虑两个双极结型晶体管，一个 npn 晶体管和一个 pnp 晶体管。两个晶体管都具有 PF = 200 和= 20 的值，并且具有可比的 IES 值。(a) 对于每个晶体管，比值 ICS/I,FS 的数值是多少？假设这些器件的基区中复合可忽略。在两个晶体管中，跨过发射极-基极结的电流都由电子和空穴组成。(b) 求 npn 晶体管中由电子携带的发射极电流分数以及 pnp 晶体管中由空穴携带的发射极电流分数的数值。这些晶体管用于图 P8.7 所示的电路中。假设 npn 晶体管工作在正向有源区。P +Vcc 图 P8.7 I..$$
f+5V
$$f+5V

$$
f+5V
$$

> 原图：![公式](assets/formula/p0248_f1.png)

p + 5 v 双极结型晶体管 237

align* ccc

i"

align* ccc

2 kR

align* ccc

50 kR - 1.1 v 50 kQ +--b— 1.1 v -?

Floating d

图 P8.8(e)

(c) 确定该 pnp 晶体管的工作区，并简要说明你的选择理由。你的选择应为以下之一：正向有源、反向有源、饱和或截止。8.8 对于图 P8.8 所示的每个晶体管电路，画出通过该器件的过剩少数载流子分布。对于每个晶体管，PF = 100，VBE,ON = 0.6 V，且 @&= 4 NAB = 16 NDC。假设少数载流子寿命为无限大，且 WE = WB = 0.2 Wc。

![公式 - +--b---- -?](assets/formula/p0248_f2.png)

$$
\begin{aligned}&\left\{\begin{aligned}\\ &N_{DE}=2N_{AB}=4N_{DC},\qquad D_e=2D_h\\&w_E^*=w_B^*=w_e^*=W,\qquad L_e=L_h=10W\\ &\end{aligned}\right.\\ &\quad\&a_e=int e l s e a_h w s t i n s,\quad\&is the r t i s e f h l s\\ \end{aligned}
$$8.9 考虑按照以下简化设计规则设计一个集成电路：可刻蚀的最小氧化层开孔：1 p m × 1 pni 可限定的最小宽度线条（开孔或特征）：1 fim 宽 金属线之间的最小间距：1 Pm 最小嵌套余量，即扩散区内的接触孔、金属图形对接触孔的重叠等：四周均为 2 p m（a）按照这些设计规则，用尽可能最小的发射极，布局一个如图 8.1 所示的双极晶体管。使用矩形几何形状，而不是圆形几何形状，（b）计算基极-集电极结面积与发射极-基极结面积的近似比值，并讨论这对 C，和 C，，的含义。假设基极-集电极结在晶圆顶部表面以下的深度为 0.5 ,urn，发射极-基极结深度为 0.3 pm；还假设通过氧化层开孔的扩散横向扩展为结深的 80%。8.10 这个问

$$
\begin{aligned}&\left\{\begin{aligned}\\ &N_{DE}=2N_{AB}=4N_{DC},\qquad D_e=2D_h\\&w_E^*=w_B^*=w_e^*=W,\qquad L_e=L_h=10W\\ &\end{aligned}\right.\\ &\quad\&a_e=int e l s e a_h w s t i n s,\quad\&is the r t i s e f h l s\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0249_f1.png)

在一个 npn 双极晶体管中，其具有以下尺寸和特性：NDE = 2Nm = 4Noc，De = 2Dh，w; = w; = w; = w，Le = Lh = low(a) 基于发射极-基极结，在正向偏置下，穿过该结的空穴与电子电流之比是多少？(b) 当基极-发射极结正向偏置时，从发射极流入基极的电子中，有多大比例在基极中复合？(c) 假设你想改变该晶体管中的掺杂剂密度以改善其正向有源区特性。假设N u 固定，你会对NDE 和NDC 做什么，为什么？8.11 某个一维 npn 双极晶体管具有 NDE = NAB = ~N D~ 和 WE = WB = 0.25Wc。在整个晶体管中，少数载流子寿命为无限大，且 De = 2.5 Dh。该晶体管可以以五种不同方式连接以构成 p-n 二极管，如图 P8.11 所示。

双极结型晶体管 239

未连接” y A

B

图 P8.12 B$$
ations through this transient\mathbf{\Sigma}_{B}=4N_{D C},\mathrm{a n d}\overline{{W_{E}}}=W_{I}
$$通过该瞬态的ations B =4N D C，且 W E =W I

$$
ations through this transient\mathbf{\Sigma}_{B}=4N_{D C},\mathrm{a n d}\overline{{W_{E}}}=W_{I}
$$

> 原图：![公式](assets/formula/p0250_f1.png)

对于相同的 VD 值，给定 VD >> k T / q，画出每种连接方式下器件中的过剩少数载流子分布。8.12 考虑将 npn 晶体管的发射极-基极结用作二极管。我们希望比较图 P8.12 中所示的三种可能连接方式。假设 De = 2.5 Dh。(a) (i) 用晶体管的 Ebers-Moll 参数（a~、'YR、IES 和 ICS）求 i~ 作为 VM 函数的 relationship。(ii) 这些“二极管”中哪一个的“IS”最大？最小？(b) 对于每种连接方式，用 Ebers-Moll 参数求晶体管中集电极电流与发射极电流之比的表达式。(c) 在每种连接方式的草图上标出从 A 到 B 穿过器件的主要电流路径。(4 画出每种连接方式下该晶体管中的过剩空穴和电子分布。假设 NDE = ~ N U= 4NDC，且 WE-= W, = 0.5Wc。假设无限寿命。(e) (i) 这些二极管中哪一个

在这些二极管连接中，假设施加相同的电压VD，哪种连接下正向偏置时过量少数载流子的总密度最小，为什么？(ii) 在这些二极管连接中，假设相同的总电流iD，哪种连接下正向偏置时过量少数载流子的总密度最小，为什么？(iii) 在哪种连接中，假设相同的电压偏置VD，扩散电容最大，为什么？8.13 一个 β ~= 200 且 ,BR = 1 的 pnpl晶体管在如图 P8.13 所示的电路中用作开关。对于该应用，重要的是要知道当开关处于“关断”状态时的集电极电流 i ic f R,=l WZ

。该开关可以通过多种不同方式转为“关断”：(a) 断开基极引线，从而使 i~ 减小到 0；(b) 将基极接地：(c) 在基极与地之间施加大反向偏置。每种情况下的集电极电流定义为(a) IcE0：基极开路时的集电极电流(b) ICEs：基极短路时的集电极电流(c) ICE^：从基极到发射极施加大反向偏置时的集电极电流 求当 ZCS = 10 nA 时这些电流各自的数值。

在现代半导体电子学中，存在若干基本结构，包括pn结、金属-半导体接触和金属-氧化物-半导体电容器。我们在第6章和第7章讨论了pn结，附录E讨论了金属-半导体接触。在本章中，我们将注意力集中在金属-氧化物-半导体（MOS）电容器结构上。MOS电容器构成了称为MOS场效应晶体管（即MOSFET）的重要器件家族的核心。正如理解pn结是理解双极结型晶体管工作的核心一样，理解MOS电容器是理解MOSFET工作的核心。MOS电容器本身也是一种有用的器件（即作为电容器），并且MOS电容器结构还可用作光学传感器。在本章中，我们将从热平衡下的该结构开始对MOS电容器的研究。我们将

然后研究当我们在 MOS 电容器上施加电压时会发生什么，并考察使 MOS 电容器在器件中如此有用的独特特性。9.1 热平衡下的 MOS 电容器为了形成 MOS 电容器，我们首先取一块均匀掺杂的半导体样品，例如 p 型硅，其一侧具有欧姆接触。另一侧覆盖有薄绝缘层；对于硅而言，这通常是二氧化硅 SiO2，或二氧化硅与氮化硅 Si3N4 的组合。金属薄膜——铝是常见例子——沉积在该绝缘层上，即构成金属-氧化物-半导体电容器结构。这种 MOS 电容器如图 9.1 所示。现在考虑假设处于热平衡时，通过该结构的静电电势变化。为简单起见，假设欧姆接触也由铝制成，实际上通常也是如此。正如我们之前所做的那样，我们将首先只考虑沿一个方向，即 x 方向的变化，在这种情况下，我们将取 x 方向垂直于硅表面，如图 9.2 所示。铝中相对于本征硅的电势为 4*1，而 p 型硅的电势为 + p。二氧化硅的厚度为 t o。如果二氧化硅可以建模为理想电介质，并且其中或任何界面处都没有离子，则电势分布必须如图 9.2b 中的曲线所示。假设两个铝接触如图 9.2a 所示短接在一起，并且假设该结构处于热平衡，

因此，绕电路一周的电势净变化为零。由于金属中的电势高于半导体中的电势，在每一表面处（即 x = 0 处和 x = w 处）半导体中必定有轻微的耗尽，而金属中有正电荷的过剩。电势分布和净电荷分布分别如图 9.2b 和 c 所示。你的注意力应集中在图 9.2a 左侧的金属-氧化物-半导体结构上，而不是右侧的接触结构上。我们将假设右侧与硅的接触表现为理想的欧姆接触。所有的"作用"都在左侧。如你所见，该结构相对简单。尽管我们尚未定量描述，但在学习了第 7 章的 pn 结之后，你应该对这些图感到熟悉。9.2 外加电压下的孤立 MOS 电容器 鉴于我们对热平衡下 MOS 电容器外观的定性图像

平衡态下，现在我们断开电路并在两个端子之间施加外部电压源。我们将定性地讨论所发生的情况，并基于耗尽近似建立定量模型。p型Si f "'欧姆接触 图9.1 由铝、二氧化硅和p型硅构成的典型MOS电容器。

G v h MOS电容器 243 B rn "

(c)图9.2(a) 端子短接并处于热平衡的一维MOS电容器结构；(b) 该结构中相对于本征硅的静电电势变化；以及(c) 相应的净电荷分布。9.2.1 平带 首先考虑在左侧电容器电极（我们标记为G，代表“栅极”）相对于欧姆接触（我们标记为B，代表“背”）施加电压V G B，即为负。氧化物与半导体界面处的电势q5(0)向$ p减小，耗尽区宽度也减小。同时，正电荷从电容器电极（即x = -to处）被移走。对于某个特定的外加电压，半导体将不会出现耗尽，半导体表面的电势将等于其体内的电势[即$(0)。这种情况如图9.3~和b所示，称为平带条件，相应的

![插图](assets/figure/p0254_g1.png)

所施加的电压 VFB 是一个重要的$$
\begin{aligned}V_{FB}&=-(\phi_m-\phi_p)\quad&(9.1)\\&=(1-2+1-1-1-1+1-2-1-1+1-2)\end{aligned}
$$参考点。对于平带条件，氧化物两端的电势差也为零，因为结构中任何地方都没有净电荷。因此，平带电压为 vm = - ( 4 m - 4 p )(9*1>其中 +m 是金属相对于本征硅的静电势，如图 9.3~2 所示。I -to I I I(e)cn 图 9.3(a-f) 在假设耗尽近似成立的情况下，p 型半导体上 MOS 结构在各种偏置条件下的静电势和净电荷分布：(a 和 b) 平带，VGE = VFB；(c 和 d) 积累，VGB < V ~ B；(e 和j) 耗尽，Vm < VGB < Vr；(g 和 k) 阈值，VGB = VT；(i 和]? 反型，VGB > VT。

W X THE MOS CAPAClTOR. 245

(i)图 9.3(g-j)（续）

![插图](assets/figure/p0255_g1.png)

![插图](assets/figure/p0256_g1.png)

$$
\begin{aligned}V_{FB}&=-(\phi_m-\phi_p)\quad&(9.1)\\&=(1-2+1-1-1-1+1-2-1-1+1-2)\end{aligned}
$$

> 原图：![公式](assets/formula/p0255_f1.png)


#### 9.2.2 Accumulation

> 页码 257–276

$$
{\displaystyle\rho(x)=q_{A}^{*}\delta(x)}}\\ {{\displaystyle\sigma}
$$x =q A * x

记住 VGB - VFB 为负，因此 q i 为正。在此模型中，电荷密度 p(x) 是强度为 q; C/cm²、位于 x = 0 处的空间电荷冲激：p(x> = 4; q x )[(C/cm²)1(9.4)，如图 9.3d 所示。9.2.3 耗尽 若我们接下来施加比 VFB 更大的电压，就必须在半导体中感应出负电荷，这意味着（至少在初始阶段）我们使表面耗尽，暴露出固定的、带负电的电离受主，如图 9.3e 和 f 所示。超过 VFB 的一部分外加电压降落在氧化物上，另一部分则如图 9.3e 所示出现在半导体中的耗尽区上。氧化物上的电势降为 (VGB - Vm) 减去半导体中的电势降 (b(0) - (bp。它同样等于半导体耗尽区电荷（我们将其称为 q;）的负值除以氧化物单位面积电容 s o / t o。因此我们可以写出(VGB - vm) - [w) - 4p1 = -4;t"(9.5)80 但 qg ca

$$
{\displaystyle\rho(x)=q_{A}^{*}\delta(x)}}\\ {{\displaystyle\sigma}
$$

> 原图：![公式](assets/formula/p0257_f1.png)

![公式 (VGB - vm) - [w) - 4p1 = -4;t"](assets/formula/p0257_f2.png)

也可以与半导体中静电电势的变化相关。利用耗尽近似并假设耗尽区宽度为 x D，我们假设因此 q i = - q N A X D 电场则必定由下式给出，并且对于 x 2 X D，静电电势必定为因此 01'(9.10)$$
\left\{\begin{array}{l}q_{D}^{*}=-\sqrt{2\varepsilon_{\mathrm{S i}}q N_{A}\left[\phi(0)-\phi_{p}\right]}\\ \quad(9.11)\\ \left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]=-1-\varepsilon_{\mathrm{S i}}+(9.11)\left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]\end{array}\right.
$$array l q D * =- 2 S i q N A 0 - p 9.11 S i 1 - p =-1- S i + 9.11 S i 1 - p array.

THE MOS CAPACITOR 247$$
\left\{\begin{array}{l}q_{D}^{*}=-\sqrt{2\varepsilon_{\mathrm{S i}}q N_{A}\left[\phi(0)-\phi_{p}\right]}\\ \quad(9.11)\\ \left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]=-1-\varepsilon_{\mathrm{S i}}+(9.11)\left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]\end{array}\right.
$$array l q D * =- 2 S i q N A 0 - p 9.11 S i 1 - p =-1- S i + 9.11 S i 1 - p array.

$$
\left\{\begin{array}{l}q_{D}^{*}=-\sqrt{2\varepsilon_{\mathrm{S i}}q N_{A}\left[\phi(0)-\phi_{p}\right]}\\ \quad(9.11)\\ \left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]=-1-\varepsilon_{\mathrm{S i}}+(9.11)\left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]\end{array}\right.
$$

> 原图：![公式](assets/formula/p0258_f1.png)

$$
\left\{\begin{array}{l}q_{D}^{*}=-\sqrt{2\varepsilon_{\mathrm{S i}}q N_{A}\left[\phi(0)-\phi_{p}\right]}\\ \quad(9.11)\\ \left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]=-1-\varepsilon_{\mathrm{S i}}+(9.11)\left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]\end{array}\right.

\begin{aligned}&\max\{x,x\in\mathcal{A},\phi(x)/kT\}\\&\quad n_o(x)=n_i e^{q\phi(x)/kT}\\&\quad p_o(x)=n_i e^{-q\phi(x)/kT}\\&\quad\cdots\cdots\cdots\\ \end{aligned}
$$利用式(9.5)和(9.11)，我们可以用 V G B 求解 +(O)，因此如果需要，我们可以求出 X D 和 qb。显然，随着外加电压增大，半导体中的耗尽宽度增大，氧化物-半导体界面处的静电势 +(O) 也增大。随着半导体中静电势的变化，空穴和电子布居数也发生变化。我们在使用耗尽近似时已经用到了这一事实，只是未加说明。也就是说，正如我们在第6章处理突变 p - n 结时那样，我们在上文隐含地论证：当电势在 x 5 X D 处升高到 + p 以上时，可动空穴布居数迅速减少，净电荷密度随 x 迅速增大到 - ~ N A。在进一步讨论之前，我们必须质疑我们的假设，即载流子布居数仍如热平衡时那样与静电势相关联。具体而言，使用热平衡表达

$$
\left\{\begin{array}{l}q_{D}^{*}=-\sqrt{2\varepsilon_{\mathrm{S i}}q N_{A}\left[\phi(0)-\phi_{p}\right]}\\ \quad(9.11)\\ \left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]=-1-\varepsilon_{\mathrm{S i}}+(9.11)\left[\phi_{\mathrm{S i}}(1)-\phi_{p}\right]\end{array}\right.
$$

> 原图：![公式](assets/formula/p0258_f1.png)

$$
\begin{aligned}&\max\{x,x\in\mathcal{A},\phi(x)/kT\}\\&\quad n_o(x)=n_i e^{q\phi(x)/kT}\\&\quad p_o(x)=n_i e^{-q\phi(x)/kT}\\&\quad\cdots\cdots\cdots\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0258_f2.png)

当对 MOS 电容器施加电压时会怎样？在当前情况下答案是肯定的，因为在稳态下没有电流流过该结构，半导体保持热平衡。在稳态下，提供所加电压 VGB 的源不向系统提供能量，电子电流和空穴电流均为零。若是这种情况，我们再次得到式 (6.1)，由此导出上述表达式。现在我们可以看到半导体中静电势增加的另一个重要后果，除了在 0 ≤ x ≤ XD 范围内空穴浓度 p(x) 的减小之外；即电子数量增加。该密度保持很低，并且由电子产生的负电荷密度 -qn(x) 与由固定电离受主产生的负电荷密度 -qNA 相比可以忽略，直到静电势 4 接近 -4p。然而当 4(x) = -I~ 时

$$
{\displaystyle{\cal P}(t)}}\\ {{\displaystyle V_{T}=V_{\mathrm{F B}}-2\phi_{p}+\frac{t_{o}}{\varepsilon_{o}}\sqrt{2\varepsilon_{\mathrm{S i}}q N_{A}\left|2\phi_{p}\right|}}
$$其中添加了下标 T 来表示阈值，并使用大写 X 和 Q 来强调这些是特殊值。当 VGB = VT 时半导体中的情形，我们将其描述为“处于阈值”，如图 9.3g 和 h 所示。通过将最后这个结果用于式(9.5)，我们可以得到 vT = V, - 2 4 p + 5 JGZ&GI(9.14)E O 对于 V, 5 VGB 5 Vr，第 9.2.3 节所描述的耗尽近似模型是适用的，但对于 VGB 2 Vr，我们使用不同的模型。氧化物-半导体界面附近的电子密度随静电电势 4 指数增加，因此一旦它等于并超过 NA，电子将成为由所加电压进一步增加而在半导体中感生的新负电荷的主要来源。4(0) 略高于 - + p 就会使 n(0) 急剧增加（即指数增加）。我们不去尝试计算 x 2 0 时的 n(x)，而是认为所有这些感生电子都将处于靠近

$$
{\displaystyle{\cal P}(t)}}\\ {{\displaystyle V_{T}=V_{\mathrm{F B}}-2\phi_{p}+\frac{t_{o}}{\varepsilon_{o}}\sqrt{2\varepsilon_{\mathrm{S i}}q N_{A}\left|2\phi_{p}\right|}}
$$

> 原图：![公式](assets/formula/p0259_f1.png)

表面，我们在空间上将其视为位于 x = 0 处的负电荷 q 的冲激。因此，在阈值以上（即对于 V > VT），我们将半导体中的净电荷分布近似为 G~(9.15)。注意，我们进一步假设耗尽区宽度在阈值以上不再增加，|q| 也不再增加。我们知道，静电电势必须在氧化物-半导体界面附近的浅距离内略有增加，但我们假设这导致的耗尽区宽度增加可忽略不计，因而 也随之可忽略。可以说，阈值以上的全部作用都发生在界面附近。阈值以上界面的情形与积累时类似，只不过现在我们有高密度的可动电子而非可动空穴。已形成一薄表面层，其中多数载流子为电子。这个伪 n 型层称为沟道，或反型层。该表面被称为反型（从 p 型反型为 n-

型），这种状态称为反型。图9.3i和j总结了这种情况。沟道中的薄层电荷密度q;是一个非常重要的量。我们可以计算它，因为正如我们所说，它是由超过阈值的所加电压感生的。因此，(9.16)当VGB ≥ VT时。

MOS电容器 249

例题。考虑一个制作在p型硅衬底上的MOS电容器，该衬底掺杂有净受主浓度NA为2×10¹⁶ ~ m⁻³。栅极金属中相对于本征硅的静电势，$m，为+0.3 V；栅极电介质为25 nm厚的二氧化硅。二氧化硅的相对介电常数为3.9，硅的相对介电常数为11.7。分别求平带电压和阈值电压VFB和Vt；求阈值以上的耗尽区宽度XDT，以及阈值以上的耗尽区中的薄层电荷密度QbT；并求当栅极电压VGB比阈值电压VT大2 V时，反型层中的薄层电荷密度q;？假设室温，取ni为10¹⁰ ~ m⁻³，kT/q为0.025 V。讨论。我们首先计算p型硅衬底体内的静电势+p。使用式(6.26b)，我们发现$p为-0.35 V。因此，由式

.(9.1)，我们发现 VFB 为 -0.65 V。为求阈值电压，我们使用式 (9.14)，求得 VT 约为 0.53 V。为计算最大耗尽区宽度 X D T，我们使用式 (9.12)，计算出其约为 0.2 pm。耗尽区中相应的薄层电荷密度 QbT 为 -1.34 X lo-* C/cm²。最后，使用式 (9.16)，我们计算出当栅极偏置超过阈值时，反型层中的薄层电荷密度 qi 为 -2.8 X lo-' C/cm²。这对应于 1.7 ×10¹² cm-2 的薄层电子密度。9.3 与沟道接触的偏置 MOS 电容器 在 p 型半导体上的 MOS 电容器结构下形成的 n 型反型层可以被视为 n 型表面层。这样看，我们可以看出我们在表面有效地形成了一个 p-n i- 结。到目前为止在我们的讨论中，半导体始终处于热平衡，包括直至氧化物-半导体界面

接触，因此该结也处于平衡状态（即零偏置）。然而，设想我们能够与该结的 n 侧形成电接触，并通过相对于 p 侧提高该侧的电势来使其反向偏置。不会有明显的电流流动，但耗尽区上的电势降将增大，耗尽区宽度将增大到超过 方程 (9.12) 中规定的值 XDT。显然 4; 将发生变化，因此假设顶部金属电极上的电压 VGB 保持固定，q i 也将发生变化。这些效应在使用 MOS 电容器的场效应晶体管中非常重要，因此我们现在将更详细地考虑它们。首先我们将假设我们以刚才所论述的方式与沟道具有直接电接触；然后我们将假设我们通过紧邻 MOS 电容器的一个重掺杂 n 区来访问沟道。9.3.1 与沟道的直接接触 为了对当我们 c 时发生的变化进行建模

在沟道相对于半导体体区施加电压，让我们假设我们可以与所诱导的 p-n 二极管 $$
\mathrm{~\boldmath~\phi~}=\mathrm{~\boldmath~-~}\sqrt{2\varepsilon_{\mathrm{S i}}q N_{A}(|2\phi_{p}|+}

\nu_{G B}-V_{\mathrm{F B}}-|2\phi_{p}|-\nu_{C B}=-\frac{t_{o}}{\varepsilon_{o}}\left[q_{N}^{*}(\nu_{C B})+Q_{D T}^{*}(\nu_{C B})\right],

q_{N}^{*}(\nu_{C B})=-\frac{\varepsilon_{o}}{t_{o}}[\nu_{G B}^{}-V_{\tt F B}^{}-|2\phi_{p}|-\nu_{C B}^{}]\;-
$$ 的 n 型反型层一侧直接电接触，从而可以相对于背面接触向沟道施加电压 VCB，其中 VCB 2 0。我们假设所有这些所施加的反向偏置（记住我们现在的正参考是二极管的 n 侧）都降落在耗尽区上。该区域上静电电势的变化现在是 -2p + vCB，而不是简单地 - 2 4 1 ~，因此耗尽区变为(9.17)，并且耗尽层电荷为 Q;T(VCB)= -J2ESiqNA(IWpl+ v C B )(9.18)。反型层中的薄层可动电荷密度 q;，通过计算氧化物上的电势变化并将其设定为等于 (qh + Q r ) T ) t o / ~ o 来求得。由于我们由 Eq. (9.18) 已知 QLT，我们可以计算 q;。氧化物上的电势变化必须是栅极电极与准中性区 ( x > XDT) 之间的总电势差，即 VGB - VFB，减去耗尽区上的电势变化，即

$$
\mathrm{~\boldmath~\phi~}=\mathrm{~\boldmath~-~}\sqrt{2\varepsilon_{\mathrm{S i}}q N_{A}(|2\phi_{p}|+}
$$

> 原图：![公式](assets/formula/p0261_f1.png)

$$
\nu_{G B}-V_{\mathrm{F B}}-|2\phi_{p}|-\nu_{C B}=-\frac{t_{o}}{\varepsilon_{o}}\left[q_{N}^{*}(\nu_{C B})+Q_{D T}^{*}(\nu_{C B})\right],
$$

> 原图：![公式](assets/formula/p0261_f2.png)

$$
q_{N}^{*}(\nu_{C B})=-\frac{\varepsilon_{o}}{t_{o}}[\nu_{G B}^{}-V_{\tt F B}^{}-|2\phi_{p}|-\nu_{C B}^{}]\;-
$$

> 原图：![公式](assets/formula/p0261_f3.png)

l 2 ~ $ ~ I + V C B。因此我们必须有 t o VGB - Vi - 124pl- ~ C B + Q$T(VCB)]= -- [ ~ ~ ( v c B )E O 对此求解 q; 得到 qi(vcB> = -2 [vGB - vFB - 1 2 4 ~ 1 - VCBI + Q L ~ ( V C B >(9.19)t o 其中 QhT 由式 (9.18) 给出，并且我们假设 VGB 1 Vm + 12pl + V C B。这些结果总结于图 9.4 中，该图比较了 VCB = 0 和 V C B > 0 时 MOS 电容器中的静电电势和净电荷密度分布。值得注意的是，当 V C B > 0 时，即使 VGB 大于式 (9.14) 中规定的 VT，反型层电荷 q i 也可以为零。也就是说，阈值电压现在因 V C B 的存在而增大到 v T ( v C B ) = vFB + 1 2 4 ~ 1 + VCB - ~ Q X V C B )' (9.20)E O 这在物理上是合理的，因为耗尽区更宽，这反过来意味着其上的电压降更大，并且由于 qiT 更大，氧化物上的电压降也更大。显然，必须施加的电压 VGB 才能使表面反型

必须更大，以建立或维持沟道。最后，请注意，如果对阈值电压使用适当的表达式，即式(9.20)，则高于阈值时沟道电荷密度的式(9.16)仍然有效。

‘GB$$
1}\\ {1}\\ {1}\end{array}\begin{array}{l}{\rho(x)}\\ {1}\\ {1}\\ {1
$$1 1 1 array array l x 1 1 1

+ i$$
1}\\ {1}\\ {1}\end{array}\begin{array}{l}{\rho(x)}\\ {1}\\ {1}\\ {1
$$1 1 1 array array l x 1 1 1

I

I t q i ( v C B = 0)图9.4 高于阈值的MOS电容器在两种不同沟道偏置条件下的分布曲线：(a) 静电势；(b) 净电荷密度。（虚线表示未向沟道施加电压，VCB = 0；实线表示沟道相对于p区或称“衬底”处于反偏，V,-B > 0。）251

252 微电子与电路器件

s G

~

B 图9.5 在p型硅样品或称“衬底”上的MOS电容器，其沟道两端相邻有重掺杂n型区，9.3.2 相邻pn结 实际上，与反型层的电接触通常是通过相邻的、与反型层同类型（例如，在我们一直讨论的结构中为n型）的重掺杂区来实现的。图9.5中示出了一个例子。当栅电极G下方的区域发生反型时，我们假定从n+区到反型层的电子运动以及反向运动几乎没有或没有势垒。因此，沟道和n+区都处于同一电势；因此 V C B = V S B。注意，我们用S标记n+区上的接触，S代表“源极”。这个名称来自以下事实：在该结构中，n+区是形成反型层的电子的起源或源。在下一章中，我们将考虑当两个n+区

![插图](assets/figure/p0262_g1.png)

![插图](assets/figure/p0262_g2.png)

$$
1}\\ {1}\\ {1}\end{array}\begin{array}{l}{\rho(x)}\\ {1}\\ {1}\\ {1
$$

> 原图：![公式](assets/formula/p0262_f1.png)

栅极电极两侧的区域不在同一电势。我们将看到，沟道中会存在电势梯度，从左向右变化。电势梯度意味着存在电场，这反过来会使沟道中的载流子（此处为电子）从一个 n+ 电极漂移到另一个 n+ 电极。显然，运动的量（即漂移电流）将取决于电荷的量，从而取决于栅极电压。因此，栅极可用于控制两个 n+ 区域之间的电流。这一现象将构成我们将在第 10 章介绍的 MOS 场效应晶体管的基础。9.4 MOS 电容器的电容与偏置的关系 我们一直讨论的金属-氧化物-半导体“三明治”结构称为 MOS 电容器，但我们尚未明确考察其电容，即该结构中存储的电荷如何随施加于其上的电压而变化。这个问题非常有趣，并为我们提供了一个重要

用于理解和表征MOS电容器的重要工具。

MOS电容器 253$$
q_{G}=Q_{G}+q_{\bar{g}}\approx
$$q G =Q G +q g$$
\frac{\rho}{\rho}\left(\nu_{G S}-V_{\mathrm{F B}}\right)
$$G S -V F B$$
q_{G}=L W C_{\mathrm{o x}}^{*}(\nu_{G S}-V_{\mathrm{F B}})
$$我们将MOS电容器上存储的电荷取为栅极电极上的电荷，称之为q G。我们设想一个如图9.5所示的结构，其中VBS = 0，并考察qG如何随V G S变化。正如你可能已经意识到的，并且我们稍后将展示的，qG是V G S的非线性函数，因此我们不能将该电荷存储建模为线性电容器。然而，我们可以为该结构定义一个电容，将存储电荷的增量变化与栅极电压的增量变化联系起来。该电容显然是静态栅极电压的函数。我们将其定义为：因此，对于偏离VGS的小电压变化（即，如果VGS为VGS + vgs），栅极上的电荷q ~将近似为q G = QG -k qg(9.22)QG +cgsvgs。接下来，我们利用第9.2节和第9.3节的讨论，获得MOS电容器三个偏置区域（积累、耗尽和反型）中每个区域的q G表达式。我们将计算每个区域的Cgs。

$$
q_{G}=Q_{G}+q_{\bar{g}}\approx
$$

> 原图：![公式](assets/formula/p0264_f1.png)

$$
\frac{\rho}{\rho}\left(\nu_{G S}-V_{\mathrm{F B}}\right)
$$

> 原图：![公式](assets/formula/p0264_f2.png)

$$
q_{G}=L W C_{\mathrm{o x}}^{*}(\nu_{G S}-V_{\mathrm{F B}})
$$

> 原图：![公式](assets/formula/p0264_f3.png)

继续假定我们有一个制作在 p 型半导体上的 MOS 结构；进一步假定栅极电极长为 L 单位、宽为 W 单位。从积累开始，我们从图 9.3d 看到，在 x = - t o 处栅极上的电荷 q ~ 就是 -q;LW，利用式 (9.3) 并回忆 VGB = V G S，得到 q G = Lw:(VGS - vm)(9.23a)0 此时方便地将因子 E o / t o 定义为每单位面积的氧化层电容 C&，于是我们写出 qG = Lwc&(vGS - hB)(9.23b) 应用栅极电容的定义，式 (9.21)，我们发现在积累情况下（即对于 VGS I Vm），有 c g s ( v G S%B) = L w c; ~(9.24) 这个结果完全合理。在积累情况下，电荷存储在氧化物的两侧，就像在金属板电容器中一样，而这种结构的电容是其面积 L W 乘以绝缘体的介电常数 eo，再除以板间距 t o。接下来转向耗尽区的偏置，

我们可以参考图 9.3f，其中我们看到 q~，即在 x = --to 处的栅极上的电荷，为 qNAxDLW，也就是 -q:LW。我们在第 9.2 节中没有得到 x g 或 4;; 作为栅极电压函数的表达式，因此我们现在需要这样做，以便看出 q G 如何随 VGS 变化，并计算 Cg,。为继续下去，我们求解 Eq, (9.5) 得到 [+(O)-+,]$$
\begin{array}{r l r}&{}&{\mathrm{~e~i t~i n t o~E q.~(9.11).~T h i s~y i e l d s~a~q u a d r a t i c~e q u a t i o n~i~}}\\ &{}&{\mathrm{p i n g~s o~y i e l d s}}\\ &{}&{q_{D}^{*}=-\frac{\varepsilon_{\mathrm{S i}}q N_{A}}{C_{\mathrm{o x}}^{*}}\Bigg(\sqrt{1+\frac{2{C_{\mathrm{o x}}^{*}}^{2}(\nu_{G S}-V_{\mathrm{F B}})}{\varepsilon_{\mathrm{S i}}q N_{A}}}-1\Bigg)}\\ &{}&{\mathrm{a d y~p o i n t e d~o u t~t h a t~}q_{G}=-q_{D}^{*}L W,\mathrm{~s o~w e~a r i v e~a t}}\\ &{}&{q_{G}=L W\frac{\varepsilon_{\mathrm{S i}}q N_{A}}{C_{\mathrm{o x}}^{*}}\Bigg(\sqrt{1+\frac{2{C_{\mathrm{o x}}^{*}}^{2}(\nu_{G S}-V_{\mathrm{F B}})}{\varepsilon_{\mathrm{S i}}q N_{A}}}-1\Bigg).}\end{array}
$$

$$
\begin{array}{r l r}&{}&{\mathrm{~e~i t~i n t o~E q.~(9.11).~T h i s~y i e l d s~a~q u a d r a t i c~e q u a t i o n~i~}}\\ &{}&{\mathrm{p i n g~s o~y i e l d s}}\\ &{}&{q_{D}^{*}=-\frac{\varepsilon_{\mathrm{S i}}q N_{A}}{C_{\mathrm{o x}}^{*}}\Bigg(\sqrt{1+\frac{2{C_{\mathrm{o x}}^{*}}^{2}(\nu_{G S}-V_{\mathrm{F B}})}{\varepsilon_{\mathrm{S i}}q N_{A}}}-1\Bigg)}\\ &{}&{\mathrm{a d y~p o i n t e d~o u t~t h a t~}q_{G}=-q_{D}^{*}L W,\mathrm{~s o~w e~a r i v e~a t}}\\ &{}&{q_{G}=L W\frac{\varepsilon_{\mathrm{S i}}q N_{A}}{C_{\mathrm{o x}}^{*}}\Bigg(\sqrt{1+\frac{2{C_{\mathrm{o x}}^{*}}^{2}(\nu_{G S}-V_{\mathrm{F B}})}{\varepsilon_{\mathrm{S i}}q N_{A}}}-1\Bigg).}\end{array}
$$

> 原图：![公式](assets/formula/p0265_f1.png)

$$
\begin{array}{r l r}&{}&{\mathrm{~e~i t~i n t o~E q.~(9.11).~T h i s~y i e l d s~a~q u a d r a t i c~e q u a t i o n~i~}}\\ &{}&{\mathrm{p i n g~s o~y i e l d s}}\\ &{}&{q_{D}^{*}=-\frac{\varepsilon_{\mathrm{S i}}q N_{A}}{C_{\mathrm{o x}}^{*}}\Bigg(\sqrt{1+\frac{2{C_{\mathrm{o x}}^{*}}^{2}(\nu_{G S}-V_{\mathrm{F B}})}{\varepsilon_{\mathrm{S i}}q N_{A}}}-1\Bigg)}\\ &{}&{\mathrm{a d y~p o i n t e d~o u t~t h a t~}q_{G}=-q_{D}^{*}L W,\mathrm{~s o~w e~a r i v e~a t}}\\ &{}&{q_{G}=L W\frac{\varepsilon_{\mathrm{S i}}q N_{A}}{C_{\mathrm{o x}}^{*}}\Bigg(\sqrt{1+\frac{2{C_{\mathrm{o x}}^{*}}^{2}(\nu_{G S}-V_{\mathrm{F B}})}{\varepsilon_{\mathrm{S i}}q N_{A}}}-1\Bigg).}\end{array}
$$

$$
\begin{array}{r l r}&{}&{\mathrm{~e~i t~i n t o~E q.~(9.11).~T h i s~y i e l d s~a~q u a d r a t i c~e q u a t i o n~i~}}\\ &{}&{\mathrm{p i n g~s o~y i e l d s}}\\ &{}&{q_{D}^{*}=-\frac{\varepsilon_{\mathrm{S i}}q N_{A}}{C_{\mathrm{o x}}^{*}}\Bigg(\sqrt{1+\frac{2{C_{\mathrm{o x}}^{*}}^{2}(\nu_{G S}-V_{\mathrm{F B}})}{\varepsilon_{\mathrm{S i}}q N_{A}}}-1\Bigg)}\\ &{}&{\mathrm{a d y~p o i n t e d~o u t~t h a t~}q_{G}=-q_{D}^{*}L W,\mathrm{~s o~w e~a r i v e~a t}}\\ &{}&{q_{G}=L W\frac{\varepsilon_{\mathrm{S i}}q N_{A}}{C_{\mathrm{o x}}^{*}}\Bigg(\sqrt{1+\frac{2{C_{\mathrm{o x}}^{*}}^{2}(\nu_{G S}-V_{\mathrm{F B}})}{\varepsilon_{\mathrm{S i}}q N_{A}}}-1\Bigg).}\end{array}
$$

> 原图：![公式](assets/formula/p0265_f1.png)

并将其代入式(9.11)。这得到一个关于4的二次方程；我们可以求解。求解得到 q; = -- - 1)(9.25)C&&Si qNA 我们已经指出 qG = -q;LW，因此我们得到 ESiqNA (I T - q G = L w T 1)(9.26)&Si qN/i C O X 这个表达式在此时并不特别具有启发性，但它确实向我们表明 q G 随 (VGS - Vm) 的平方根变化，这反映了耗尽区随 V G S 增大而增加。还要注意，当 VGS 等于 Vm 时，qG = 0，正如我们所知它必然如此（见图 9.3b）。使用式(9.21)计算 C,,,，我们发现在耗尽状态下 观察这个表达式，我们看到当 VGS =Vm 时 C,, 的值为 C:xLW，并且对于大于平带值的 VGS 会减小。从物理上讲，耗尽区宽度随着 VGS 增大到 Vm 以上而增加。由于存储电荷 q 和 -qg 的增量是从栅极和耗尽区边缘添加（和移除）的，该结构的电容随着 t 的有效宽度减小而减小

电容器（即 qg 与 -qg 之间的间隔）增大。进一步沿此思路推演，我们可以将该结构视为两个电容器——氧化层电容 L W C * 与耗尽区电容 ?X L W E S ~ / X D ——串联。从这一观点出发，我们必须有(9.28 a)(9.28 b)为了看出这与 Eq. (9.27) 中的表达式等价，我们回到 Eq.(9.25) 求 q; 并意识到 X D = ql;/qNA，于是我们有 当将此表达式代入 Eq. (9.28b) 时，我们得到 Eq. (9.27)。

MOS 电容器 255$$
x+Q_{p}^{*}
$$x+Q p *

我们已经说过，当 VGS 达到 VT 时，耗尽区宽度达到其最大值，并且对于任何超过 Vr 的 VGS，额外存储的电荷出现在氧化物-半导体界面处的反型层中。至此你应当意识到，这意味着 C,, 就是氧化层电容 W L C:x。为了正式看出这确实如此，参考 Fig. 9.3i；在那里我们看到 qb 现在是 - q i + Q&。使用 Eq. (9.16) 求 qk，我们有 q6 = WL(VGS - V T ) ~;, + Q(9.30)~T 并且我们立即看出，在阈值以上，C,, 由下式给出 Cgs(vGS > vr) = wLczx(9.31)总结这些结果并领会其意义的一种便捷方式，是将 C,, 作为 V& 的函数，在从平带值以下到阈值以上的一段电压范围内作图。对于 p 型硅上的 MOS 电容器，这种图的一个示例如 Fig. 9.6a 所示。（该图中的数值对应于本章前面示例中的那些数值。）正如与我们的模型一致，我们看到

$$
x+Q_{p}^{*}
$$

> 原图：![公式](assets/formula/p0266_f1.png)

对于低于 VFB 且高于 Vr 的偏置，C,, 为 WLC:,,，在图中我们简称为 Cox。对于 VFB 与 VT 之间的偏置（即当结构处于耗尽状态时），C,, 小于 Cox，并随 VGS 非线性减小。从图 9.6a 可以看出，测量 C,, 随 VGS 的变化可以获得大量关于 MOS 电容器的信息。首先，它为我们提供了 VFB 和 VT 的测量值。其次，根据水平区域中的 C,, 值（即根据 Cox），我们可以计算氧化层厚度 to（假设我们知道 so、W 和 L）。第三，根据耗尽区曲线的形状，我们可以估计 NA。或者，我们也可以根据 V, 与 VFB 之间的差值来估计 NA [见式 (9.14)]。在实践中，C,, 随 VGS 的变化曲线既不像图 9.6~ 中我们的理想曲线那样平坦，也不那样陡峭。问题在于，积累区和反型区中存储的电荷并非界面处理想的脉冲函数或 delta 函数；相反，它们分布在一个有限的（尽管

非常薄）层。因此，积累和反型中的 C,, 略小于 Cox。此外，阈值并不对应于表面状态的完全突变；相反，它是沿着连续（尽管尖锐）过渡的一个特定点，因此 C,, 在 VT 处的变化不是突变阶跃，而是更圆滑的阶跃。这种“真实”的 MOS 电容器 C-V 曲线如图 9.6b 中的实线所示；该图中的虚线曲线是来自图 9.6~ 的理想曲线。对图 9.6b 中实线进行建模和计算需要使用完整的 Poisson-Boltzmann 方程，即式(6.12b)，正如我们在处理 p-n 结时如果想要超越耗尽近似模型所必须做的那样。最后，我们应该考虑在衬底与 n+ 区之间施加固定反向偏置 VBS 对 C,, 的影响。（注意，这个 V' S 将是一个负量。）会发生几件事。首先，图上的平带点向左移动

[VBS I 因为我们现在测量的是相对于源极的栅极电压，而不是相对于衬底的。平带条件下栅极 G 与衬底 B 之间的实际电压与之前相同，但对应的 VGS 为 I ~ s I

t

I I

I I I l’vGS(v)I I I I I I I I I I I l l I I I I I I -2 2 1 0 -1 VFB VT(a)I I I I I I +VG,(V)I I -2 0 2 -1 1(4 图 9.6 类似于图 9.5 所示并在本章前面示例中使用的 MOS 电容器结构的电容-电压（C-V）曲线：(a) 在 V’S = 0 时，假设耗尽模型和 delta 函数反型层与积累层，C,, 与 VGS 的关系；(b) 同一结构上的“真实”C-V 曲线，显示实际中发生的曲线软化；(c) 在假设 VBS = -0.5 V 时，同一结构的 C,, 与 V ~ S（耗尽模型）的关系。[ (b) 和 (c) 中的虚线重复了 (a) 中理想的 VBS = 0 曲线。]$$
V_{\mathrm{F B}}=-(\phi_{\mathrm{A1}}-\phi_{p})-\mathcal{Q}_{I}^{*}\frac{t_{o}}{\varepsilon_{o}}
$$V F B =- A1 - p - Q I * t o o

![插图](assets/figure/p0267_g1.png)

![插图](assets/figure/p0267_g2.png)

$$
V_{\mathrm{F B}}=-(\phi_{\mathrm{A1}}-\phi_{p})-\mathcal{Q}_{I}^{*}\frac{t_{o}}{\varepsilon_{o}}
$$

> 原图：![公式](assets/formula/p0268_f1.png)

MOS 电容器 257 更小（即 V 为 VGB + V'S，而 VBS 为负）。第二，阈值点 G~向右略有移动，移动量为 [ Q b T ( V ~ s ) - Qb,(O)]/C&，如你参考式(9.20)所见，该式给出阈值处的 V G B，对应的 VGS 为 VGB - vSB，因此我们得到 VGS（在阈值条件下）= V& + 124p( - -Qbr(bs>t o(9.32)80 第三个变化是，在该 VGS 阈值下 C,, 的值比之前更小，因为此时阈值耗尽区宽度更大。这些变化在图 9.6 ~ 中很明显。9.5 MOS 结构中的离子与界面电荷 在总结我们的结果并进而转向场效应晶体管之前，我们必须稍微修改我们的图像，使其更一般化并更好地反映实际情况。在实践中我们发现，氧化物-硅界面处常常存在固定离子（即固定电荷）。如果晶圆在加工过程中受到沾污，其中也可能存在离子

氧化物本身。我们识别出三种不同类型的这种非理想电荷，即非本征电荷：界面电荷，以及固定和可动的氧化物离子。9.5.1 界面电荷 在氧化物-硅界面处发现的电荷，我们称之为界面电荷，通常为正，并且是多种原因的结果。少量界面电荷似乎是该界面固有的（或固有的）；其他的则来自制造工艺中的不完善；还有一些可能是有意引入以调整某些器件特性，正如我们稍后将看到的。无论如何，我们应当考虑到在该界面处存在一些固定带电离子的可能性。我们将此电荷称为QT，其单位为C/cm²。将这一固定界面电荷纳入我们在热平衡下通过MOS电容器的电势和净电荷图中，会将这些图修改为如图9.7所示。将图9.7a和b与图9.2相比较，我们看到现在氧化物上的电势降更小

左侧最外电极上的电荷减少至平衡状态以下，但耗尽区略宽，耗尽区电荷 ~ N A X D 已增加。当我们将该结构偏置到平带时，便得到图 9.7 ~和 d 所示的情形。跨过氧化物存在一个额外的电势降 - Q T t o / ~ o，平带电压被修正为 - + p ) - e;s(9.33)vFB =E O。Q; 的方便之处在于它是固定的，因此其效应与 VGB 无关，可以简单地叠加到我们前述

P ( 4 t

t I

I PQ t

在热平衡下，具有固定界面电荷密度 Q l 的 MOS 电容器在两种偏置条件下的净电荷分布和静电电势分布：(a 和 b) VGB = 0；(c 和 d) VGB = V'g。讨论之上。因此，界面电荷的存在将通过使用 方程 (9.33) 计算平带电压 Vm，并在我们的表达式中凡出现 Vm 之处均使用该值来完全计入。无需其他修改。例题。假设界面薄层电荷密度 QT 为 10l1 cm-2，或 1.6 x C/cm²。在我们前一个例题中考虑的 MOS 电容器中，该界面电荷会使平带电压和阈值电压偏移多少？讨论。偏移量为 - Q T t 0 / c o，或在此情况下约为 -0.12 V。因此平带电压将变为 -0.53 V，阈值电压将降至 +0.65 V。注意在本例中，如果界面电荷密度再高一个数量级，则阈

![插图](assets/figure/p0269_g1.png)

保持电压将变为负值，器件将从增强模式（见第 9.6.1 节）转变为耗尽模式。9.5.2 氧化物电荷 如果在工艺过程中不够小心，MOS 结构中的氧化物就可能被离子沾污，通常是带正电的离子，

MOS 电容器 259

使得 V FB 将被修改为。V FB =- m- p - 1 0 -t o V FB =V FB + total，其对齐值为$$
\begin{aligned}&\max\alpha_{O}=\max\alpha_{\mathrm{FB}-}-V_{\mathrm{FB}+})C^*_{\mathrm{ox}}\\&\tan\alpha_{\mathrm{FB}-}\tan\alpha_{\mathrm{FB}-}\tan\alpha_{\mathrm{FB}-}\tan\alpha_{\mathrm{FB}-}\end{aligned}
$$对齐 O = FB - -V FB + C * ox FB - FB - FB - FB - 对齐

这些离子的效应与界面电荷的效应非常相似。唯一的新要素是，由于它们并非全部处于同一平面内，它们对 I+B 的影响取决于它们在氧化物内的分布。假设其电荷密度分布由 po(x) 给出，单位为 C/cm3。在平带条件下，除了这一正氧化物电荷之外，栅电极上还会有一个负电荷，等于氧化物内电荷的总量。对该电荷分布积分两次，我们发现 VFB 将被修改为 vFB = - ( 4 m - + p ) - '1[I po(n)dx] dx -lo x(9.34)E 0 O 一般而言，像这样的分布氧化物电荷在实验上无法与界面电荷 QT 区分开，因为两者都表现为 Vm 的偏移。任何氧化物电荷都是有害的，但如果氧化物中的离子是可移动的，情况甚至更糟，对于二氧化硅中某些常见沾污离子（特别是钠离子）而言，在某些条件下就是如此。这类

$$
\begin{aligned}&that V_{\mathrm{FB}}will be modified to.\\&\quad V_{\mathrm{FB}}=-(\phi_m-\phi_p)-\frac{1}{\varepsilon}\int_{0}^{-t_o}\left[\right]\\&V_{\mathrm{FB}}=V_{\mathrm{FB}}+\mathrm{total}with values of\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0270_f1.png)

$$
\begin{aligned}&\max\alpha_{O}=\max\alpha_{\mathrm{FB}-}-V_{\mathrm{FB}+})C^*_{\mathrm{ox}}\\&\tan\alpha_{\mathrm{FB}-}\tan\alpha_{\mathrm{FB}-}\tan\alpha_{\mathrm{FB}-}\tan\alpha_{\mathrm{FB}-}\end{aligned}
$$

> 原图：![公式](assets/formula/p0270_f2.png)

这些离子的问题不仅在于它们的存在会导致较大的平带和阈值电压漂移，还在于该漂移是不稳定的，因为分布 po(x) 是不稳定的，所以 Vm 和 V, 会随时间和工作条件而漂移。诸如钠这类离子的迁移率可以为我们的优势所用，以开发一种诊断程序，通过以下方式测量这类可动电荷的总量。钠离子是最常见的氧化物沾污，会在电场的影响下移动，特别是如果样品被加热到几百度摄氏度。用于评估氧化物质量（即测量可动离子的总密度）的一种常用测量技术是电压应力测试。首先向保持在高温下的 MOS 测试结构的栅极施加正偏置，离子被漂移到氧化物-半导体界面；测量所得的平带电压并标记为 VFB+。然后施加负偏置，使得 t

氦离子漂移至金属-氧化物界面，测量得到的平带电压称为 Vm-。在第一种情况下，当所有可动氧化物离子都位于氧化物-硅界面时，它们对 Vm+ 的贡献为 -QL/C&，其中 QT 是氧化物中可动离子总面浓度。在第二种情况下，当所有离子都位于金属-氧化物界面时，它们对 VFB- 没有贡献。显然，我们可以由 VFB+ 与 &B- 之差计算 QT：Q; = ( V I - - &B+)C:~(9.35)工艺处理的目标是使 QL 为零，但当出现问题且氧化物受到沾污时，电压应力测量是识别可动离子沾污并评估问题严重程度的有用方法。9.6 MOS 电容器的类型 我们选择考虑制作在 p 型硅上的 MOS 电容器，但我们同样可以在 n 型硅上构建 MOS 电容器。必须对符号和极性做出适当改变，以考虑到现在施主取代了受主，并且空穴和电子的角色发生了反转。当制作在 p 型硅上时，MOS 结构被称为 n 沟道器件，而当器件体区为 n 型时，该结构被称为 p 沟道器件。在结束本章之前，我们将在此汇总本章所确定关键参数的表达式，并针对制作在 n 型和 p 型硅上的器件分别加以陈述。所关注的表达式分别是平带电压和阈值电压 VFB 和 V~(VCB)，以及反型层电荷密度 ~ ~(v cB )。9.6.1 n 沟道，p 型 Si 对于制作在 p 型硅上的 MOS 电容器，平带电压、阈值电压和反型层电荷密度分别由式(9.33)、(9.20)和(9.19)给出。将这些方程在此重复，在把式(9.18)代入式(9.20)并使用式(9.20)后，我们得到 si

将式(9,19)放大，4(9.36)我们限定 V C B 大于零。Q; 通常为正。如果在 V G B = 0 时氧化物-半导体界面未反型，则阈值电压将为正值，并且必须通过施加更大的正栅极电压（即 VGB > VT）来产生反型层或沟道。这种类型的器件称为增强型器件，因为需要施加栅极电压来增强沟道。然而，如果 V, 为负，则在栅极电压为零时将存在沟道。这种类型的器件称为耗尽型器件：必须施加栅极电压以消除沟道（即耗尽其中的载流子）。当然，后一种栅极电压必须为负。9.6.2 p 沟道，n 型 Si 对于制造在 iz 型硅上的 MOS 电容器，这些表达式在几个方面发生变化。NA 由 No 替代，+ p 由 & 替代，并且 V C B 必须小于零。界面电荷 QT 通常仍为正。这些表达式现在为(9.39

$$
\begin{array}{r l}&{\mathrm{3}_{\mathrm{~F/c m).}}^{t_{o}\mathrm{~o f~t h e~g}}}\\ &{\mathrm{r i e r~t v n e~o t}}\end{array}
$$注意，现在阈值电压 V, 小于平带电压 VFB。此外，栅极电压 V G B 必须小于阈值电压才能发生反型。事实上，整个状态序列是相反的：当 VGB > VFB 时发生积累，当 VFB > VG5 > V, 时发生耗尽，当 V G B < VT 时发生反型。也存在耗尽型和增强型 p 沟道器件。然而，在 p 沟道结构中，增强型器件具有负阈值电压，而耗尽型器件具有正阈值。9.7 总结 在本章中，我们介绍了第二种基本半导体器件结构，即金属-氧化物-半导体（MOS）电容器。我们描述了该结构的三种不同偏置条件——积累、耗尽和反型——并且我们将界定这些区域边界的偏置电压分别确定为平带电压和阈值电压。我们能够在

$$
\begin{array}{r l}&{\mathrm{3}_{\mathrm{~F/c m).}}^{t_{o}\mathrm{~o f~t h e~g}}}\\ &{\mathrm{r i e r~t v n e~o t}}\end{array}
$$

> 原图：![公式](assets/formula/p0272_f1.png)

在 MOS 电容器结构中的金属电极，会在 p 型衬底上诱导出 n 型层或“沟道”，并在 n 型衬底上诱导出 p 型沟道；并且我们可以通过施加到金属电极上的电压来控制该层的电导率，这正是该结构在场效应晶体管中有用性的关键，正如我们将在第 10 章中看到的那样。为了定量描述外加电压对 MOS 电容器的影响，我们发展了 p-n 结耗尽近似模型的 MOS 电容器等效模型，并获得了平带电压和阈值电压、耗尽区宽度、电荷和电场以及反型层电荷的表达式（总结于 9.6 节）；我们还将界面电荷对这些参数的影响纳入其中，并考虑了向偏置到反型的 MOS 电容器沟道施加偏置的情况。最后，我们注意到既有 n 沟道也有 p 沟道

el 器件，并为其开发了模型（总结于第 9.6 节）。习题 9.1 给定一个制作在硅上的 MOS 电容器，并已知其平带电压 VFB 为 +1 V，其阈值电压 V - 为 3 V。还已知栅极绝缘体的厚度 to 为 800 %，（8 × 10⁻⁶ cm），且 = 3.9（εo = 3.5 × F/cm）。(a) 硅的载流子类型是 n 型还是 p 型？(b) 当 VGB 为 0 V 时，氧化物-硅界面的条件是什么？(c) 在什么 VGB 范围内，硅表面处于所谓的耗尽状态，既未积累也未反型？$$
{)\mathrm{~W h a t~i s~t h e~}}}\\ {{\mathrm{c m}^{2}/\mathrm{V}\cdot\mathrm{s}?}}\\ {{\mathrm{t h e r e~i s~a~n o s i}.}
$$(d) 该电容器被偏置到 ~ VGB - V，l = 3 V，且氧化物-硅表面发生反型。(i) 反型层中的薄层电荷密度是多少？(ii) 该层的薄层电阻是多少？假设电子迁移率为 1000 cm²/V·s，空穴迁移率为 500 cm²/V·s。回想薄层电阻定义为方形材料片的两侧间电阻，其单位为欧姆每方。(e) 另一个 MOS 电容器与第一个相同，只是其氧化物被 10¹⁶ cm⁻² 钠离子 Na+ 沾污。(i) 氧化物中每 cm² 的总电荷是多少？(ii) 在平带条件下，画出整个结构中的净电荷分布 p(x) 草图。假设没有界面电荷 Ql。(iii) 该电荷的存在使平带电压改变了多少？9.2 考虑一个类似于图 9.2 中的 MOS 电容器结构，但制作在 n 型 Si 衬底上，其中 no = 5 × 10¹⁶ cm⁻³，氧化层厚度为 200 Å，假设

$$
{)\mathrm{~W h a t~i s~t h e~}}}\\ {{\mathrm{c m}^{2}/\mathrm{V}\cdot\mathrm{s}?}}\\ {{\mathrm{t h e r e~i s~a~n o s i}.}
$$

> 原图：![公式](assets/formula/p0273_f1.png)

设界面态密度初始为零，栅极金属与本征硅之间的静电势差为 0.6 V。(a) 平带电压是多少？（取栅极为电压的正参考。）(b) 阈值电压是多少？(c) (i) 当栅极电压超过阈值 5 V 时，反型层中的薄层电荷密度是多少？(ii) 假设 ph = 300 cm²/V s，该电荷层的薄层电阻是多少？(d) 如果存在 1.6 x C/cm² 的正界面态电荷密度，平带电压和阈值电压将是多少？9.3 考虑图 9.5 中的 MOS 电容器，并假设 VSB 为 +2 V。还假设该结构中的其他尺寸和掺杂浓度与第 9.2.4 节示例中的相同。(a) 在阈值处及阈值以上，穿越耗尽区的静电势变化是多少？这与 VSB 为零时的值有何不同？（参见该示例。）(b) 耗尽区宽度 a

高于阈值？(c) 阈值电压 (i) 相对于端子 B 和 (ii) 相对于端子 N 分别是多少？(d) 当栅极电压超过阈值 2 V 时，反型层中的薄层电荷密度是多少？(e) 平带电压是多少？9.4 考虑将问题 9.2 中的 MOS 结构用于类似图 9.5 所示的器件中，并假设 VBS 为零。栅电极面积为 0.1 cm²，(a) 求栅极上的总电荷 q ~ 作为 VGS 在 -5 V 5 VGS 5 +5 V 范围内的函数表达式。画出并标注你的结果。(b) 求栅源电容 ~ ~ G / ~ V G S 在同一范围内作为 V G ~ 的函数表达式。画出并标注你的结果。9.5 如果第 9.2.4 节示例中的 MOS 结构是在 No = 2.5 X lo” cm-3 的 n 型衬底上而不是在 p 型衬底上制造的，平带电压和阈值电压会是多少？

MOS 电容器 263

t0 图 P9.7

 1 -2.0 -1.0 证明: 证明:10.0

![公式 - 1.0 - 2.0](assets/formula/p0274_f1.png)

9.6 一个 n 沟道 MOS 电容器，其栅极氧化层厚度为 600-81（6 × cm），E，~ = 4，在硅-氧化物界面处被 1O1O cmd2 固定正离子沾污。(a) 阈值电压 V，变化多少？(b) V，是增大还是减小？从物理上解释你的答案。9.7 假设 MOSFET 的氧化物中存在均匀密度 N 的正离子，如图 P9.7 所示。(a) 证明由该电荷引起的阈值电压变化的表达式为(b) 钠离子 Na+ 的密度 N 为多少时，会引起 AV，= -0.5 V？假设 t o =1000 A。使用 El. = 3.9。(c) 如果 0.5 V 的阈值偏移足以毁坏某个 MOS 电路，那么一块食盐晶体（边长 0.1 mm 的立方体）能毁坏多少片 3 in. 直径的晶圆？假设 Na+ 离子均匀分布在覆盖晶圆整个表面的 1000- t - 2.0 - 1.0 图 P9.8 1 0.8 I I 0 1.o VGS (v)I E 2.0

MICROELECTRONIC DEVICES AND ClRCUlTS

厚氧化层中。注：NaCl 的密度为 2 ×10^{?}molecules/cm3。9.8 某个特定 MOSFET 在 VDS 和 vgs 均等于 0 V 时测得的栅极与源极之间的电容-电压关系如图 P9.8 所示。该器件的栅极尺寸为 20 prn ×10⁰ pm。利用这些数据回答以下问题：fa) (i) 阈值电压 VT 是多少？(ii) 平带电压 V，是多少？(b) 氧化层厚度 to 是多少？fc) 最大耗尽区宽度 XD，是多少？(d) (i) 衬底的载流子类型是 n 还是 p？(2) 衬底的净掺杂浓度是多少？提示：使用 Eqs. (9.12) 和(9.14)（或它们对 n 型衬底的等价形式）将 V，- V，表示为 X D ~和衬底净掺杂的函数。你已从 c 部分知道 XOT，因此可以解出净掺杂。(e) 栅极金属相对于本征硅的静电势 4m 是多少？


