---
book: "Device Electronics for Integrated Circuits"
code: "DEVIC"
chapter: "Chapter 5 Currents in pn Junctions"
sid: "9"
start_page: 118
---

## Chapter 5 Currents in pn Junctions

> 页码 118–143

5.1 连续性方程

5.2 产生与复合

局域态：俘获与发射 Shockley-Hall-Read 复合 t 过剩载流子寿命 5.3 pn 结的电流-电压特性 少数载流子密度的边界值 理想二极管分析 空间电荷区电流 t 异质结 t 5.4 电荷存储与二极管瞬态 少数载流子存储 5.5 器件建模与仿真 集总元件模型 分布式仿真 5.6 器件 集成电路二极管 发光二极管 小结 习题 到目前为止，我们考虑的是反偏 pn 结，在其两端，在施加电压超过结击穿电压之前，只有很小的电流流过。因此，我们尚未考虑低偏置下的电流流动。相反，我们把注意力集中在 pn 结处多数载流子转移的势垒上，以及随着施加电压变化时耗尽区宽度的变化。本章的主要主题是在正偏和反偏下穿过 pn 结的电流流动。详细的未

![公式 -q -q](assets/formula/p0117_f1.png)

理解这一主题不仅对于深入认识结型二极管的行为很重要，而且对于掌握结型晶体管工作的基础也很重要。作为分析电流流动的第一步，我们推导自由载流子的连续性方程，该方程考虑影响半导体内部无穷小体积中载流子数量的各种机制。为了建立该方程中的重要项，这些项解释了产生和复合过程，有必要比第1章更详细地考虑若干基本物理过程。在推导出处理产生和复合的连续性方程之后，5.1 连续性方程我们将能够表征偏置下pn结准中性区中的少数载流子分布。我们将详细考虑两种特别简单的pn结情形的解，并进行所谓的理想二极管分析。然后，为了r

将这个结果与实际硅二极管联系起来，我们将讨论空间电荷区中的产生和复合。然后，为稳态电流-电压关系建立的物理模型将帮助我们考虑电荷存储和二极管瞬态。最后，我们评估pn结在集成电路中的作用，并在结论部分对理论给出一个实用的视角。5.1 连续性方程 为了讨论pn结中的电流流动，我们写出一个方程，它基本上说明了自由载流子流入和流出空间中一个无限小体积的通量。这样的连续性方程既可以针对半导体中的多数载流子写出，也可以针对少数载流子写出。半导体中少数载流子连续性方程的解在许多实际器件应用中具有特别重要的意义。为了推导电子的一维连续性方程，我们考虑位于x处、厚度为dx的无限小薄片（图5.1）。数量

切片中的电子可以通过流入该体积的净流以及切片中的净载流子产生而增加。电子增加的总体速率等于以下各项的代数和：(1) 流入该切片的电子数，减去 (2) 流出的电子数，加上 (3) 电子产生的速率，减去 (4) 电子复合的速率。前两项可通过将切片两侧的电流除以一个电子上的电荷得到；目前我们将后两项分别记为 G 和 R。切片中电子数的变化率于是为 an A dx = (In(X) _ In(x + dx))A + (G - R )A dx(5.1.1)at -q -q n n I n (x)CD Ee R 图 5.1 电子密度在厚度为 dx 的无穷小切片中的增加 0 In(x +dx)与流入该切片的电子净流以及产生超过 x +dx 复合的量有关。

第 5 章 pn 结中的电流

其中 A 是切片的横截面积，Gn 和 Rn 表示每单位体积的电子产生和复合速率。将右侧第二项展开为泰勒级数，aln In(x + dx) = In(x) + -dx + (5.1.2)ax 我们推导出电子的基本连续性方程 an 1 aln at = q a; + (G n - Rn)(5.1.3a)类似的连续性方程也适用于空穴，只是由于空穴所伴随的电荷，方程 5.1.3a 右侧第一项的符号要改变 ap 1 alp at = -qa; + (Gp - Rp)(5.1.3b)为了得到可求解的方程，我们必须把方程 5.1.3 右侧的各量同载流子密度 n 和 p 联系起来。对于电流项，这是直截了当的，因为 In 和 lp 已在方程 1.2.21 和 1.2.22 中用载流子密度表示。将这些方程代入后，我们得到 an an(x)a2n(x)a~(x)-= I'-nn(x) -- + I'-n~(x)-- + Dn ~+ (Gn - Rn)(5.1.4a)at ax ax ax- 以及

![公式 ---------------------~~----~-------- ~ In(x + dx) = In(x) + ](assets/formula/p0118_f2.png)

![公式 ----------------------~----~~--------- Ev at = q a; + (G n -](assets/formula/p0118_f3.png)

![公式 at = -qa; + (Gp - Rp)](assets/formula/p0118_f4.png)

![公式 - = I'-nn(x) -- + I'-n~(x)-- + Dn ~ + (Gn - Rn) ax- = -I'- p](assets/formula/p0118_f5.png)

![公式 --](assets/formula/p0118_f6.png)

∂p/∂t = -μ_p ∂(pE)/∂x - p ∂(pE)/∂x + D_p ∂²p/∂x² + (G_p - R_p) (5.1.4b)

注意，我们假设迁移率 μ 和扩散系数 D 不是 x 的函数。尽管这一假设在许多重要情况下并不成立，但主要的物理效应已包含在方程 5.1.4 中，更精确的表述可通过数值模拟来考虑。如果所考虑区域内的电场为零或可忽略，则方程 5.1.4 右侧的前两项可以忽略，分析将大大简化。即使电场不可忽略，方程 5.1.4 中的某些项也可能不重要。例如，如果电场恒定，则每个方程中的第一项消失。正如我们在第 4.1 节中所看到的，在指数级掺杂的半导体中存在恒定电场。很少有必要处理方程 5.1.4 的全部复杂性。在我们

求连续性方程的具体解。连续性方程（方程 5.1.4）是偏微分方程，因为它们是时间和位置的函数。因此，它们有无穷多个解，其中某一个解适用于给定的问题，因为它满足边界条件和初始条件。例如，如果我们关注稳态解，连续性方程就简化为常微分方程。在这种情况下，方程左侧的时间依赖项消失，只剩下与位置相关的导数。5.2 产生与复合 为了用自由载流子密度来表述产生与复合的正确表达式，我们需要在第一章讨论之外进一步发展半导体物理学。在第一章中，我们注意到电子可以被热能激发，从 5.2 产生与复合 —+— Ee E, — ~

图5.2 自由载流子可通过四种过程与局域态相互作用：¹电子俘获、²电子发射、³空穴俘获和⁴空穴发射。所示的局域态为受主型，位于禁带内的能量Et处。从价带到导带，在价带中留下一个空穴。空穴和电子均可对导电作出贡献。在热平衡下，该产生率等于逆过程的速率——电子直接转移到价带位置。这些过程描述了自由载流子产生与复合的一种方式；然而，产生-复合还可通过其他过程发生。直接跃迁发生在价带与导带之间，存在于所有半导体中。直接跃迁是许多化合物半导体中最重要的产生-复合机制，例如砷化镓（GaA

s) 和磷化铟 (InP)，由元素周期表第 III 族和第 V 族的元素组成。然而，在硅和锗中，晶体结构的细节使得直接跃迁不太可能发生，除非存在极高密度的空穴和电子。在硅和锗中，导带中最低能量的电子具有非零“动量”。由于价带顶的空穴确实具有零动量，因此在不发生晶格（声子）相互作用的情况下，同时守恒能量和动量的直接跃迁是不可能的。因此，在硅或锗中，跨越禁能隙的直接跃迁需要三个粒子同时相互作用：电子、空穴以及代表晶格相互作用的声子（参见第 1.2 节）。三粒子相互作用的可能性远低于两粒子相互作用，例如自由载流子与声子之间的相互作用，如果存在局域化的合

我们可以将能量态视为电子或空穴能够发生跃迁的态。在实践中，由于晶体中原子错位引起的晶格缺陷，或者更常见的是由于杂质原子，在 Ev 和 Ee 之间的能量处总是存在局域态。此外，它们总是以足够的数量存在，从而主导硅和锗中的产生-复合过程。这些局域态充当踏脚石。例如，在一次复合事件中，电子从导带落入一个我们逻辑上称为复合中心的态，*然后进一步落入价带中的一个空态，从而与一个空穴复合。局域态：俘获与发射自由载流子可与局域态相互作用的四种过程如图 5.2 所示。该图显示了禁带内能量 Et 处密度为 Nt 的态。所示的态是受主型——也就是说，空时为中性，而带负

在充满时呈受主型——但所描述的过程也适用于施主型态。* 由于这些态作为自由载流子的产生或复合的中间位置而对称地起作用，它们被恰当地称为产生-复合中心。然而为简洁起见，通常简称为“复合中心”。',

第5章 pn 结中的电流

在第一个过程，即电子俘获中，一个电子从导带落入一个空的局域态。该过程发生的速率正比于导带中电子的密度 n、空局域态的密度，以及一个电子经过某个态附近并被该态俘获的概率。空局域态的密度由其总密度 Nt 乘以一减去它们被占据的概率 f(Et) 给出。当热平衡适用时，f 就是 fD'，即由式 1.1.18 给出的费米函数。在非平衡情况下，f 不同于 fD'，但对于本讨论我们无需进一步指定它。一个电子被局域态俘获的单位时间概率由电子的热速度 Vth 与一个称为俘获截面 Un 的参数的乘积给出。俘获截面描述了局域态俘获电子的有效性。该乘积 VthUn

可被可视化为一个具有截面 Un' 的粒子单位时间内扫过的体积。如果局域态位于该体积内，电子就会被其俘获。俘获截面通常针对给定类型的局域态通过实验确定。对于金或铁，有效复合中心的典型尺寸约为 to- 15 cm² [1]。异常大的截面 to- 1O cm² 则与铍相关 [2]。综合上述讨论的各个因素，我们将局域态对电子的总俘获速率写为(5.2.1)第二个过程是电子俘获的逆过程：即电子发射。电子从局域态发射到导带的发生速率由被电子占据的态密度 N,J(Et) 与电子发生该跃迁的概率 en 的乘积给出。(5.2.2)发射概率可以用方程 5.2.1 中已经定义的各量来表示，通过

考虑在热平衡极限情况下的俘获率和发射率。在热平衡时，载流子的俘获率和发射率必须相等，概率函数 f(E) 由费米函数 fD(E)（式 1.1.18）给出。因此，我们可以写出(5.2.3)和(5.2.4)式 5.2.4 的右侧可用于在式 5.2.2 所描述的一般情况下替代 en。由式 5.2.4 可见，当定域态的能量更接近导带时，电子从该定域态的发射变得更可能，因为此时 Et - Ei 更大。相应的关系描述了定域态与价带之间的相互作用。例如，第三个过程，即空穴俘获，正比于被电子占据的定域态密度 Nr!(Et)、空穴密度以及跃迁概率。该概率随后可由空穴热速度 Vth 与俘获截面 u 的乘积来描述

空穴被局域态。因此，(5.2.5)5.2 产生与复合第四个过程，空穴发射，描述电子从价带激发到空局域态。通过与电子发射类似的论证，空穴发射由(5.2.6)给出。考虑热平衡情况，对于该情况 r3 = r4，空穴的发射概率 ep 可以用 up 表示，并由(5.2.7)给出。类似于方程 5.2.4，当局域态的能量接近价带边时，空穴从局域态发射到价带的概率变得大得多。在利用方程 5.2.1、5.2.2、5.2.5 和 5.2.6 来研究通过 Et 处的局域态在价带与导带之间相互作用的动力学之前，有必要定性地考虑它们所代表的物理。首先，我们认识到在热平衡时 rl = r2 且 r3 = r4，因为热平衡要求

每个过程都被其逆过程平衡。当我们处于非平衡情形时，rl =1= r2 且 r3 =1= r4'。为了理解这些速率，具体设想 n 型半导体中的空穴数突然增加到高于其热平衡值。这导致 r3 增大。这种速率增大的效果是使 r4 和 rl 增大（二者都消除 Et 处的空穴）。如果大多数空穴通过 rl 从 Et 消失，它们会从导带中移除电子，而这些局域态就是有效的复合中心。如果空穴主要因 r4 的增大而从 Et 能级被移除，它们会返回价带，而这些位置就有效地充当空穴陷阱。给定的局域态通常只以一种方式有效：要么作为陷阱，要么作为复合中心。如果它靠近带隙中央，它很可能是一个有效的复合中心；如果它更靠近带边，它很可能是一种载流子陷阱，而

比复合中心更重要。在下一节中，我们将更详细地考虑复合中心的作用。Shockley-Hall-Read 复合 t 通过局域态或复合中心描述产生和复合的方程最初由 Shockley 和 Read [3] 以及 Hall [4] 推导得出，该过程通常称为 Shockley-Hall-Read（或 SHR）复合。根据 SHR 模型，当半导体中发生非平衡时，复合中心中电子和空穴的总布居数不会受到很大影响。这种近乎恒定的布居数的原因是，复合中心会迅速俘获多数载流子（它们周围有很多），但必须等待少数载流子的到来。因此，无论是在热平衡条件下还是在非平衡条件下，这些态几乎总是充满多数载流子。为了说明这种行为，考虑一个典型例子：受主型复合

复合中心在 n 型半导体中。在热平衡时，费米能级靠近 Ec，因此高于复合中心的能量。所以，它们几乎全部被电子填充，且 r1 和 r2 都远大于 r3 或 r4。当低水平激发扰动平衡时，空穴和电子数量等量增加，电子浓度仅变化一小部分，而空穴浓度变化很大一部分。在这种情况下，r1 只需略微超过 r2，即可适应由 r3 表示的空穴俘获速率增加。因此，局域态的布居几乎保持恒定，而净速率 r1、r2、r3、r4 中，

第5章 pn 结中的电流

电子俘获 r1 - r2 等于这些态对空穴的净俘获速率。这些净速率反过来正是我们用符号 U 定义的净复合速率。U ≡ Rsp - Gsp = r1 - r2 = r3 - r4 (5.2.8) 其中下标 sp 代表自发，即仅对偏离热平衡作出响应的复合和产生。* 将 r1 至 r4 的表达式代入式 5.2.8，我们可以消去 f 并解出 U，得到 NtVthUnUp(pn - nf) (5.2.9a) U = (Ei - EI)][(E/ - E;)] up P + n; exp[+ Un n + n; exp kT kT (pn - nf) (5.2.9b) 7 no p + n; exp[(E; - EI)](E/ - E;)]r + 7 po n + n; exp kT kT 其中 7110 = (N/VthUn)-J，7po = (N/V/hUprl。式 5.2.9 表明，如果 pn 乘积超过 nf，则 U 为正，存在净复合。如果 pn 乘积小于 n1，则符号改变，存在净产生。项 (pn - n;) 表示非平衡条件下自由载流子布居的恢复“力”。U 对 t 的依赖关系

![公式 __ --------liI~l.O ---_. U == Rsp - G,p = r, - 1'2 = 1"3 -](assets/formula/p0120_f1.png)

![公式 (Ei - EI)] (E/ - E;)] U = + Un n + n; exp / (pn - (E; - EI)]](assets/formula/p0120_f2.png)

![公式 (E/ - E;)] = [ p + n + 2n; cosh](assets/formula/p0120_f3.png)

![公式 where n' = p'.*](assets/formula/p0120_f4.png)

通过考虑电子和空穴俘获截面相等的情况，可以更容易地理解方程5.2.9中复合中心的能级。对于 up = Un == uo，我们可以定义 70 == (N/V/hUo)-1，因此，(pn - n7)U(E/ - E;)](5.2.10)= [p + n + 2n; cosh kT 70 复合中心能级的依赖关系包含在方程5.2.10的双曲余弦项中。该项关于 E/ = E; 对称，反映了中心对空穴和电子俘获的对称性。分母在 E t = E; 处取最小值，因此对于能量接近带隙中间的复合中心，U 最大。在图5.3（实线曲线）中，对于 n 型半导体中复合的一个合理情况，已根据方程5.2.10绘制了归一化到其最大值的 U 与 (E/ - E;)/kT 的关系。该图使用的条件为：p < n，n = 1016 cm- 3，(pn - n7) = 1.5 X 1031 cm- 6，且 70 = 10^{-7} s。我们很快会发现 t

这些值在正向偏置 pn 结附近的准中性区是合适的。作为方程 5.2.10 的第二个例证，图 5.3（虚线曲线）示出了涉及产生的情形下 U（归一化至其最大值）对 (E/ - E;)/kT 的依赖关系。同样，方程 5.2.10 中其他各项均采用了合理的数值：(pn - nT) = -2.1 ×10²⁰ cm-6，其中 p 和 n 均远小于 n;，且 70 ==10^{-7} s。这些条件可能适用于反向偏置下 pn 结耗尽区中心附近的区域。图 5.3 中勾勒的结果表明，与未耗尽区中的复合相比，耗尽半导体中产生的情形下速率 U 对复合中心能量的依赖更为显著。出现这种行为是因为当所有载流子* 与自发复合相反

产生和产生跃迁是由激励引起的，例如由辐射源引起。5.2 产生与复合__ —liI~l.O — VIVo, 1'1, I I 0.8 I I I 1 I 1, 10.6 I 1, 1,,,, I 0.4 I I 1 I\I 0.2\, I\I/'""o -8 -4 8 4(Et - EykT --- 图 5.3 复合率（实线）与产生率（虚线）作为复合中心能量 Et 与本征费米能级 E; 之差的函数。这些曲线已按 E, = E; 时的速率归一化，并使用式 5.2.10 及文中列出的数值绘制。密度很小。然而，在产生或复合中，最有效的复合中心具有接近 E; 的 E/。作为实际例子，金和铜会产生两个有效的复合中心。这些元素在硅中的 (Et - E;) 值分别为 0.03 和 0.01 eV [5]。若干元素在硅中的能级见表 lA。式 5.2.9

而 5.2.10 是 SHR 复合分析的主要结果。它们表明，U，即通过复合中心的净复合率，是自由载流子密度以及复合位点特定性质的函数。对于特定问题，这些方程通常可以简化。基于这些方程对材料和器件行为的预测已普遍得到实验证实。过剩载流子寿命为了理解净复合率 U 的物理意义，我们考虑一个无电流流动的半导体，其中热平衡因突然产生等量的过剩电子和空穴而受到扰动。随后，随着半导体回到热平衡，这些过剩载流子自发衰减。对此情形，连续性方程（方程 5.1.3）的解给出了过剩电子密度随时间变化的关系。我们在一个经常满足的假设下考虑此问题

在实践中已证明：平衡态的扰动对应于低水平注入。在此条件下，外部扰动不会明显改变总自由载流子密度使其偏离平衡值。若将额外注入的电子密度称为n'，额外空穴密度称为p'，则低水平注入意味着n'和p'均远小于(no + Po)，其中no和Po代表半导体中载流子的热平衡密度。根据这些定义，n' == n - nv，p' == p - PO'，其中n' = p'。**因为电子和空穴密度以相同速率增加或减少，所以过剩密度n'和p'彼此相等。

![公式 -(no + po)n' = G - R = - V = -,----------,::-------,::-:---](assets/formula/p0121_f1.png)

![公式 n'(t) = n'(O) exp (-t/Tn ) (Et - Ei)] no + Po + 2nicosh T = ](assets/formula/p0121_f2.png)

![公式 V=-](assets/formula/p0121_f4.png)

![公式 -=--+-](assets/formula/p0121_f5.png)

~~r~~第5章 pn 结中的电流 如果 Un = Up，则复合率 V 由式 5.2.10 给出，连续性方程 5.1.3a 可写为 dn'-(no + po)n'-= G - R = - V = -,—,::—,::-:---(5.2.11)(no + Po + 2ni cosh [Et:T Ei ])TO dt 求解 n'，我们发现过剩载流子密度随时间指数衰减：n'(t) = n'(O) exp (-t/Tn )(5.2.12)其中寿命 Tn 由下式给出[(Et - Ei)]T =no + Po + 2nicosh kT TO(5.2.13)(no + pJ n 正如我们在上一节中指出的，为使复合中心有效，项(Et - EJ 相对较小，因此，式 5.2.13 分子中的第三项与前两项之和相比可忽略不计。式 5.2.13 于是简化为(5.2.14)以及 n'V=-(5.2.15)T"式 5.2.14 表明，在低水平注入下，通过复合中心的复合，过剩载流子寿命与多数载流子浓度无关。我们可以理解这种行为

![公式 - = cN~](assets/formula/p0121_f3.png)

![公式 V=-](assets/formula/p0121_f4.png)

![公式 -=--+-](assets/formula/p0121_f5.png)

从物理上考虑复合过程的动力学。例如，在 p 型半导体中，大多数复合中心没有电子，因为 Ef < Et（假设陷阱靠近带隙中央）。因此，复合过程受限于从导带俘获电子。一旦电子被复合中心俘获，价带中众多空穴中的一个就会迅速被俘获。因此，复合过程中的限速步骤是复合中心对少数载流子的俘获；这对多数载流子布居不敏感。少数载流子寿命可能变化很大，取决于半导体中复合中心的密度和类型。对于诸如辐射探测器之类需要少数载流子具有长寿命的器件，特别的处理可以得到寿命为毫秒或更长的硅。对于集成电路，典型值范围从几分之一微秒到数百

微秒。俄歇复合。在上一节中，我们讨论了Shockley-Hall-Read复合，其中过剩载流子通过中间中心相互作用而复合。一个过剩载流子被俘获在该中心，直到一个相反导电类型的载流子与该中心相互作用，两个载流子复合。SHR复合中心在低至中等载流子浓度下占主导地位，因为载流子更可能与这些中心相互作用，而不是与低浓度的可移动载流子相互作用。5.2 产生与复合然而，在高载流子浓度下，电子和空穴的直接相互作用可导致俄歇复合。* 在俄歇复合中，导带中的一个电子落入价带中的空态（空穴）。这一跃迁所发射的能量被另一个载流子吸收，这也有助于保持动量守恒。俄歇复合是雪崩对产生过程的逆过程，该过程讨论

如第 4.4 节所述，其中入射载流子的能量和动量产生一个空穴和一个电子。俄歇复合需要三个载流子：复合的电子和空穴，以及能量转移到的载流子。要发生俄歇复合，三个载流子相互作用的概率必须足够高；因此，它仅在重掺杂材料中或存在大量过剩载流子时才可能发生。在 n 型材料中，两个电子和一个空穴相互作用，而在 p 型材料中，两个空穴和一个电子相互作用。由于涉及两个多数载流子，复合率 V 与多数载流子浓度的平方成正比。俄歇复合率 VA 由下式给出：VA = R4 - GA = cnn(pn - nf) + cpp(pn - n;)(5.2.16)其中 Cn 和 el ) 是俄歇复合系数。俄歇寿命的倒数可写为 - 1.,= cN~(5.2.17)TA n a 用于重掺杂中的电子复合

ped p 型材料。硅中电子的系数 Cn 约为 1×10⁻³¹ cm⁻⁶ S⁻¹。n 型材料中空穴的俄歇寿命约为 p 型材料中电子寿命的二分之一到三分之一。考虑 SHR 和俄歇复合的有效寿命 T，是两种过程复合率之和，因此 1/τ = 1/τ_SHR + 1/τ_A (5.2.18)。由于 n 型区域通常比 p 型区域掺杂更重（例如双极晶体管的发射极或 n 沟道 MOSFET 的源极和漏极区域），俄歇复合在 n 型材料中通常更为重要。表面复合。至此，我们考虑的是均匀分布在整个半导体材料体内的产生-复合中心。如第 3.5 节所述，半导体表面可以是大量额外定域态所在的位置，这些定域态的能量位于禁带之内。钝化层的存在

在半导体表面之上的二氧化硅层，正如平面工艺制造的器件中通常那样，会束缚许多原本会贡献表面态的键，并保护表面免受外来原子影响。钝化氧化物可以将表面态密度从约 1015 cm-2 降低到小于 1011 cm-2。然而，即使表面被钝化，表面态仍会在体内中心之外提供产生-复合中心。由于许多实际半导体器件的特性受到表面产生和复合的影响，因此进行简要讨论是合适的。表面产生-复合的动力学与针对体内中心所考虑的情况类似，但有一个重要例外。虽然我们考虑了体内中心的体积*密度 NrCcm-3)，但我们必须讨论表面中心的面积密度 Nst(cm-2)。* 尽管 Nst 表面中心可以分布在几个原子层的厚度内，但半导体表面附近定义不明确的微观结构使得用位于表面的等效态数来描述是有用的。我们可以写出表面单位面积复合率 Us 的表达式，类似于 方程5.2.9：Us = l(Ei - Est)] l N"vth(Jl/(Jp(Ps n, - n~)

*以物理学家 P. Auger 命名，读作“oh-zhay”。

~:.,"第 5 章 Currents Inpn JUNCTIONS

![公式 Us = l + (Tn ns + n; exp](assets/formula/p0122_f1.png)

![公式 (p,n s -](assets/formula/p0122_f2.png)

我们在第3章中看到，半导体的表面通常处于与体区不同的电势，因此表面载流子浓度可能不同于中性体区中的值。即使在氧化物钝化表面的情况下，半导体表面附近通常也会形成一个空间电荷区，如图5.4所示，针对p型硅。如第2章所述，氧化物-硅界面处的掺杂剂分凝使硅表面比体区p型更弱或n型更强。如果我们假设pn乘积在整个空间电荷区中保持恒定，则表面处的乘积psns可以用空间电荷区中性边缘处的量表示：p,n, = pp(xd)np(xd) = Nanp(Xd)(5.2.21)在p型半导体中。** 于是式5.2.20可以写为Nal np(xd) - npoJ Na Us = N,tVth(J ((5.2.22)) = NstVth(T () n;,(xd)Ps + ns + 2n; p, + ns + 2nj 其中我们假设Elf = E j • 在式5.2.22中我们

![公式 Us = l + (Tn ns + n; exp](assets/formula/p0122_f1.png)

![公式 (p,n s -](assets/formula/p0122_f2.png)

![公式 Ps + ns + 2n; p, + ns + 2nj](assets/formula/p0122_f3.png)

已用表面空间电荷区内部边界处少数载流子（电子）浓度对其平衡值的偏离 n~ 来表示表面复合率 Us。

式 5.2.22 右侧 n~ 的系数通常定义为一个参数 s，它描述表面复合过程的特性：

s = NstVth(T ((5.2.23))

P, + ns + 2n; s 的值取决于表面产生-复合中心的物理性质和密度以及表面电势。如果表面区域是

“ 密度 N” 表示作为产生-复合位点有活性的界面陷阱态。这些态将在 8.5 节进一步讨论。** 下标 l' 和 n 通常分别用于表示 p 型和 n 型材料中的载流子浓度。

5.2 产生与复合

(a)

o 距离(b)

图 5.4(a) 覆盖有钝化氧化物的 p 型硅表面附近的能带图示意图。(b) 表面附近的空穴密度。

![公式 Us = l + (Tn ns + n; exp](assets/formula/p0122_f1.png)

![公式 (p,n s -](assets/formula/p0122_f2.png)

![公式 P, + ns + 2n;](assets/formula/p0122_f4.png)

耗尽可动载流子，n 和 Ps 很小，s 很大。如果表面呈中性，则 Ps ~ No；s 很小，并由(5.2.24)给出，其中下标 0 表示表面与体区处于相同电势；即表面区域呈中性。s 对表面电势的依赖关系在硅集成电路中很重要。s 的量纲为 cm s -1，因此 s 被称为表面复合速度，尽管它与实际的速 度并无直接关系。通过将式 5.2.24 与式 5.2.14（少子寿命）进行比较，可以获得对 s 的物理解释；s 与过剩载流子在表面复合的速率有关，正如 1/ T 与它们在体区中复合的速率有关一样。 示例 表面复合速度 一块室温下电阻率 Pn = 0.025 D-cm 的 n 型硅晶圆，通过一层钝化层 Si02 被照射，使得空穴和电子密度超过 th

![公式 Ps + ns + 2n; p, + ns + 2nj](assets/formula/p0122_f3.png)

![公式 P, + ns + 2n;](assets/formula/p0122_f4.png)

其热平衡值。假设热平衡时表面电子密度 n, = 1016 cm-3，载流子的光产生率为 1014 cm-2 s-1，且光照下表面空穴密度增加到 p, = 1010 cm-3。(a) 求表面复合速度 s 的值，使得 50% 的过剩载流子在表面复合。(b) 如果表面复合是由于存在密度为 Ny{ = 1011 cm-2 的表面复合中心所致，确定产生 (a) 部分所述复合率的相互作用截面 u。

第 5 章 pn 结中的电流

解 我们首先利用图 1.15 或表 4.1 对 Pn = 0.025 Ω·cm 求得 Nd = 1018 cm-3。因为 n, = 1016 cm-3，即使在光照下晶圆表面也略有多数载流子耗尽。利用式 1.1.13，我们求得表面热平衡空穴密度 Ps = nUn, = 2.1 ×10⁴ cm-1 因此，表面过剩空穴密度 P; = 1010 - 2.1 ×10⁴ = 1010 cm-3 表面复合率恰好是产生率的一半，因此 Us = sp; = s ×10¹⁰ = 0.5 ×10¹⁴ cm-2 S-I 因此，s = 5000 cm S-I，这就是 (a) 部分所要求的答案。对于 (b) 部分，我们使用适用于 n 型硅的式 5.2.23 的形式连同式 5.2.24 来计算(Ps + n, + 2n,)1016= 5000 -- = 50 cm S-1 s = S u Nd 1018 取 NSI = lOll cm-2 和 Vth = 107 cm S-I（第 1.2 节），我们求得 u = 5 ×10⁻¹⁷ cm²。•5.3 pn 结的电流-电压特性 利用连续性方程（式 5.1.3）以及过剩

![公式 P; = 1010 - 2.1 ×10⁴ = 1010 cm-3 Us = sp; = s ×10¹⁰ = 0.5 ×1](assets/formula/p0123_f1.png)

![公式 (Ps + n, + 2n,) = 5000 -- = 50 cm S-1 s = S](assets/formula/p0123_f2.png)

![公式 ... < .](assets/formula/p0123_f3.png)

![公式 +](assets/formula/p0123_f5.png)

载流子寿命 <. 根据 SHR 产生-复合模型推导，我们即可求得偏置下 pn 结中电流的表达式。准中性区中连续性方程的解给出了载流子密度随位置和时间的关系。随后，利用式 1.2.21 和 1.2.22 可直接得到电流的表达式，这两式以载流子密度定义了载流子的流动。总电流通常由四个分量之和组成：空穴和电子漂移电流以及空穴和电子扩散电流。我们考虑一个连接到电压源的 pn 结二极管，n 区接地，p 区相对于地处于 Va 伏。该二极管结构具有恒定的横截面积 A，其纵向尺寸如图 5.5 所示。欧姆 p 区接触区 n 区欧姆接触 + 图 5.5 用于电流讨论的 pn 结二极管结构。该图显示了尺寸和

偏置约定。假设横截面积 A 是均匀的。5.3 pn 结的电流-电压特性 结未受光照，二极管内的载流子密度仅受外加电压影响。外加电压 Va 部分降落在准中性区上，部分降落在结本身之上。由于准中性区上的电压降是欧姆性的（电流乘以电阻），在 IC 器件中于低电流和中等电流下它们通常很小。然而，对于小器件横截面，例如某些 ULSI 电路中使用的那些，欧姆电压降会限制器件性能。在我们的分析中，我们忽略欧姆电压降，并假设 Va 完全降落在结上。于是，在偏置下总结电压为 1>; - Va，其中 1>, 是内建电压。如果 Va 为正（正向偏置），外加电压降低了结处多数载流子扩散流的势垒。降低的势垒

载流子，这反过来又允许空穴从 p 侧净转移到 n 侧，以及电子从 n 侧净转移到 p 侧。当这些被转移的载流子进入准中性区时，它们成为少数载流子，并迅速被从两端欧姆接触进入准中性区的多数载流子中和。这种对注入载流子的中和正是我们在第 I 章中考虑过的电介质弛豫过程。一旦少数载流子被注入穿过空间电荷区，它们倾向于从结向中性区扩散离开。如果 Va 为负（反向偏置），扩散多数载流子的势垒高度增加。平衡被扰乱，结空间电荷区附近的少数载流子倾向于被耗尽。多数载流子浓度同样因电介质弛豫过程而降低。这些简短的评论表明，少数载流子密度值得特别关注，因为

它们决定 pn 结中流过何种电流。多数载流子的作用仅在于提供注入的少数载流子电流，或中和准中性区中的电荷。把多数载流子看作少数载流子心甘情愿的“奴隶”是有帮助的。因此，我们将寻求各准中性区中少数载流子密度的连续性方程的解。少数载流子密度的边界值 为了以有用的形式写出这些解，必须将少数载流子密度的边界值与外加电压 Va 联系起来。最直接的方法是再作两个附加假设：第一，外加偏置导致低水平注入；第二，外加偏置足够小，以致结区两侧多数载流子与少数载流子群体之间的细致平衡不会受到明显扰动。这些假设中的第一个，即低水平注入，是 c

在 5.2 节中考虑。简而言之，它意味着在准中性区边缘，多数载流子浓度因所加偏置而没有显著变化。细致平衡仍近似成立的假设允许在结两侧使用式 4.1.9，其中电势差已知为 1>; - Va。当 Va 很小时（IV"I «1>;），这两个假设当然都成立。在较高偏置下它们的有效性值得更仔细地考虑，但我们将这一考虑推迟到分析完成之后。根据低水平注入假设，紧邻 pn 结的 n 区中准中性边界处的电子密度无论处于平衡还是偏置下都等于掺杂剂浓度。如第 4 章那样，我们将此位置称为 Xn（图 5.5），并用额外的下标 o 表示热平衡密度。同样，准中性 p 区的边界位于 -xl'，该处的空穴密度等于受主掺杂 d

平衡时的密度，以及偏置下的密度。

5l(c: «.::~ijt~第5章 pn 结中的电流 用方程总结这些表述，我们有(5.3.1)

(5.3.2)

(5.3.3)以及

(5.3.4)这四个方程可以结合起来，用热平衡值表示边界处的过剩少数载流子密度。我们定义过剩密度为(5.3.5)以及 p' == p -(5.3.6)Po 于是(5.3.7)以及(5.3.8)方程 5.3.7 和 5.3.8 是极其重要的结果，我们将用它们来获得 pn 结附近准中性区中少数载流子连续性方程的具体解。这些方程表明，少数载流子密度以指数方式取决于所加偏置，而多数载流子密度则假定对其不敏感（在一阶近似下）。由于热平衡时的少数载流子密度通常比多数载流子密度低 11 或 12 个数量级，方程 5.3.7 和 5.3.8 在指数因子通常约为 1010 或 1011 之前，并不与低电平注入假设相冲突。我们将把第二个假设（载流子通量的准平衡）视为

![公式 p' == p -](assets/formula/p0124_f1.png)

![公式 1) exp -4 X - x) p~(x) = Pno(eqV,,/kT -](assets/formula/p0124_f2.png)

在我们得到描述电流随电压依赖关系的关系式之后。理想二极管分析 在上面的讨论中，我们回顾了关注少数载流子的理由，并得到了过剩少数载流子的偏置依赖性。有了这些信息，我们准备考虑准中性区中连续性方程（方程5.1.4）的解。在5.3 pn结的电流·电压特性中，我们首先在一系列理想化假设下求解连续性方程，这些假设构成了理想二极管分析。首先，我们考虑注入到n区的过剩空穴，其中通过产生-复合中心的体复合占主导。因此，方程5.1.4中的项(Gp - Rp)可以通过方程5.2.9表示。由于我们假设低电平注入，在讨论过剩载流子寿命并导出方程5.2.15时所使用的论证也适用于此情况。因此，q中空穴的连续性方程

uasi-neutral近似在第5.1节中讨论的内容变为(5.3.9)，其中下标n强调空穴处于n区。幸运的是，杂质掺杂的最简单情况，即沿x方向施主密度恒定的情况，在实践中经常遇到。取这种情况并考虑稳态（Jpjat = 0），我们可以将Equation 5.3.9改写为以过剩密度p'表示的全微分方程，p'在Equation 5.3.6中定义。该方程(5.3.10)具有简单的指数解(5.3.11)，其中A和B是由问题的边界条件确定的常数。方程5.3.11中的特征长度YDpTp称为扩散长度，记为Lp。（电子在p型区中的扩散长度记为Ln"）对于Equation 5.3.11的具体应用，我们基于从结到欧姆接触的n区长度WB考虑两种极限情况（Figure 5.5）。长基区二极管。如果WB与二极管的

扩散长度 Lp' 实际上所有注入的空穴在完全穿过 WR 之前就已经复合。这种情况称为长基区二极管。对于长基区二极管，Lp 是注入空穴在复合前在中性区中行进的平均距离（习题 5.8）。由于 p~ 必须随 x 增大而减小，方程 5.3.11 中的常数 B 必须为零。解中的常数 A 通过应用方程 5.3.8 确定，该方程将 P~(XIl) 规定为外加电压的函数。因此完整解为 1) exp -4 X - x)p~(x) = Pno(eqV,,/kT -(5.3.12)（如图 5.6 所示。利用方程 5.3.12 中过剩空穴密度的表达式，我们以直接的方式获得空穴电流的表达式。空穴电流仅通过扩散流动，因为我们假设中性区中的场可以忽略；因此，由方程 1.2.22(5.3.13)·1,, II il:,\!j,

第 5 章 pn 结中的电流$$
\begin{aligned}&\text{f o o s i n i o n}\text{f o r}p o g i n e\text{--}\text{c o n s o m s}\text{s p o s e}\text{f o o s}\text{f o o s}p o g i n e\text{c o n s o m s}\text{f o o s}\text{f o s}\text{f o o s}\text{f o s}\text{f o o s}\text{f o s\cdots
$$

![公式 (X + XI') I" = qDn-I-(eqV,/kT - 1) exp ---](assets/formula/p0125_f1.png)

![公式 I = I (x ) + J (-x) = qn2 -- + _n_ (eqv,/kT - 1) (x-xn)/Lp~](assets/formula/p0125_f2.png)

![公式 (X - x) p~(x) = A' + B' -- -- -- -=-=-------" -- __ - - - - ](assets/formula/p0125_f3.png)

o 2 3 4(x-xn)/Lp~图5.6 长基极二极管在正向偏置Va下，准中性n区中空穴的空间变化。过剩密度p~由方程5.3.12计算得出。因此，空穴电流在x = Xn处最大，并远离结而减小（图5.7），因为随着载流子因复合而损失，空穴梯度减小。由于在稳态情况下总电流必须随距结的距离保持恒定，所以当我们远离结时，电子电流必须增加。该电子电流提供与空穴复合的电子。在Wn处的欧姆接触处，总电流完全由电子承载。向结移动时，电子电流随着电子与注入空穴复合而减小。在结处，流动的唯一电子电流是注入穿过结进入p区的电子电流。注入到p区的电子构成—— —— —— -=

——"-- -- -- 总电流__ - - - -.- t;.-'-;~ 复合;;; 电子电流 o 2 3 4 图5.7 图5.5长基极二极管的准中性n区中的空穴电流（实线）和复合电子电流（虚线）。两个电流之和J（点划线）是恒定的。空穴电流由方程5.3.13计算。5.3 pn结的电流-电压特性 该处的少数载流子电流。因此，总电流由两个少数载流子注入电流相加得到：注入n侧的空穴加上注入p侧的电子。注入p区的少数载流子电子电流通过类似于用于获得方程5.3.13的分析的处理方法求得。如果欧姆接触位于-WE处，其中WL » Ln == YDnTm，则n2(X + XI')I" = qDn-I-(eqV,/kT - 1) exp ---(5.3.14)NaLn Lil 因为我们选择x的原点位于物理结处（图5.5），所以x在整个p

区。因此，与 n 区中的 Ip 一样，In 远离结而减小。为了得到总电流 It 的表达式，我们将式 5.3.13 和式 5.3.14 所表示的 -xp 和 +xm 处的少数载流子分量相加：I = I (x ) + J (-x) = qn2 -- + _n_ (eqv,/kT - 1)( Dp D)P n p I NL NL(5.3.15)d pan t 11= lo(e'lFjkT - 1)其中 10 是当施加等于几个 kT I q 伏特的负偏置时，该理论所预测的饱和电流密度的大小。式 5.3.15 在形式上与式 3.3.6 相同，后者是针对金属-半导体肖特基势垒二极管推导的。对电压的类似依赖关系源于两种情况下都应用了准平衡假设，这导致了式 5.3.7 和式 5.3.8。短基区二极管。第二种极限情况出现在 n 型和 p 型区的长度 Wn 和 WE 远短于扩散长度 Lp 和 Ln 时。在这种情况下，准中性区体内几乎不发生复合。

在极限情况下，所有注入的少数载流子都在二极管结构两端的欧姆接触处复合。在这种情况下，我们可以通过将方程5.3.11中的指数用泰勒级数展开的前两项来近似，从而最容易地获得解，因此(X - x)p~(x) = A' + B'(5.3.16)L n p 由于在x = WB'处存在欧姆接触，P~(WB) = O。x = Xn处的边界条件如前所述由方程5.3.8给出，因此n区中过剩空穴密度的解变为 p~(x) = Pno(eqV,/kT - 1) 1 -(X - X)(5.3.17)W~ n 其中W~ = WB - Xn是准中性n型区的长度（图5.5）。由方程5.3.17可见，过剩空穴密度在n型区内随距离线性减小（图5.8）。Lp » WB的近似等价于说明所有注入的空穴在复合之前都扩散穿过n型区。n型区内不发生复合的假设等价于让寿命

time Tp 趋于无穷大时的式 5.3.10。由此得到的微分方程具有线性解。线性变化的浓度表明，空穴电流在整个 n 型区域内保持恒定，并且不需要电子电流来补偿复合的空穴。因此，(5.3.18)

第 5 章 pn 结中的电流

o x ll.. x 图 5.8 理想短基区二极管在正向偏置 Va 伏特下，准中性 n 区中的空穴密度。过剩空穴密度 p~ 由式 5.3.17 计算。

比较式 5.3.18 和式 5.3.13 中短基区和长基区二极管的空穴电流，我们看到所得到的解是相似的，只是与每种几何结构相关的特征长度不同。在长基区二极管中，特征长度是少数载流子扩散长度。在短基区二极管中，它是准中性区的长度。与长基区二极管一样，短基区二极管中的总电流由注入 p 区的电子和注入 n 区的空穴组成。因此，对于 WE« Ln = YD"Tn 且 Ws « Lp = YDpTp 的短基区二极管，it = qnT(~ + ~)(eqV"/kT - 1)(5.3.l9)

![公式 lO- L'A.*](assets/formula/p0126_f2.png)

![公式 it = qnT(~ + ~)(eqV"/kT - 1)](assets/formula/p0126_f3.png)

当然，给定的二极管可以用这两种极限情况的组合来近似；也就是说，它可能在 p 区是短基区，在 n 区是长基区，或者相反。处理这些情况是直接的。

两种二极管情况（方程 5.3.15 和 5.3.19）都预测在正向偏置下有大电流流动，在反向偏置下有小饱和电流。从物理上讲，这种显著的不对称性产生的原因是正向偏置有助于从每个区域注入多数载流子穿过结。这些载流子在端部欧姆接触处被补充。在反向偏置下，穿过结的净流动由来自每个区域的少数载流子组成。这些载流子数量很少，并且在端部接触处不被补充。因此，在反向偏置下只有小的饱和电流流动（习题 5.7）。

我们从方程 5.3.15 和 5.3.19 中看到，结中掺杂最轻的一侧决定了反向饱和电流。例如，如果结 n 侧的掺杂剂浓度远小于 p 侧的掺杂剂浓度，那么穿过结注入 n 侧的空穴电流远大于注入 p 区的电子电流。这种情况表征了重 p 型扩散进入轻掺杂 n 型晶圆。

![公式 it = qnT(~ + ~)(eqV"/kT - 1)](assets/formula/p0126_f3.png)

EXAMPLE 长基极和短基极二极管(a) 通过将高浓度硼扩散进厚度为 700 fLm、磷掺杂、电阻率 p = 4.5 a-cm 的晶圆中形成硅二极管。在扩散硼区和晶圆背面制作接触。pn 结位于表面下方 0.5 fLm 处，平面面积 = 10^{-4} cm²，可视为单边突变结。若衬底中的空穴寿命 Tps 为 1 fLS，求二极管中的饱和电流。

5.3 pn 结的电流-电压特性

(b) 在另一工艺中，使用类似的扩散 schedule 在厚度为 3-fLm、磷掺杂、电阻率 p = 4.5 D-cm 的外延层中形成 p-n 结。该外延层沉积在重掺杂（Nd > 10 19 cm- 3）n 型衬底上。外延层中的寿命 TI'C 为 1 fLS。在衬底中，寿命很短（Tps = 100 ps）。pn 结位于表面下方 0.5 fLm 处，平面面积 = 10^{-4} cm²，可视为单边突变结。求二极管中的饱和电流。解(a) 从图 1.15 或表 4.1 中，我们发现对于 4.5 a-cm n 型材料，Nd = 1 ×10¹⁵ em '。从图 l.16 中查得扩散系数 Dp 为 12 cm² S-I。因此，扩散长度 LI' = YDpTI> 为 34.6 fLm。因为 LIl 远小于硅晶圆的厚度（700 fLm），所以该器件是长基极二极管。因此，饱和电流密度 lo 由方程 5.3.15 给出，饱和电流

![公式 lO- L'A.*](assets/formula/p0126_f2.png)

![公式 it = qnT(~ + ~)(eqV"/kT - 1)](assets/formula/p0126_f3.png)

10 = loA = 1.2 ×10⁻¹⁴ A。(b) 在工艺 b 中，pn 结形成于厚度远小于 Lp 的外延层中。因此，几乎所有注入的空穴都扩散到衬底，并在那里迅速复合。因此该结构为短基区二极管，In 由方程 5.3.18 给出。有效中性基区宽度为 1.5 fLm（外延层厚度减去结深减去轻掺杂 n 型区中的耗尽区厚度 = 1 fLm）。利用方程 5.3.18，我们计算得到二极管饱和电流 I() = loA = 2.7 × lO⁻ L'A。*从这个例子可以看出，短基区增大了饱和电流，因为少数载流子密度的梯度增大了。•近似的有效性。在更详细地考察 pn 结二极管的物理之前，我们回过头来考虑进行分析时所用的两个初始假设。这些假设首先是，准中性区中的欧姆电压降

小，使得 Va 完全维持在整个结空间电荷区上；其次，外加偏置不会大幅改变热平衡时存在的漂移与扩散趋势之间的细致平衡。为考虑这些假设，我们考察 Nd = 5 ×10¹⁵ 和 Na = 5 ×10¹⁸ cm-3 这一相当典型的情形。若首先取 Ws = WE = 3 f.Lm 的短基区二极管，则由式 5.3.19 计算出饱和电流约为 10^{-9} A cm- 2•对于典型的 10^{-5} cm² 横截面积和约 0.65 V 的典型正向偏置电压，这导致约 1 rnA 或 100 A cm-2 的电流。该电流几乎完全由注入到 n 侧的空穴构成，因为式 5.3.19 饱和电流中的第一项远远超过第二项。因此，欧姆电压降仅存在于电阻率为 0.03 !1-cm 的高导电 p 区中。该区中的场仅为 3 V em -I，因此，在 3 /

Lm 长度约为 1 m V，与所施加的 0.65 伏相比当然可以忽略不计。注意，在这种情况下，n 区中基本上没有欧姆电压降，因为电子电流的流动可以忽略不计。如果我们考虑两侧掺杂都较低的长基区二极管，这一假设的依据就不那么充分了。为了看清这一点，假设 Na = Nd = 1016 cm- 3，并且我们考虑一个横截面积为 10^{-5} cm" 的长基区二极管，施加 0.65 V 偏置。取 Ln = L1) =30 f.Lm，式 5.3.15 表明这样的二极管通过约 32 ×10⁻⁶ A。如果 p 区和 n 区各长 100 f.Lm，则欧姆电压降约为 0.03 V，在* 更准确地说，短基区二极管的反向电流随所施加反向偏置的增大而增大，因为 pn 结的耗尽区向轻掺杂外延层中的中性区延伸得更远。显著变窄的中性区增加了少数载流子

的梯度以及二极管的反向电流。

第5章 pn 结中的电流

p 区为 0.02 V，n 区为 0.02 V。就一阶近似而言，这些相对于所施加的 0.65 V 仍可视为可忽略。这些结果是许多实际情况的典型结果，因此我们得出结论：对于低到中等电流密度，假设整个外加电压都改变 pn 结处势垒的高度是合理的。然而，如果所施加的正向电压几乎与内建电势一样大，则多数载流子流动的势垒会显著降低，并且可以流过很大的电流：在这种情况下，所施加电压的很大一部分降落在中性区上，因此必须考虑中性区的串联电阻。串联电阻的影响可以很容易地通过电路分析纳入考虑，这里我们不再进一步讨论。为了确定准平衡假设的有效性，我们将典型电流的大小与热平衡下漂移和扩散的平衡趋势进行比较。

![公式 nT( eqV,,/kT - V = p + n + 2n; cosh](assets/formula/p0127_f1.png)

对于典型的集成电路 pn 结，其中空穴浓度在约 10^{-5} cm 宽的耗尽区内从 1018 变化到 104 cm-3，平均梯度下的空穴扩散电流约为 105 A cm-2 量级。正如我们在第 4 章中所见，在热平衡下，空穴扩散的这种趋势恰好被耗尽区内电场作用下相反的漂移趋势所平衡。我们已经论证过，典型的正向偏置二极管电流大约为 102 A cm-2——仅为热平衡下平衡的两种电流趋势的 0.1%。因此，通过仅考虑对热平衡的微小偏离来处理小偏置和中等偏置的情况是合理的。这意味着我们可以通过将有效势垒高度视为 (4J; - Va) 并利用方程 5.3.7 和 5.3.8 来关联结空间电荷区两侧的载流子浓度。这两个方程还取决于

小注入假设。在热平衡下处于细致平衡的 pn 结中的电流趋势相对于实际流动的电流而言非常大，因此比方程 5.3.7 和 5.3.8 更普遍的关系式是成立的。更普遍的关系式可以通过参考方程 1.1.28 和 1.1.29 中定义的准费米能级推导出来。准费米能级 (1)/n 和 1>/p) 表示非平衡条件下自由载流子的密度。在热平衡时，存在一个单一的费米能级同时定义电子和空穴密度，而在非平衡条件下，每种载流子密度由不同的准费米能级表示。从我们对正向偏置下 pn 结的讨论中，我们预期两个准费米能级在偏置结附近注入显著改变少数载流子密度的区域内是分离的，而在远离结的地方，4JJil 和 rpfp 彼此合并。因为

多数载流子密度仅受到可忽略的影响（对于迄今讨论的低偏置和中等偏置条件），多数载流子密度的准费米能级基本上不变，而少数载流子密度的准费米能级则发生改变。* 因此，外加偏置 Va 等于偏移量 4J/p(x = - xp) - 4J/n(x = + x,,)，即 p 侧空穴的准费米能级与 n 侧电子的准费米能级之差。将式 1.1.30 应用于 pn 结的空间电荷区（-xp:5 X:5 + X/1），我们得到 2 l q( 4Jp - 4Jn)](qVa)pn = ni exp(5.3.20)= ni exp kT kT 0* 另一种理解多数载流子准费米能级近似恒定的方法是通过式 1.2.25 和 1.2.26，它们将总电流表示为载流子密度与准费米能级梯度的乘积。对于给定的电流，载流子密度越高，所需的梯度就越低——因此，梯度 o

若少数载流子的准费米能级远大于多数载流子的准费米能级。5.3 pn 结的电流-电压特性 式 5.3.20 与针对少数载流子密度推导出的低电平注入边界值（式 5.3.3 和 5.3.4）一致，并在空间电荷区内有效[6]。在注入载流子密度接近多数载流子热平衡浓度的情况下（第 7 章），它同样有用。空间电荷区电流 导致二极管方程（式 5.3.15 和 5.3.19）的 pn 结分析是基于准中性区内的事件。空间电荷区仅被视为多数载流子扩散的势垒，其作用仅在于确定其边界处的少数载流子密度（式 5.3.7 和 5.3.8）。这是对事件的一种合理的一阶描述，由此推导出的方程（式 5.3.15 和 5.3.19）是合

导出了理想二极管方程。然而在相当大范围的有用偏置下，理想二极管方程并不准确，尤其是对于硅 pn 结，我们必须考虑由结处空间电荷区中发生的事件所引起的对这些方程的修正。正如我们在第 4 章中指出的，空间电荷区的长度通常为 10^{-4} cm 量级。与二极管的准中性区一样，它包含产生-复合中心；与准中性区不同，它是一个具有陡峭杂质梯度和快速变化的空穴与电子布居的区域。由于正向偏置下注入的载流子必须穿过该区域，一些载流子因复合而损失。相反，在反向偏置下，空间电荷区中载流子的产生导致电流超过理想二极管方程所预测的饱和值。为求得空间电荷区中产生-复合的表达式，我们使用 Sh

肖克利-霍尔-里德理论。为简化起见，我们取空穴和电子俘获截面相等的情况（方程5.2.10），并在施加偏置Va的 space-charge 区中计算该表达式。该处的pn乘积由方程5.3.20给出，因此总复合-产生率V = -dn/dt = -dp/dt为

V = nT( eqV,,/kT - 1)(5.3.21)((Et - E;))p + n + 2n; cosh kT

因此，复合率在正向偏置下为正，在反向偏置下为负（即在反向偏置下载流子被产生）。由 space-charge 区中的产生和复合产生的总电流由复合率在该区上的积分给出：

(5.3.22)

尽管该积分不易计算，但定性讨论可让我们确定电流对电压的依赖关系。首先，考虑正向偏置，并且如第5.2节所述，注意位于禁带中央附近的复合中心最为有效（图5.3）。因此，我们

考虑 Et = E；在方程 5.3.21 中。由该方程可见，当和 p + n 最小时，复合速率最大。若在 p 与 n 的乘积由方程 5.3.20 给定的约束下，将该和视为 p 和 n 的函数，则不难证明（习题 5.15），当(5.3.23)$$
increases,and the relative importance ofJ_{r}compared toJ_{t}decreases.Taking values for typical(one-sided)silicon indices ofL_{n}=60~\mu\mathrm{m},~x_{d}=0.25~\mu\mathrm{m},~\mathrm{a n d}~N_{a}=10^{16}~\mathrm{c m}^{-3},,we see thatJ_{t}exceedsJ_{r}forV_{r}greater than about0.375V.
$$增大时，V 最大，且 J r 相对于 J t 的重要性下降。取典型单边硅的数值 L n =60~ m,~x d =0.25~ m,~ a n d ~N a =10 16 ~ c m -3，可见当 V r 大于约0.375V时，J t 超过 J r。

•c::~..$$
increases,and the relative importance ofJ_{r}compared toJ_{t}decreases.Taking values for typical(one-sided)silicon indices ofL_{n}=60~\mu\mathrm{m},~x_{d}=0.25~\mu\mathrm{m},~\mathrm{a n d}~N_{a}=10^{16}~\mathrm{c m}^{-3},,we see thatJ_{t}exceedsJ_{r}forV_{r}greater than about0.375V.
$$增大时，J r 相对于 J t 的重要性下降。取典型单边硅的数值 L n =60~ m,~x d =0.25~ m,~ a n d ~N a =10 16 ~ c m -3，可见当 V r 大于约0.375V时，J t 超过 J r。

$$
increases,and the relative importance ofJ_{r}compared toJ_{t}decreases.Taking values for typical(one-sided)silicon indices ofL_{n}=60~\mu\mathrm{m},~x_{d}=0.25~\mu\mathrm{m},~\mathrm{a n d}~N_{a}=10^{16}~\mathrm{c m}^{-3},,we see thatJ_{t}exceedsJ_{r}forV_{r}greater than about0.375V.
$$

> 原图：![公式](assets/formula/p0128_f3.png)

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

> 原图：![公式](assets/formula/p0128_f1.png)

第5章 pn 结中的电流$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

> 原图：![公式](assets/formula/p0128_f1.png)

在典型的正向偏置条件下，在空间电荷区内，p + n 之和远大于 ni。如果式 5.3.22 中积分的主要贡献来自 U 在空间电荷区的一部分 x' 上延伸所给出的该最大值，则复合电流可表示为 qx' n~ (eqV,/kT - 1)$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

> 原图：![公式](assets/formula/p0128_f1.png)

1r = 2ni (eQV,/2kT + I)TO=--exp - qx'ni(qVa)(5.3.24)$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$array r l r l r l r l r s i g n a s,~i n~e s~s u m~ p ~+~ n ~i s~m e a k~g r a t e r~f i n a s~ n, w i t h~ n, n s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~ p e r l s~i s~E q u i v e~S.3.22~i s s i s~o f~U~e n s t a n t e r~s u m~ n ~s u m~ n ~s~ ~o f~t h e~s u m~ n e r l s y s s i s~o f~u n d~e r q u e n t e r~o f~u n d~ s i s~ 2 n 2 n 2, n 2, n 2 n 2 n 2, n 2 s i s~ 2 n 2 n 2, n 2 n 2 n 2, n 2 s i s~ 2 n 2 n 2, n 2 n 2 s i s~ 2 n 2 n 2, n 2 n 2 s i s~ 2 n 2 n 2, n 2 n 2 s i s~ 2 n 2 n 2, n 2 n 2

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

> 原图：![公式](assets/formula/p0128_f1.png)

其中 \(T_0 = 1/N_t v_{th}\)，同样是过剩载流子在复合中心密度为 \(N_t\) 的区域中复合相关的寿命。不同于准中性区中载流子复合产生的电流，空间电荷区中复合产生的电流随外加电压按 \(\exp(qV_a/2kT)\) 变化（假设 \(x'\) 只是电压的弱函数）。这种不同的指数行为可在实际二极管中观察到，尤其是在低电流下。由于像 \(T_0\) 这样的项无法高精度地已知，空间电荷区复合通常不会得到比我们的处理更精细的分析，特别是 \(x'\) 常被近似为整个空间电荷区宽度 \(X_d\)。如果我们作此近似，并表达正向偏置下理想二极管电流 \(I_t\)（式 5.3.15）与空间电荷区复合电流 \(I_r\) 之间的比值，我们得到 \(I_r = 2n_i [L_n + L_p] \exp(qV_a)\) (5.3.25)$$
increases,and the relative importance ofJ_{r}compared toJ_{t}decreases.Taking values for typical(one-sided)silicon indices ofL_{n}=60~\mu\mathrm{m},~x_{d}=0.25~\mu\mathrm{m},~\mathrm{a n d}~N_{a}=10^{16}~\mathrm{c m}^{-3},,we see thatJ_{t}exceedsJ_{r}forV_{r}greater than about0.375V.
$$增加，且 \(J_r\) 相对于 \(J_t\) 的重要性降低。取典型单边硅的数值 \(L_n = 60\ \mu m\)、\(x_d = 0.25\ \mu m\)、\(N_a = 10^{16}\ cm^{-3}\)，我们看到当 \(V_r\) 大于约 0.375V 时，\(J_t\) 超过 \(J_r\)。

![公式 1t = 2ni [Ln + LI']](assets/formula/p0128_f2.png)

$$
increases,and the relative importance ofJ_{r}compared toJ_{t}decreases.Taking values for typical(one-sided)silicon indices ofL_{n}=60~\mu\mathrm{m},~x_{d}=0.25~\mu\mathrm{m},~\mathrm{a n d}~N_{a}=10^{16}~\mathrm{c m}^{-3},,we see thatJ_{t}exceedsJ_{r}forV_{r}greater than about0.375V.
$$

> 原图：![公式](assets/formula/p0128_f3.png)

$$
increases,and the relative importance ofJ_{r}compared toJ_{t}decreases.Taking values for typical(one-sided)silicon indices ofL_{n}=60~\mu\mathrm{m},~x_{d}=0.25~\mu\mathrm{m},~\mathrm{a n d}~N_{a}=10^{16}~\mathrm{c m}^{-3},,we see thatJ_{t}exceedsJ_{r}forV_{r}greater than about0.375V.
$$增大，且 J r 相对于 J t 的相对重要性降低。取典型单边硅二极管的值 L n =60~ m、~x d =0.25~ m、~ a n d ~N a =10 16 ~ c m -3，我们看到当 V r 大于约0.375V 时，J t 超过 J r。

在反向偏置下，式 5.3.21 的分子趋近于 - n1。因此 U 为负，表明空间电荷区中为净产生。由式 5.3.20，pn 积变得极其微小，U 的最大值再次出现在 p 和 n 相等时；在此情况下二者均远小于 ni。比我们此处所做的更详细的分析表明，在空间电荷区的一部分 Xi 内，p 和 n 均显著小于 ni，该区域由本征费米能级 Ei 与准费米能级相交的点所界定[7]。该区域可能远小于总空间电荷区宽度 Xd。在 Xi 之外，p 或 n 大于 ni，产生率迅速下降。空间电荷区中的净产生率可近似为最大产生率与宽度 Xi 的乘积：qn·x·1 =-'-'(5.3.26)

$$
increases,and the relative importance ofJ_{r}compared toJ_{t}decreases.Taking values for typical(one-sided)silicon indices ofL_{n}=60~\mu\mathrm{m},~x_{d}=0.25~\mu\mathrm{m},~\mathrm{a n d}~N_{a}=10^{16}~\mathrm{c m}^{-3},,we see thatJ_{t}exceedsJ_{r}forV_{r}greater than about0.375V.
$$

> 原图：![公式](assets/formula/p0128_f3.png)

![公式 /~'---- = 106 nj /-+--- = 108 nj 1 =-'-'](assets/formula/p0128_f4.png)

g 2因此我们再次假设最有效的中心位于 Ei 处。对于重掺杂 p 型一侧的单边 pn 结，几乎整个空间电荷区都延伸到轻掺杂 n 型半导体中，我们可以求解总空间电荷区宽度 Xd 以及具有最大产生率的区域 Xi：

(5.3.27)$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

> 原图：![公式](assets/formula/p0128_f1.png)

![公式 /~'---- = 106 nj /-+--- = 108 nj 1 =-'-'](assets/formula/p0128_f4.png)

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

> 原图：![公式](assets/formula/p0128_f1.png)

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$阵列 r l 符号 a s,~i n~e s~s u m~ p ~+~ n ~i s~m e a k~g r a t e r~f i n a s~ n, w i t h~ n, n s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~ p e r l s~i s~E q u i v e~S.3.22~i s s i s~o f~U~e n s t a n t e r~s u m~ n ~s u m~ n ~s~ ~o f~t h e~s u m~ n e r l s y s s i s~o f~u n d~e r q u e n t e r~o f~u n d~ s i s~ 2 n 2 n 2, n 2, n 2 n 2 n 2, n 2 s i s~ 2 n 2 n 2, n 2 n 2 n 2, n 2 s i s~ 2 n 2 n 2, n 2 n 2 s i s~ 2 n 2 n 2, n 2 n 2 s i s~ 2 n 2 n 2, n 2 n 2 s i s~ 2 n 2 n 2, n 2 n 2

$$
\begin{array}{r l r l r l r l r}&{\mathrm{s i g n a s,~i n~e s~s u m~}p\mathrm{~+~}n\mathrm{~i s~m e a k~g r a t e r~f i n a s~}n,\mathrm{w i t h~}n,\Omega_{n}}\\ &{\mathrm{s i g n a s s~c o n s t r a n t e r~o r~i n~e s~s u m~}p\mathrm{e r l s~i s~E q u i v e~S.3.22~i s}}\\ &{\mathrm{s i s~o f~U~e n s t a n t e r~s u m~}n\mathrm{~s u m~}n\mathrm{~s~}^{\prime}\mathrm{~o f~t h e~s u m~}n\mathrm{e r l s y s}}\\ &{\mathrm{s i s~o f~u n d~e r q u e n t e r~o f~u n d~}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\\ &{\mathrm{s i s~}\frac{\partial^{2}\Omega_{n}^{2}(\Omega_{n}^{2},\Omega_{n}^{2})}{\partial\Omega_{n}^{2}}}\cdots
$$

> 原图：![公式](assets/formula/p0128_f1.png)

$$
increases,and the relative importance ofJ_{r}compared toJ_{t}decreases.Taking values for typical(one-sided)silicon indices ofL_{n}=60~\mu\mathrm{m},~x_{d}=0.25~\mu\mathrm{m},~\mathrm{a n d}~N_{a}=10^{16}~\mathrm{c m}^{-3},,we see thatJ_{t}exceedsJ_{r}forV_{r}greater than about0.375V.
$$增加，并且 J r 相对于 J t 的相对重要性降低。取典型单边硅的数值 L n =60~ m，~x d =0.25~ m，~ 且 ~N a =10 16 ~ c m -3，，我们看到当 V r 大于约0.375V时，J t 超过 J r。

q Nd kT n, n，其中 Va 是外加电压（反向偏置时 Va < 0）。在大的反向偏置下，Xd 和 Xi 均与外加电压的平方根有关，而在高反向偏置下两者之差变小。图5.9给出了单边阶跃结中若干施主浓度下 XjXd 随电压变化的比值。由于实际二极管中复合中心的密度会随位置变化且通常并不十分清楚，因此常常不值得区分 Xi 和 Xd，而后者常用于式5.3.26。由式5.3.26和5.3.28可见，空间电荷区中的产生电流仅是反向偏置的弱函数，大致按外加电压的平方根变化。对于长基极二极管，我们可以通过取式的比值来估计准中性区和空间电荷区对反向电流贡献的相对重要性

![公式 1t = 2ni [Ln + LI']](assets/formula/p0128_f2.png)

$$
increases,and the relative importance ofJ_{r}compared toJ_{t}decreases.Taking values for typical(one-sided)silicon indices ofL_{n}=60~\mu\mathrm{m},~x_{d}=0.25~\mu\mathrm{m},~\mathrm{a n d}~N_{a}=10^{16}~\mathrm{c m}^{-3},,we see thatJ_{t}exceedsJ_{r}forV_{r}greater than about0.375V.
$$

> 原图：![公式](assets/formula/p0128_f3.png)

![公式 /~'---- = 106 nj /-+--- = 108 nj 1 =-'-'](assets/formula/p0128_f4.png)

5.3.15 反向偏置下到公式 5.3.26：1t = 2ni [Ln + LI'](5.3.29)19 Na Nd Xi 实际二极管参数的取值使得 1t! 19 远小于 1，反向偏置硅二极管中的电流主要在空间电荷区产生。空间电荷区中的产生-复合中心也是反向偏置肖特基二极管中过量电流的原因（第 3 章）。然而，在那种情况下，主导电流与金属-半导体界面处的复合中心有关。1.0 0.9 0.8 0.7 t 0.6/~'— = 106 nj/-+--- = 108 nj~ 0.5 xd 0.4 0.3 0.2 0.1 0 1 10 图 5.9 单边突变结中产生区宽度 Xi 与空间电荷区宽度 Xd 之比随反向电压的变化关系，针对若干施主浓度 [71]。

第 5 章 pn 结中的电流

示例 反向偏置二极管中的产生电流(a) 比较室温下反向偏置扩散硅二极管中中性区产生与空间电荷区产生的重要性。假设该二极管通过向厚 5 D.-cm 的 n 型晶圆中引入高浓度硼原子形成。中性区和空间电荷区中的寿命均为 10 fLs，并施加 5 V 反向偏置。(b) 确定 125°C 时两种电流分量的相对重要性。假设寿命和扩散系数随温度的变化分别如 r1/2 和 r 2.2 所示（图 1.17）。解(a) 由图 1.15 或表 4.1，我们得到 5 D.-cm IH型硅的 Nd = 9 ×10¹⁴ cm-3。利用图 1.16，我们得到 DI' = 12 cm² s -I。因此，在 300 K 时扩散长度 LI' = YDpTI' = 110 fLm。对于 p+n 结，电荷中性区中的产生电流 J，为（由公式 5.3.15）计算由于 s 中产生引起的电流

pace-charge region，我们首先用式 5.3.28 确定产生发生的宽度 x。对于所给的值，我们得到 Xi = 2.12 fLm。由式 5.3.26 我们计算得 Jg = 24.6 nA cm-2。比较这些结果，我们看到，空间电荷区中产生所产生的电流几乎是电荷中性区中产生所产生的电流的 600 倍。(b) 在 125°C 时，扩散系数 Dp 减小：Dp(398 K) = Dp(300 K) × (300)2.2 = 12 × 0.534 = 6.44 cm² s-I。398 寿命也减小到 8.68 fLs。利用表 1.4 中的公式，我们计算得 125°C 时 IIi = 6.5 ×10¹² cm -3。利用这些值，我们得到 Lp = 75 fLm 和 J, = 6.45 fLA cm-2，用于电荷中性区中的产生。空间电荷区中的产生宽度 Xi 为 2.24 fLm，Jg 为 13.4 fLA cm-2。因此，在 125°C 时，两个电流之比 J~/ Jt = 2.1。在较高温度下两个电流几乎相等，因为一个随 n~ 增加，而另一个线性变化，随

•在我们对空间电荷区中载流子产生的讨论中，我们假设了整个二极管面积上的性质是均匀的。然而，pn 结二极管通常被二氧化硅的绝缘区域所限定。硅在这一边界处晶体结构的不连续性会产生高浓度的产生-复合中心。在实践中，在空间电荷区与二极管边缘相交处，载流子产生通常主导了现代集成电路二极管的泄漏电流。当低泄漏电流对器件工作至关重要时，必须仔细控制工艺以降低空间电荷泄漏电流的边缘分量。这种表面（或界面）产生将在第 8 章中更详细地讨论。小结。我们对 pn 结中电流流动的分析涉及了几个要点，并且相当冗长。在此总结这些结果并作出几点评述是值得的

关于它们的相关内容。我们考虑了均匀掺杂突变结二极管两种情况下连续性方程的解。这两种情况都导致电流对电压的依赖关系（方程5.3.15和5.3.19）与先前对肖特基势垒二极管所得到的相同。5.3 pn 结的电流-电压特性 总电流 o 距离~图5.10 长基极二极管在中等正向偏置下准中性区中的电流分量：J(1) 注入的少数载流子电流，J(2) 与J(1)复合的多数载流子电流，J(3) 跨结注入的多数载流子电流，J(4) 空间电荷区复合电流。这种行为通常被称为理想二极管定律 [J = 10 (exp (qVu/kT) - 1)]。在实际二极管中，必须将空间电荷区中事件所产生的电流加到理想行为上，以获得总的电流-电压关系。在反向偏置下以及低正向偏置下，这些附加电流在硅二极管中占主导地位

ward bias. 图5.10显示了在中等正向偏置下长基极二极管中流动电流的示意图。在每个准中性区内靠近结处的总电流由以下部分组成：(1) 从结向外扩散的注入少数载流子，(2) 向结漂移以与注入准中性区的少数载流子复合的多数载流子，(3) 向结漂移以注入到对侧准中性区的多数载流子，(4) 向结空间电荷区漂移并在其中与从对侧进入结区的注入载流子复合的多数载流子。在任一区域中远离结处，整个电流由漂移的多数载流子承载。下一个合乎逻辑的步骤是分析准中性区中掺杂剂密度不均匀的pn 结。我们预期在扩散结和注入结中会出现不均匀的掺杂剂分布。不均匀的掺

然而，最好通过数值技术来考虑，正如我们将在第 5.5 节中讨论的那样，或者通过近似技术来考虑，我们将在第 6 章讨论晶体管时发展这些技术。在第 6 章中我们将看到，在非均匀掺杂的实际情况下再次得到理想二极管定律，但饱和电流 Jo 的表达式不同。与均匀掺杂二极管的情况一样，空间电荷区中的产生-复合导致附加的电流分量。所观察到的电流对电压的稳态依赖关系通过将理想二极管电流与这些附加分量相加而得到。异质结 在上一节中，我们看到，在有电流流动的情况下，穿过硅 pn 同质结的电子注入与空穴注入之比与掺杂剂浓度成反比。为了使结一侧的电荷注入最小化，该处的掺杂剂浓度必须远高于另一侧的

结。如果掺杂剂浓度受到其他约束条件的限制，那么控制注入电流比的机会——这通常决定了晶体管的增益——就受到了限制。然而，如果我们能用具有不同电子特性的材料来制作结两侧的半导体材料，我们就有了另一种控制注入电荷的方法。异质结中电子注入势垒 CPB" 和空穴注入势垒 CPBp 不相等的可能性，提供了一个额外的参数，我们可以用它来控制二极管的行为，更重要的是控制晶体管的行为，我们将在第6章和第7章中讨论。

第5章 pn 结中的电流

我们在第4章中看到，对于同质结，势垒 CPBn 和 CPBp 相等，并且就是内建电势 cP;; cP; 由结两侧功函数之差决定，或者等效地，由半导体的带隙和掺杂决定。在异质结中（图4.9和图4.10），势垒同样取决于功函数之差。然而，我们现在要考虑两个带隙，因此势垒受到两个带隙以及掺杂的影响，还可能受到结两侧导带和价带边不连续性的影响[8, 9]。一般来说，CPBn *" CPBp'。有了这些额外的因素，内建电势 cP; 就不再是一个直接有用的量，我们转而关注 CPBn 和 CPBp'。为了理解跨结的电流流动，我们考虑两种情况：首先，我们讨论电流流动与耗尽区中性边缘处的少数载流子密度及其分布相关的情况

![公式 ------------------1-;;.-_. ---.---Ee2 - C --------------~---](assets/formula/p0130_f1.png)

![公式 -- -- -_. _. _. _. _. - -- -- -;-...... -.----- Ee2](assets/formula/p0130_f3.png)

![公式 Evl-'------: ___________ ~=---- E.:2 _____ Ef -,-----Ee2](assets/formula/p0130_f4.png)

在异质结处，没有其他势垒限制电流流动（图5.11a）。这种导电机理对应于我们为同质结所讨论的扩散电流（方程5.3.13和5.3.18），但电子电流和空穴电流的大小被修正。我们讨论的第二种情况对应于具有额外势垒限制电流流动的情形（图5.11c）。此时导电通过越过额外势垒的热电子发射（或者可能通过隧穿势垒）发生。!J.Ec —1-;;— —Ee2 E 1 q¢Bn - E C —!J.E J_1 Egl v Evl-'— - -- -- --(a)-- -- -_. _. _. _. _. - -- -- -;- — Ee2 I I I 扩散电流 1 1 十倍程 q 斜率 = In 10 kT = 60 mV 外加电压 Va(d)Evl-'—：图5.11(a) 导带和(b)价带边缘，针对结两侧具有不同带隙和不同电子亲和势X的异质结；导带顶部

结附近的导带尖峰低于材料___中的!J.Ee 导带边 — ~NotCh 2。(b) X, = X2 的能带。(c) X, '* X2 的能带，且— — E.:2 — Ef q¢Bn""-,—Ee2 导带尖峰高于材料 2 中的导带。(d)（改编自 [8]。）Egi!J.E- 二极管在 (a) 与 v - q¢Bp(c) 边界附近的电流-电压特性，显示在较低电压下为扩散电流，在较高偏置下转变为热电子(c)发射电流。5.3 pn 结的电流-电压特性 我们从第一种情况（图 5.lla）开始讨论，此时扩散电流占主导，且导带尖峰（由 n 型材料中 Ee 的弯曲引起）不限制载流子跨越结的输运。在这种情况下，势垒由两种半导体中性区的性质决定（即，在热平衡时费米能级

在整个系统中必须保持恒定），正如我们在第 4.2 节中所见。对于电子和空穴(5.3.30)(5.3.31)其中 Eel 和 Ee2 分别是材料 1 和材料 2 中性区中导带边的能量。我们也可以通过考虑两块半导体中能带弯曲的代数和（内建电势 cp）以及界面处导带边和价带边的不连续性 I:l.Ee 和 I:l.Ev> 来用内建电势表示势垒。因此，CPBn = cP; - I:l.Eclq 且 CPBp = cP; + I:l.Evlq。然而，这些表达式有些误导，因为 cP; 本身依赖于 I:l.Ec。尽管势垒似乎依赖于各自的带边不连续性，但式 4.2.20 表明内建电势因导带不连续性而增加，所以 CPBn = cP; - l:l.Eel q 不依赖于 I:l.Ec'，而 CPBp = cP; + I:l.EJ q 依赖于总的带隙不连续性 I:l.Eg•为求 exp

对于扩散电流的表达式，我们需要将中性区中的少数载流子浓度与材料性质、特别是与两种半导体的带隙联系起来。如第4.2节所述，我们再次考虑一个特别重要的情况：材料1为n型，带隙为Egl，材料2为p型，带隙较小为Eg2，如图5.11a所示。我们可以用势垒高度、或直接用材料性质和掺杂浓度来表示结两侧的载流子浓度。首先，我们考虑结上未加电压时的电子浓度。材料1中结的n侧中性区内的多数载流子电子浓度为(5.3.32)，材料2中结的p侧中性区内的少数载流子电子浓度为(5.3.33)。结两侧的多数载流子和少数载流子电子浓度通过势垒相关联

高度 CPBn（式 5.3.30）。我们使用少数载流子浓度的表达式来求当施加正向偏置 Va 时流过 pn 异质结的电流。我们假设在半导体中性区中几乎没有电压降，因此势垒高度 CPBn 和 CPBp 各自被总施加偏置 Va' 所降低。中性区边缘处的少数载流子浓度随后被因子 exp( q Val ky) 增强，

第 5 章 pn 结中的电流

如同在同类结中一样（式 5.3.3）。由 p 型半导体中性区边缘处的电子浓度，我们求得此处长基区二极管（式 5.3.14）的少数载流子电子电流为 1" = qDn dx = -z: nl'02 exp kI - I= -z: Na2 exp kI - 1 r (qVa)qD" n~2 r (qVa)qDn J J dnl'2(5.3.34)因此，注入的电子电流与由较小带隙材料 2 制成的同类结相同。展望我们对异质结双极晶体管的兴趣，我们希望用材料 1 中的本征载流子密度来表示该电流：qDn n~l(tiEg) r (qVn)1" = —exp -- exp-(5.3.35)L" NIII kT kT 这强调了流过异质结的电子电流大于由材料 1 制成的同类结，正如我们所预期的，因为电子注入的势垒高度 cPR" 较低。对于短基区二极管，我们得到类似的表达式，只是 L" 被 W~ 替代，即准中性 p 型的长度

![公式 1" = qDn dx = -z: nl'02 exp kI - I = -z: Na2 exp kI - 1](assets/formula/p0131_f1.png)

![公式 1" = -----exp -- exp-](assets/formula/p0131_f2.png)

![公式 1 = -qD-= --p exp - -1 = --- exp - -1 (5336) .- . 1/10](assets/formula/p0131_f3.png)

pe 区。我们可以用材料 1 中的本征浓度写出空穴电流的类似表达式，即 1 = -qD-= --p qDI'r (qVa)qDp n;l [ (qVa)J J dp,,1 exp - -1= --- exp - -1 (5336)I'I' d.x.-. L kT L N kT nol I'P dl 式 5.3.36 表明，从材料 2 注入材料 1 的空穴电流与材料 1 的同质结中的空穴电流相同，这与同质结和异质结的势垒高度 <PBp 相等一致。正如预期的那样，式 5.3.35 和 5.3.36 与导带不连续性无关，仅取决于两种材料的带隙和掺杂。等价地，我们可以用跨越结注入电子和空穴的势垒高度 cPBn 和 cPBp 分别来表示电流注入。电子和空穴注入的不同势垒对电流的影响，最好通过考察一个特定情形来说明。我们考虑一个具有 n 型 s 的异质结

一侧是硅，另一侧是由硅和锗的合金（Si1-xGex）构成的 p 型半导体，其中 x 是合金中锗的原子分数。该合金的带隙比硅小零点几电子伏特。Si1-xGex 的电子亲和势与硅相似，因此导带不连续性很小，我们在此忽略它，如图 5.11b 所示。几乎所有的带隙差都表现为价带边的不连续性。当两种材料结合时，电荷转移使结两侧的费米能级相等（图 5.11b）。在孤立的 p 型 Si1-xGex 中，由于其电子亲和势相同且带隙较小，费米能级比在类似掺杂的 Si 中更接近真空能级。因此，当两块半导体结合时，异质结中费米能级的位移比类似掺杂的同质结中更小。因此

电子从 n 型 Si 进入 p 型 Sil-xGex 的势垒低于其在同质结中的对应值。然而，对于空穴，该势垒与同质结中相同；价带不连续性（按定义）恰好补偿了降低的功函数。当施加偏置时，跨结的载流子注入势垒降低；p 型材料中的电子密度增加；电流流动。异质结中电子势垒比同质结中更小，使得电子电流更容易被注入，从而降低了给定电流流动时的开启电压或阈值电压，使其低于类似掺杂的 Si pn 结二极管。然而，空穴电流与同质结中的空穴电流相似 5.3 pn 结的电流-电压特性。因此，电子电流与空穴电流的重要比值增加。反之，在较低的外加偏置下即可获得给定的电子电流，而空穴电流

在此偏置下注入到 n 型区的电流低于同质结中的电流。示例：异质结中的电流考虑一个由重掺杂 n 型硅和中等掺杂 p 型 Sil-xGeX 组成的异质结。为简单起见，假设（有些不正确地）Sil-xGex 的带隙随锗含量增加而随组分线性变化。在半对数坐标图上，画出 x = 0、0.1、0.2 和 0.3（合金中锗含量为 0、10、20 和 30%）时流过的电流。假设同质结在 1 V 外加偏置下的电流为 1 mA。解对于图 5.11b 所示的能带结构，扩散电流占主导。对于在宽带隙半导体中具有重掺杂 n 型区的异质结，绝大多数电流为电子电流。因此我们使用方程 5.3.35 求电流，该式表明电流随带隙差的增加呈指数增长：i = exp(t:.Eg)10 kT Sil_xGe 合金中的带隙

迁移率随锗含量增加而降低，因为 E" = 1.12 - x(1.12 - 0.67)(eV) = 1.12 0.45x(eV)且 x t:.Eg(eV)Eg(eV)1/10 0 1.12 1 1000 0 0.1 0.045 1.08 5.6 0.2 0.090 1.03 32 0.3 0.99 0.135 180 100:?§;::~u'"10(J.9 1.1 外加电压 Va (V)注意，在异质结二极管中流过的电流与在 Si 同质结二极管中相同，但电压降低了 t:.E~/q。•现在，我们扩大考虑范围，转向电流流动的另一个极限情况。我们刚刚考虑的图 5.11b 的情形是最佳情况。整个外加偏置都有效地降低了势垒高度，并使载流子能够穿过结流动；此外，tiE, = 0 避免了凹口中的电子俘获和散射带来的困难。随着 tiEe 增大或 p 型区掺杂增加，情况变得不那么有利。（当该区域是晶体管的基极时，需要 p 区更高的掺杂来降低串联电阻，正如我们将在第

（第 6 章和第 7 章。）随着 tie 增加，电子在凹口中的俘获所造成的影响变得更加重要。更严重的是，当导带边缘的尖峰变得高于半导体 2 中性区中的导带边缘时，如图 5.1 Ie 所示，上述分析失效。来自异质结 n 型侧的电子输运现在受电子越过由该尖峰所形成的能量势垒的热电子发射限制，且 In ∝ exp(-qφBn/kT)，其中 φBn 现在大于 (Ec2 - Ec1)/q。当施加正向偏置时，该电压的一部分降落在每块半导体中的空间电荷区上。只有降落在材料 1 中的那部分外加偏置会降低电子从 n 型材料 1 流向 p 型材料 2 的势垒 φBn，并且随着外加电压增加，电流增长比 exp(qV/kT) 更慢。使用异质结所获得的器件性能改善因此仅对应于总带隙差的一部分。尖峰成为限制性因素的条件取决于 n 型和 p 型区中的掺杂，也取决于结上的偏置。正如我们在第 4.2 节中所见，当 p 区为重掺杂时，尖峰变得更具限制性，因为此时能带弯曲的大部分发生在 n 型材料中（Equ

（式 4.2.30 和 4.2.31）。即使该尖峰在低正向偏置下不限制电流流动，随着偏置增大，它也可能变为限制因素，这取决于结两侧带弯曲的相对减小。电流与电压的半对数图可以显示在较低正向电压下的扩散电流，以及在较高电压下的热电子发射限制电流 [图 5.11d（改编自 [8] 的图 1.4）]。在实践中，可以通过在适当距离内逐渐改变两种材料之间的组分（对结进行梯度化），以更复杂的制造工艺为代价来最小化尖峰和凹口。在对跨异质结电流流动的这一简要讨论中，我们看到异质结为我们提供了额外的参数，可用于调控在正向偏置下跨结注入的电子电流与空穴电流之比。这种额外的控制对于设计异质结双极晶体管非常有用，正如我们

将在第 6 章和第 7 章讨论。特别地，我们将在 7.6 节中看到，空穴电流的减小可以使异质结双极晶体管的高频性能远高于类似掺杂的同质结双极晶体管。5.4 电荷存储与二极管瞬态 在上一节中我们看到，pn 结上的正向偏置引起电子从 n 型区注入 p 型区，以及空穴向相反方向注入。在穿过结注入之后，这些少数载流子进入准中性区。由此产生的少数载流子分布既导致电流流动，也导致结二极管中的电荷存储。在本节中，我们考虑存储电荷、其与电流的关系，以及其对 pn 结对二极管偏置变化的瞬态响应的影响。在基本层面上，少数载流子的时间相关行为包含在连续性方程（方程

5.1.4). 因为这些偏微分方程是时间和位置的函数，所以可以对各种强迫函数和初始条件求解，以得出少数载流子的瞬态行为。由于若干原因，这在实践中通常并不这样做。首先，只有在特殊情况下以及对于只能近似真实电路条件的理想化强迫函数，才能获得显式解。因此，当该解只能近似适用于实际问题时，进行精确的数学求解几乎没有意义。不求解该偏微分方程的第二个原因是，二极管瞬态不仅由准中性区中存储的少数电荷支配，而且还是耗尽区中电荷储存的函数。因此，必须同时评估两种电荷储存的变化。研究瞬态问题的最佳方式是考虑物理行为

或直接由这些电荷引起。5.4 电荷存储与二极管瞬态 少数载流子存储 存储在准中性 n 型区中的单位面积总注入少数载流子电荷，可以通过对整个准中性区内的过剩空穴分布进行积分来求得。f WB Qp = q x" p~(x) dx(5.4.1)由于该区是准中性的，n 区在热平衡值之上含有 Qp/q 个单位面积额外电子，以平衡空穴的 +Qp 电荷。我们首先考虑长基区二极管，其中所有注入的少数载流子在到达 n 型区末端之前就复合了。为简单起见，我们还假设半导体的每个区域都是均匀掺杂的。由式 5.3.12 可知，少数载流子分布随着空穴向 n 型区更深处扩散而呈指数衰减。将式 5.3.12 代入式 5.4.1，并从空间电荷区边缘穿过准中性区进行积分，我们

求由存储在 n 型区中的空穴产生的电荷 Qp 为(5.4.2)存储电荷与电流一样，以指数方式取决于所加偏置。这种行为是预期的，因为对于电流和存储电荷两者而言，指数项均源自空间电荷区边缘处过剩少数载流子密度的大小。通过将存储电荷用相应的空穴电流表示，我们可以进一步理解其物理行为。利用 方程5.3.13 中空穴电流在 x = Xn 处的表达式并代入 方程5.4.2，我们得到如下简单方程 L2 Qp = ~Ip(xn) = TpIp(xn)(5.4.3)Dp 因此，对于理想长基区二极管这一情形，存储电荷是电流与寿命的乘积。这一关系是合理的，因为如果注入载流子的寿命更长，它们在复合前会向 n 型区中扩散得更远；于是存储的空穴更多。理想短基区二极管中的情况略有不同

用于处理它时，我们将空穴分布的表达式（式5.3.17）代入式5.4.1，得到存储的空穴电荷为(5.4.4)其中WB是n型区的长度（图5.5）。同样，我们可以将存储的空穴电荷用空穴电流表示（式5.3.18）为(WB - xn?Qp =2D(5.4.5)Jp p 尽管式5.4.5中Ip前面的常数群具有时间的量纲，但它并不是寿命，正如在长基区二极管的式5.4.3中所发现的那样。为了看出这组常数的物理意义，我们将式5.4.5改写为(5.4.6)

第5章 pn结中的电流

存储电荷量除以电荷进入或离开n型区的速率，恰好等于一个平均载流子在该区中停留的时间。因此，式5.4.6的右侧等于一个空穴穿过短基区二极管n型区的平均渡越时间T'r。少数载流子存储的瞬态行为。† 我们可以扩展少数载流子存储的物理图像，以定性讨论Qp的瞬态建立和衰减的性质。考虑一个初始未充电的理想长基区二极管的n区中空穴的行为，突然施加一个正向恒流源。在达到稳态之前，空穴必须被输运到准中性n区，以建立特定的空穴分布。理论上，在t = 0+时，由于n区在此时几乎没有空穴，因此可能存在大的空穴梯度。实际的梯度由电流的大小决定

![公式 t- t = 0](assets/formula/p0133_f1.png)

![公式 --](assets/formula/p0133_f3.png)

源。随着空穴被供给，存储的空穴电荷 QjI 随时间增加，结两端的电压增加以反映空穴密度的边界值。这种情况下的空穴瞬态增加的示意图如图 5.12 所示。达到稳态空穴分布所需的时间由稳态存储空穴电荷与电流源大小的比值给出（忽略空穴的复合以及存储在空间电荷区边缘附近的界面陷阱中的电荷）。二极管的关断时间受限于存储空穴从准中性区被移除的速度。当反向偏置突然施加在正向偏置的结两端时，电流可以迅速反向，因为空间电荷区边缘附近的梯度只需存储空穴数量的微小变化即可改变（图 5.13a 的曲线 1）。只要在边缘处存在足够的少数载流子

在空间电荷区边缘，二极管能够在反方向上传导大量电流。结保持正向偏置，直到耗尽区边缘附近被注入的少数载流子被移除。这意味着电流对时间的曲线（图5.13b）最初几乎是恒定的（由外部电路决定），并保持这种状态直到 t4，此时 p~(xn) 变为零。随后，（图5.13a 中的曲线 5 和 6），速率 at— (kTlq) In (IsIIo)Time(al(b)图5.12(a) 长基极理想二极管中过量存储空穴的瞬态增加，在时间零点施加恒定电流驱动，二极管初始未偏置。注意随着时间从 (1) 到 (5) 增加，x = Xn 处的梯度恒定，这表明注入空穴电流恒定。（插图所示电路。）(b) 二极管电压 Vo 与时间的关系。5.4 电荷存储与二极管瞬态 初始~分布 t = 0 p~t- Ca)(b)图5.13(a) 瞬态衰减

在长基极理想二极管中过量存储空穴的情况。在所示情形中，通过串联电阻施加的初始正向偏置在 t = 0 时刻突变为负偏置。（插图所示为电路。）(b) 二极管电流 10 随时间的变化。能够跨越空间电荷区输运的空穴变得越来越有限。随后电流的衰减时间尺度主要由准中性区中的载流子寿命决定。由于二极管的开关时间取决于必须注入或移去的存储电荷量，我们可以通过减少存储电荷来缩短开关时间。由式 5.4.3 可见，这种存储电荷的减少既可以通过限制正向电流来实现，也可以通过降低少数载流子寿命来实现。因此，对于给定二极管的最优设计，可能并不通过形成尽可能纯净的材料来最大化少数载流子寿命。事实上，在一些器件必须快速开关的应用中，r

复合中心被有意引入半导体中以降低寿命，从而使得存储的电荷很少。当然，关键问题在于以受控的方式引入这些“寿命杀手”杂质，以便在不将反向漏电流（式5.3.15中的-10）增大到不可接受水平的情况下减少电荷存储量。例如，可以在精确控制的温度下将金扩散到半导体晶圆中。通过限制正向电流来缩短开关时间的替代方法在集成电路中更为普遍地使用，以避免降低相邻器件所在半导体材料的质量。通过pn结的正向电流可以通过第3.6节中讨论的肖特基二极管钳位技术来限制。由于肖特基二极管具有比pn结更低的导通电压，因此可以通过放置一个肖

在 pn 结上并联肖特基二极管。于是 pn 结中的电荷存储减少，关断时间缩短。当然，额外的电流会流过肖特基二极管，但那里存储的少数载流子电荷很少。到目前为止，我们讨论了 pn 结准中性 n 型一侧的空穴存储。当然，在 p 区中也有类似的电子存储，可以推导出类似于式 5.4.2 和 5.4.4 的表达式来表示这种存储的电子电荷。二极管中存储的总少数载流子电荷是这两个分量之和。我们将发现，这些存储的少数载流子电荷、渡越时间以及二者之间相互关系的概念，在讨论 pn 结中的瞬态时很有用。为了处理

第 5 章 pn 结中的电流

瞬态问题，我们可以忽略多数载流子浓度的变化，因为多数载流子响应电介质弛豫时间 Tr = E /a 内的场变化，对于 0.1 D-cm 的硅，该时间约为 10- 13 s（0.1 皮秒）。这个时间比少数载流子的寿命（式 5.4.3）或渡越时间（式 5.4.6）短得多。对于集成电路器件，这些时间通常在 10- 12 到 10^{-3} s 之间。总结存储。在第 4.3 节中，我们考察了 pn 结中电荷存储的一种机制。我们看到，当耗尽区响应变化的反向偏置而扩展或收缩时，耗尽区边缘附近的多数载流子会移动。我们看到，耗尽区中的这种电荷存储可以用小信号电容来建模。由耗尽区中的电荷存储引起的电容通常用 Cj' 表示。一个例子是式 4.3.8 中推导出的突变结耗尽电容。S

![公式 Qv = -qNd(Xd - Xdo) = -V2E, qNd[(cpj -](assets/formula/p0134_f1.png)

类似地，正向偏置下准中性区中存储的少数载流子电荷的变化可以用另一个小信号电容来建模。该电容通常称为扩散电容（记为 Cd），因为少数载流子通过扩散穿过准中性区。我们可以利用式 5.4.2 中长基区理想二极管或式 5.4.4 中短基区二极管的定义 Cd = dQj dVa 来求出 n 区中存储的空穴对 Cd 的贡献。（因为 Qp 表示单位面积电荷，所以 Cd 表示单位面积电容。）由于两种二极管具有相同的电压依赖性，我们发现，一般而言，(5.4.7)其中 Qpo = IpoTp = qPnoLp(5.4.8)对于长基区二极管（其中 Ipo = qDpPlloi L,,），而 Qpo = IpOTtr = qpllo(Ws - xn)!2(5.4.9)对于短基区二极管（其中 Ipo = qDpPno/(Ws - x,J)）。同样，在存在该存储的情况下，可以直接向 Cd 添加分量来表示 p 区中的电子存储

是显著的。正如预期的那样，方程5.4.7表明，在反向偏置下Cd可以忽略，因为少数载流子存储非常小。在正向偏置下，Qp和Cd都随电压增加而指数增大。由上述可见，空间电荷区中的电荷存储（由C表示）与准中性区中的电荷存储的相对重要性强烈取决于结电压。在反向偏置下，准中性区中的存储可以忽略，由结电容表示的存储占主导地位。在正向偏置下，尽管C；增大（因为Xd减小），但Cd公式中的指数因子通常使扩散电容及其相关的电荷存储占主导地位。然而，对于实际问题的精确求解，在正向偏置区常常必须同时考虑两种类型的电荷存储。示例 结与自由载流子存储 一个突变pn结，长b

假设一个 Lp = 20 fLm 的二极管在 p 区掺杂 Na = 10 19 cm -J，在 n 区掺杂 Nd = lOl" cm-3。绘制电荷 Qp 作为外加电压 Va 的函数，其中 -3 < Va < 0.6 V。在同一坐标轴上绘制 Qv，即在结偏置时为了改变耗尽区电荷存储而添加到 n 区的电荷。5.4 电荷存储与二极管瞬态 解 对于这个 p+n 二极管，我们忽略向重掺杂 p 区的电子注入，并使用方程 5.4.8 计算 Qpo = 6.7 ×10⁻¹⁸ C em-2。Qp 通过乘以二极管因子得到。Qv 正好是 V = Vo 时存储在耗尽区中的电荷与 V = O 时存储在那里的电荷之差的负值。因此，使用方程 4.3.1，Qv = -qNd(Xd - Xdo) = -V2E, qNd[(cpj - Va)I/2 - cp)l2]，其中我们由方程 4.2.10 得到 cPj = 0.872 V。我们使用这两个表达式计算所附图中绘制的 Qp 和 Qv 的值。对于所有负偏置值，我们发现 Qp 为负

与 Qv 相比可以忽略。两种电荷存储均为负。在 0.5 至 0.6 V 之间的正向偏置下，两种电荷密度相等。在 0.6 V 时，Qp 为 84.3 nC em -2，约为 Qv 的 3.4 倍，而在更高电压下 Qp 远大于 Qv。这个例子强调，在反向偏置下，耗尽结处的电荷存储（Qv）最为重要，而在正向偏置下，少数载流子存储（Qp）占主导。80 60 40•在结束本节之前，我们简要讨论异质结中的电荷存储。我们再次考虑较宽带隙的 n 型半导体和较窄带隙的 p 型半导体，并假设扩散电流占主导。我们在本节前面已经看到，正向偏置下结的 n 型中性区中存储的过剩空穴数量 Qp（每单位面积）与中性区边缘处的过剩空穴密度成正比（方程 5.4.2）。由于该处的过剩空穴密度与电流成正比，因此数

存储的多余空穴数量也与电流成正比（公式 5.4.3 和 5.4.5）。我们在第 5.3 节中看到，注入到 p 型区的电子电流与注入到 n 型区的空穴电流之比在异质结中

第 5 章 pn 结中的电流

显著不同。因此，存储在 n 型区中的空穴数量（每单位面积）比在同质结中要少。对于给定的电子电流，空穴电流在异质结中明显小于同质结中存储的数量。减少的空穴存储使二极管具有更快的响应。异质结减少的电荷存储和更快的响应在异质结双极晶体管（HBT）中使用异质结时尤其有利；我们将在第 7.6 节讨论 HBT 的频率响应。5.5 器件建模与仿真 pn 结处电荷存储的性质极大地复杂了用于瞬态问题手工计算的等效电路的使用。例如，集成电路中二极管最频繁的用途是作为开关，在电路操作期间依次正向和反向偏置。在这种应用中，主导的电荷存储在瞬态过程中本身发生移动

![公式 = iL J (eqV,/kT) = iL (J + J) g . = ~](assets/formula/p0135_f1.png)

![公式 --](assets/formula/p0135_f2.png)

在扩散电荷与耗尽层电荷之间。为了在这种情况下进行手工计算，最成功的技术是：首先确定瞬态开始和结束时的总存储电荷。然后，通过将存储电荷的变化量 LlQ 除以使二极管开关的驱动电流 I 来计算开关所需的时间（习题 5.18）。当然，这种技术并不能准确给出二极管电流和电压随时间变化的图像。对于许多应用而言，这种细节并不令人关注，但如果它很重要，则可以对二极管进行分段线性近似。“分段线性”这一说法意味着，非线性电荷存储效应可以在一个小电压范围内用线性元件作一阶近似。如果电压增量取得足够小，这种近似就是准确的，并且通过将足够多的分段线性近似连接在一起，可以获得任意精度，以

表示给定瞬态问题中的整个电压变化。集总元件模型 尽管我们没有如此标注，但方程4.3.8和5.4.7中的小信号电容Cj和Cd是分段线性近似，因为它们用线性电路元件（电容器）来表示整体的非线性电荷存储效应。pn结的完整分段线性模型必须同时包含电导和电容，以表示通过二极管的真实电流。理想二极管中的电导（每单位面积）为（由方程5.3.15）gd = ~= iL J (eqV,/kT) = iL (J + J)(5.5.1)d dV kT ()kT 0 a 二极管的完整分段线性电路由gd与C.和Cd并联组成。J(FI图5.14)。由于我们仅讨论了基本的结工艺，图5.14中的电路未包含IC制造所用平面技术所固有的元件。我们将在第5.5节讨论这些内容。对于特殊应用，此类

作为对二极管在静态（直流）偏置工作点处的低电压正弦激励，使用图 5.14 所示电路进行分析可提供足够的精度。因此，它被称为二极管小信号等效电路。二极管小信号等效电路对于分析各种通信和线性放大电路特别有用。5.5 器件建模与仿真 1 v 图 5.14 二极管小信号等效电路——对结二极管非线性电流-电压关系的分段线性表示。对于长基区理想二极管，各元件值（每单位面积）由式 4.3.8 给出 Cj，式 5.4.7 给出 Cd，式 5.5.1 给出 gd。该等效电路仅对工作点附近的小偏移有效，在该工作点处计算 Cj、Cd 和 gd 的值。使用小信号等效电路以分段线性方式手工计算来分析电压的大变化很快就会变得繁琐

e. 由于复杂性，除大学生习题外，在所有情况下该问题都被迅速且欣然地交给计算机处理。要在计算机上进行分析，需指定一个初始状态，为此求出电流、电压和电容的起始值。然后允许条件发生微小变化，并计算新的值。为说明这一方法，考虑图5.15中的电路。初始状态取为对应于初始无偏置电路（图5.15中VS = 0）。在时间t = 0时，源电压Vs发生变化。由于电容器两端的电压不能瞬时变化，电容器的大小以及代表二极管的电流源的数值可由初始状态（在t = 0-时）计算得出。假定电路中的元件在时间增量Llt内保持这些值。在Llt结束时，二极管两端的电压已变为新值VD。这一新电压VD

然后用于计算等效电路各元件的新值，并以迭代方式重复该过程，直至二极管达到其最终状态。Rs.A 1 c:.~图 5.15 说明典型二极管开关问题的电路。源电压 Vs 在 t = 0 时从零变为 V。该问题的分析在正文中讨论。

第 5 章 pn 结中的电流

如果用计算机程序以分段线性方式分析图 5.15 的电路，操作序列可能如下：计算机操作 参数值 初始化 ID、C 和 VD，使 Vs = 0 时处于稳态。V[J = 0,I[J = 0, C = Co 设时间 t = 0。t = 0 将 V 设为新值。Vs = VI 递增时间。t=t+1lt Vs V[J 计算电流 IR 和 Ie。IR = --'— Rs Ie = IR - ID Iellt(IR - ID)计算 Lit 期间电压 VD 的变化。Ilt LiVD = -- =C C 计算新电压。计算新二极管电流。检验 ID 是否已达到其稳态值。否。继续。是。退出循环。计算新电容。（假设为突变结）。转到循环开头进行下一个时间增量。停止 分析持续进行，直至二极管电流在某个预定精度内接近其稳态值。计算机指令还可包括输出命令，以便可以绘制任何变量（如电压或电流），从而向用户指示

![公式 V[J = O,I[J = 0, C = Co t = 0 Vs = VI t=t+1lt v 1> = -- = --](assets/formula/p0136_f1.png)

![公式 -=-Vl-V = --Vl - v -](assets/formula/p0136_f2.png)

电路行为随时间变化的函数。这种分段线性数值方法可用于任何非线性电路，其中计算机仿真是研究整个电路行为的唯一合理手段。它是若干种替代计算方法（或算法）之一，这些方法使非线性问题的计算机求解成为可能。基于分段线性近似或其他技术的二极管及其他非线性电路元件模型，通常作为子程序包含在更精细的集成电路计算机分析程序中。在设计和分析集成电路时，使用这些计算机仿真程序是必不可少的。分布式仿真 上文讨论的分段连续分析引入了通过迭代求解来计算器件行为的思想。在该情形中，我们考虑了集总元件以帮助直观理解该概念，但更详细的器件仿真程序使用迭代

使用数值解来研究器件内电子过程的复杂物理，可以提供对器件工作更详细的洞察。为了讨论器件模拟，我们以一款流行的器件模拟器PISCES [10]为例。PISCES作为免费大学软件或作为可商业获得的“工业强度”、有支持的软件包广泛可用。其他模拟器共享这里描述的许多基本要素。PISCES在二维非均匀网格的每个点上求解泊松方程（方程4.1.10）5.5 器件建模与模拟以及电流连续性方程（方程5.1.3），针对一种或两种载流子，以模拟半导体器件在稳态或瞬态条件下的电学特性。通过以很少的近似求解这些控制方程，该模拟器在工艺和器件开发的早期阶段非常有用，可用于设计制造实验、理解器件工作，以及fin

d 潜在问题 [11]。泊松方程根据器件中的固定电荷和可动电荷描述静电势，可写为 v 1> = -- = -- p - n + IVd - P q (PF(5.5.2)Na -- u2 u+ -)E E E 其中 Nd 和 N;; 是电离杂质浓度（Nt ~ Nd 且 N;; ~ N,,），PF 是固定电荷密度（在考虑绝缘体时特别有用）。电子和空穴连续性方程描述载流子浓度：an 1 -=-Vl-V(5.5.3a)at q n 11 - ap 1= --Vl - v(5.5.3b)at q P P 量 Vn 和 Vp 是净电子和空穴复合率，可同时包括 Shockley-Hall-Read 产生-复合（式 5.2.9）和 Auger 复合（式 5.2.16）。用于复合率表达式中的寿命 Tn 和 Tp 可以是载流子浓度的函数。如同第 2.8 节讨论的工艺模拟器，首先建立网格；网格通常是非均匀的（常为三角形

) 并且包括由解析函数或由诸如 SUPREM（第 2.8 节）之类的工艺模拟器获得的掺杂分布。每个网格点关联三个方程：泊松方程以及针对两种载流子类型各自的一个连续性方程。在泊松方程和两个电流连续性方程的完整求解中，模拟器针对电势 1> 以及电子和空穴浓度 n 和 p，在整个可能包含若干具有不同电子材料性质的区域的结构中自洽地求解这三个偏微分方程。连续解析微分方程必须首先通过在模拟结构的 N 个节点中的每一个节点处将其转换为差分方程，在空间离散位置上进行描述（“离散化”）。每个节点代表其周围的小体积。考虑进入该体积的电荷净通量，连同其内部的源和汇，以守恒电荷和电流。

每个节点的行为主要取决于紧邻其周围的节点。然后在每个节点处计算电势和载流子密度。电流沿每个三角形的每条线段计算，而沿每条线段的电势梯度（电场）则计算为两个端点处电势之差除以连接它们的线段长度。然而，待求解的3N个代数方程组（一个为泊松方程，两个为连续性方程）是耦合且非线性的，无法直接求解。需要从某个初始“猜测”出发，通过非线性迭代方法获得解。每种可用的数值技术都涉及求解若干个大型方程组，方程总数约等于节点数的1至3倍。

第5章 pn结中的电流

在某些情况下，可以简化分析并减少计算时间。例如，当没有电流流动时，仅求解泊松方程即可（N个方程）。在其他情况下，仅需获得一种载流子的行为，因此可以将泊松方程与一个连续性方程一起求解（2N个方程）。这种类型的仿真对于多数载流子器件的有限分析很有用，例如MQS晶体管（MOSFET）（第9章和第10章）、JFET（4.5节）和MESFET（4.5节），也适用于没有正向偏置结的器件（例如电荷耦合器件和电容器）。然而，即使在多数载流子器件（如MOSFET）中，少数载流子效应也正变得越来越重要。例如，衬底电流和热载流子注入（以及栅极氧化物的退化）（第10章）会极大地影响MOSFET的设计。因此，对于仔细的MOSFET分析，需要考虑两种载流子类型（3N个方

![公式 PH1 - =fp(¢>k,nhPk](assets/formula/p0137_f1.png)

）。对于双极晶体管（第6章和第7章），必须包含两种载流子类型。

使用迭代时，计算过程的收敛速率对于减少迭代次数很重要。有些解以线性速率收敛，每次迭代误差减小的倍数大致相同。其他方法收敛得更快。两种常见的数值技术是Gummel方法和Newton方法。

在Gummel方法中，方程是顺序求解的。假设载流子密度固定，求解Poisson方程。然后将新的电势代入连续性方程，这些方程是线性的，可以直接求解。随后将得到的载流子浓度代回Poisson方程的电荷项，并用于Poisson方程的下一次迭代。由于任一时刻只求解一个方程，所求解的矩阵包含N行和N列。当方程之间的耦合较小时，分别求解每个方程效果最好。最重要的耦合是漂移电流项。因此，当电流较小时（例如在器件隔离结构中），Gummel方法收敛很快。当电流较大时（例如在电阻器中），它收敛很慢，甚至根本不收敛。

![公式 PH1 - =fp(¢>k,nhPk](assets/formula/p0137_f1.png)

在牛顿法中，每次迭代时所有变量都允许变化，耦合的代数方程组通过矩阵求逆同时求解。牛顿算法非常稳定，且收敛速度几乎与偏置条件无关。然而，由于电势、电子和空穴被同时考虑，必须求逆的矩阵其行数和列数都是单变量时的三倍。在相同网格下，3N X 3N 矩阵的求逆时间可能是 N X N 矩阵的二十倍。对于泊松方程和一种载流子类型，求解的是 2N X 2N 矩阵。对于有电流流动的单载流子问题，优先采用牛顿法。对于双载流子问题，牛顿法也是首选，但对于复杂的器件结构，其时间和所需计算机内存可能很大。另一方面，随着电流增大，Gummel 方法会变得越来越慢，甚至在大电流下可能根本不收敛。

尽管需要求逆的矩阵规模很大，但矩阵中包含许多零元素。如果每个节点仅依赖于紧邻的节点，则矩阵中包含对应于每个节点与自身以及与四个相邻节点（对于矩形网格）耦合的元素。此时，Gummel 方法的矩阵元素数量为 5N。对于牛顿法，单载流子解的矩阵元素数量增加 4 倍（2 X 2），双载流子解增加 9 倍（3 X 3）。增加更多物理效应或采用非矩形网格会增加矩阵元素的数量。然而，矩阵的复杂度仅随节点数线性增加，而不是随节点数的平方增加，因为许多非对角元素为零。

5.5 器件建模与仿真

与工艺仿真的情况一样，时间相关解是通过在离散时间增量上求解耦合方程组得到的。连续性方程（方程5.5.3）可以通过考虑时间间隔 !1tk 内发生的增量变化，并将这些变化仅与前一个时间步的变量值相关联来近似：(5.5.4)和 PH1 - Pk)(5.5.5)!1=fp(¢>k,nhPk tk 其中 j~ 和 fp 分别是方程5.5.3a和5.5.3b中描述的函数。也可以使用更复杂的算法，其增量取决于多于一个先前时间步的变量值。当参数在空间或时间上快速变化时，收敛可能很困难。当外加电压突然改变时，例如将阶跃函数电压变化直接施加到接触上，数值问题常常会出现。为了使解收敛得更快，计算的起始条件应被“猜测”为

![公式 PH1 - =fp(¢>k,nhPk](assets/formula/p0137_f1.png)

例如，这一猜测可以是略微不同偏置下的先前解、由先前解外推得到的解，或零偏置下的解。当对不同材料的区域进行建模时，必须指定界面处的边界条件。可以使用几种类型的边界，包括欧姆接触、肖特基接触、绝缘边界和反射边界。在欧姆接触处，表面电势以及电子和空穴浓度是固定的；准费米能级固定在该电极上所施加的偏置处；并且那里不能存在空间电荷。肖特基接触由电极金属与半导体之间的功函数差来定义，还可能由可选的表面复合速度来定义。绝缘边界由功函数来描述，该功函数决定表面电势。反射边界用于模拟区域的非接触边缘，使得电流只从器件流出

通过接触。在反射边界处，电位移法向分量之差必须等于沿界面的表面电荷密度。随着器件尺寸变小，必须考虑二阶物理效应，正如我们将在本书剩余部分看到的那样。为了准确描述器件的行为，仿真还必须纳入这些物理效应的模型。此外，随着集成电路上器件数量的增加，器件之间的互连变得越来越重要。例如，随着互连彼此靠近放置，它们之间的电容占总电容的比例越来越大，不能忽略。在一些电路中，互连的电阻和电容与有源器件本身的性质同样重要。因此，已有仿真工具可用于仿真集成电路互连系统的行为

此外，还有用于分析有源器件本身的程序。正如我们在第2.8节中所见，正确分配节点（网格点）在器件仿真中至关重要，因为它同时影响仿真时间和内存需求。计算次数随网格点数量的增长快于线性增长，通常以1.5–2范围内的幂次增长。为了有效分配网格点，

第5章 pn 结中的电流

宜在特性变化快速的区域放置更多节点，而在特性变化缓慢的区域放置较少节点。同样，对于小尺寸和非平面器件几何结构，网格必须与器件形状相当良好地吻合（图2.40）。不规则网格结构允许分析任意形状的器件，并允许在某些区域细化网格，而不会不必要地增加其他区域的网格点数量。

然而，不规则网格比矩形网格更难指定，而网格的自动细化（“重网格化”）在关键变量快速变化的区域很有用。最初指定的网格可以是粗矩形网格。然后粗网格被自动细化，并可能转换为三角形网格，直到它足够精细以准确表示该结构。当器件具有复杂的掺杂分布时，这种重网格化尤其有价值。最初，可以在掺杂变化快速且预期电势变化快速的区域细化网格。在仿真过程中，诸如电荷密度或电势等量的空间变化可能增大，从而降低数值精度。先进的仿真器可以在仿真过程中自动重新分配网格点以提高精度。例如，可以首先基于掺杂的突变细化粗网格。在仿真后期，网格可以被细化

基于电势突变的。

随着计算机能力的不断增强，工艺、器件和电路仿真的组合正越来越多地被用于提供设计先进器件和电路所需的洞察力，同时将大量实验的高昂工艺成本降至最低。此外，非常小的器件和复杂的制造工艺使得从实验结构中难以获得对支配器件工作因素的物理洞察力和定量理解。

由于仿真的许多要素，如节点细化和图形输出，是工艺、器件和互连仿真所共有的，因此耦合仿真器能够高效利用计算机资源，从而全面理解支配器件工作的因素。工艺仿真器包含用于求出器件中几何结构和杂质分布的模型。工艺仿真器的这些输出用作器件仿真器的输入，器件仿真器提供有关器件内部状态的信息以及电学端特性。电势、场和载流子浓度的内部分布提供了对器件行为的理解，并允许改进器件结构（例如，降低峰值电场）。从端特性和器件版图中提取的器件参数用于电路仿真器，以预测电路开关特性和其他

电路性能参数。

5.6 器件

集成电路二极管 要利用集成电路技术形成最简单的pn结二极管，只需将p型区域扩散到n型晶圆中，并在晶圆正面和背面制作接触（图5.16）。然而，如果二极管是集成电路的一部分，通常会在同一晶圆上形成许多pn结，而如上所述的简单扩散会导致所有n区在电学上相连。当然，这通常会妨碍所需的电路工作。二极管之间，或者更一般地说，集成电路中器件之间不需要的直流互连，可以通过用绝缘氧化物和始终保持在反向偏置下的pn结的组合将它们包围起来而加以避免。该氧化物通

通常在二极管的两侧使用，而二极管下方则使用pn结隔离将其与下方的硅衬底隔开。这种氧化物与结隔离的组合被频繁使用。我们通过考虑一个二极管阵列来说明集成电路中二极管结构的一些方面。为实现隔离的二极管阵列，我们通常从p型晶圆开始，在其上生长一层薄的n型外延硅层，如图5.17a所示。“外延层”对于数字逻辑开关电路通常为0.5-5 /-Lm厚，对于线性电路则厚达5-20 /-Lm（因为工作电压更高）。外延层-衬底界面处的pn结只要处于反向偏置，就在垂直方向上提供电隔离。衬底通常为相对轻掺杂的p型材料（典型值为20 Ω·cm，Na = 7 ×10¹⁴ cm-3），以提供宽的耗尽区，从而降低不期望的或“寄生”的结电容

在有源区与衬底之间并维持高击穿电压。n-epi p-substrate(a)p-substrate(b)Si02 p-substrate p-substrate(c)(d)图5.17 用于在集成电路中形成隔离结二极管的平面工艺步骤：(a) 通过在p型衬底上生长n型外延层形成衬底结；(b) 贯穿n型外延层厚度进行局部氧化（LOCOS）以形成横向隔离；(e) 将浅p型二极管扩散入外延层；(d) 将高掺杂n型扩散入n型外延层以对n型区提供欧姆接触。（e和d部分中垂直比例已放大。l;L1O S; —:':.\~~~I -r.-:, 0:: 4:~;!& K -:.!:;.

第5章 pn 结中的电流

外延层生长之后，接下来的步骤序列包括光刻掩模、刻蚀和氧化物生长，以形成隔离的氧化物区域网。氧化物可以通过第2.6节中所述的硅局部氧化（LOCOS）工艺形成，或许在生长氧化物之前结合对隔离区中硅的一些刻蚀。由于氧化物必须完全贯穿外延层的厚度（图5.17b），LOCOS工艺只能为厚度约达1 μm的外延层提供隔离。对于更厚的外延层，可以使用“沟槽隔离”工艺（也在第2.6节中描述）。在隔离区中，沟槽被刻蚀贯穿外延层的整个厚度（并稍微进入衬底以容纳工艺偏差）。在沟槽壁上生长一层薄氧化物，然后通过化学气相沉积氧化物或多晶来填充沟槽的其余部分

![公式 -=-.:':. -r.-:,](assets/formula/p0139_f2.png)

硅。沟槽外多余的沉积材料通过抛光去除。这种氧化物隔离与pn结隔离的组合形成了一个“阱”或“槽”，随后在其中制造集成电路器件。

隔离之后，制造pn结二极管的下一步是引入扩散的p区，同时保持扩散时间相对较短，以便在n型阱内形成pn结（图5.17c）。此时重要的是使两个空间电荷区——一个来自二极管结，一个来自衬底隔离结——不发生接触。无论“最坏情况”电路工作期间二极管结和衬底结上施加何种电压，恰当的设计都必须确保它们不接触。由于更高的反向偏置会加宽空间电荷区，因此厚度和掺杂剂浓度应选择为与最高反向偏置条件相容。如果这两个空间电荷区确实相遇，这种情况用穿通这一术语来描述，因为分隔两个p区的准中性n区被“穿通”了。在这种条件下，二极管的p区和p型衬底不再隔

![公式 -=-.:':. -r.-:,](assets/formula/p0139_f2.png)

ated，且它们之间可以流过大的电流（习题 5.20）。

下一步是从晶圆顶部与二极管的两侧都形成电连接。首先，向 n 型区域添加一个高掺杂的 n+ 接触扩散区（图 5.17d），以实现良好的欧姆接触。（正如我们在第 3 章中所看到的，铝不会与轻掺杂的 n 型硅形成欧姆接触。）在接触区打开之后，通过用铝覆盖晶圆、通过选择性刻蚀限定铝的图形，并使铝合金化以与硅衬底形成良好接触，从而完成二极管。（在图 5.17 中，如同大多数集成电路横截面草图一样，为清晰起见，垂直尺寸已被夸大。）

然而，通过上述工艺制造的集成电路二极管有一个严重的缺点。为了获得相对较大的载流面积，希望电流垂直地流过二极管。然而，这要求多数载流子电子通过一条包括两个 pn 结之间长而薄的 n 区的路径流向结区。这条路径非常像第 2 章末尾所描述的夹断电阻。对于典型的外延层电阻率 0.5 Ω-cm 和典型的集成电路尺寸，这条路径引入的串联电阻为几千欧姆。如此高的串联电阻会产生足够的欧姆压降，即使在相对较低的正向电流下，也会使 pn 结偏置沿其长度方向发生变化。由于在正向偏置下电流与结电压呈指数关系，因此会向最靠近 n+ 接触区的结区出现电流集边，如图

![公式 -=-.:':. -r.-:,](assets/formula/p0139_f2.png)

![公式 n+ --{ }--](assets/formula/p0139_f3.png)

ure 5.ISa。二极管的有效面积将小于其几何面积，导致许多不良效应。

5.6 器件

),1\I&Z )2:';00

图 5.18(a) 外延层中的高串联电阻使电流"拥挤"至最靠近 n+ 欧姆接触的 pn 结部分。(b) 低电阻的 p n+ 埋层使电流均匀地流过整个二极管面积。为消除这一问题，在生长外延层之前，在衬底上形成重掺杂 n 型区（图 5.19a）。该区域通常包含在每个结区下方。在外延层生长并完成上述氧化和扩散之后，结构如图 5.19b 所示。通过使用这一 n 型材料埋层，串联电阻降至几欧姆，这通常是可以接受的，并且电流相对均匀地流过整个二极管面积（图 5.18b）。埋层的一个额外优点是，它降低了表面 p 区与衬底之间发生穿通的可能性，因为添加的施主在

![公式 -=-.:':. -r.-:,](assets/formula/p0139_f2.png)

![公式 n+ --{ }--](assets/formula/p0139_f3.png)

隐埋层抑制了空间电荷区向 n 型区的扩展。尽管穿通被抑制，但隐埋层的存在可能会降低结二极管的击穿电压，因为它限制了空间电荷区，从而增大了最大场。引入隐埋层确实给集成电路生产增加了一些制造复杂性。首先，由于隐埋层杂质是在外延生长之前加入的，这些杂质要经历生长所需的热循环以及所有后续工艺步骤。这意味着必须使用扩散慢、相对不挥发的杂质。需要慢扩散以保持器件所需的尺寸；不挥发性则是为了避免在其生长期间对外延层产生自掺杂。在实践中，使用砷或锑作为隐埋层掺杂剂可获得相对良好的结果。p 型扩散是

n 采用硼进行，硼的扩散快得多。砷用于后续的浅 n 型扩散。由于缺乏具有砷或锑那种理想慢扩散特性的 p 型掺杂剂，使得制造实用的 p 型埋层变得困难。n+ n~pir— ~--{}-- p-substrate p-substrate(a)(b)图 5.19 (a) 在生长外延层之前，可以将重掺杂埋层扩散到 p 型衬底中；这降低了与二极管串联的电阻。(b) 一种包含埋层的集成电路二极管。

第 5 章 pn 结中的电流 总结

由于 n 型埋层收窄了半导体的 n 型区域与 p 型衬底之间的空间电荷区，它增加了外延层与衬底之间的寄生电容。这是埋层通常仅引入有源区下方的原因之一。引入埋层的一个不可避免的缺点是，与其高杂质密度相关的应变会降低其上方外延区中的寿命和迁移率。由于这是器件的关键区域，交通照

在此应用中，性能的能量效率不仅会受到影响，缺点可能很严重，但砷的缺点比锑少。LED降低了所用电力的成本，但其长寿命（数年）大大减少了更换失效灯所需的劳动。最优设计需要选择一种埋层掺杂，以在这些缺点与促使加入埋层的优点之间取得平衡。作为关于集成电路用结二极管实际方面的最后一个主题，我们对表格和诺模图在设计与分析中的广泛使用给出一些视角。由（1）进入恒定背景掺杂的高斯扩散分布和（2）互补误差函数分布形成的pn结的特性。示例：计算LED的效率。计算一个LED的效率（光功率输出/电功率输入），该LED在电流为1 rn时产生2×10¹⁵光子/秒、波长为0.8 fLm。

A 以 1 V 提供。向恒定背景掺杂中的情况已由 Lawrence 和 Warner [12] 发表。这些作者通过寻找结方程的精确解而得到结果。解 每个光子的能量为 1.24 eV /A (fLm) = 1.24 eV /0.8 = 1.55 eV = 2.48 × 使用计算机程序。他们的计算允许确定结电容、总耗尽层厚度以及结两侧耗尽层的宽度。参考文献 [12] 以特别有用的方式给出了数据。要利用 Lawrence 和 Warner 的结果，必须知道恒定掺杂区域的背景掺杂剂密度以及从表面进行扩散处的掺杂剂密度。这些数据

指定一族曲线，这些曲线是将输出数据作为总结电压的函数绘制的。由于这是一项密切相关的计算，Lawrence-Warner分析还提供了最大结电场随结两端总电压变化的曲线。参考这些结果可以为集成电路设计者提供一项主要的、节省时间的辅助手段，并且可以作为详细数值器件仿真的有用前奏。自由载流子的连续性方程是一个偏微分方程，它说明了导致载流子密度增加或减少的机制，是半导体器件分析的有力工具。通过求解少数载流子的连续性方程，复合所释放的能量和动量由一个第三自由粒子带走。由于硅表面存在额外的局域态，并且通常还存在空间电荷区，因此表面复合可能成为一个额外的重要的。最终

注意，尽管我们在本节中描述的 LOCOS 隔离技术经常用于 IC 设计中，但小几何尺寸电路往往采用更新的技术。例如，2.6 节中描述的沟槽隔离工艺在器件之间产生绝缘二氧化硅区域，而没有 LOCOS 工艺的逐渐过渡。这种更新的技术显著减小了隔离区域所需的面积。在 pn 结附近的准中性区中，我们可以得到载流子密度。准中性区边缘处少数载流子密度的边界值可以写成所加结偏置的函数。利用这些边界值以及电流作为函数的定义关系，结二极管中的瞬态行为由存储少数载流子的电荷和放电所支配。表面复合通常用一个称为表面复合速度的参数 s 来描述。

自由载流子，以及通过存储的耗尽层电荷的变化。这些电荷分量是电压的非线性函数，因此线性电路表示仅在小的偏置变化下近似有效。可以建立小信号等效电路，用电容器来表示电荷存储。该电路可以分段使用。

在高效正向偏置二极管中（即在空间电荷区复合很少的二极管），载流子从二极管一侧的中性区注入，穿过变窄的空间电荷区进入中性区，在那里它们被复合。对于几个具有重要实际应用的简单情况，可以在稳态下获得电流-电压特性。这些解可导出理想二极管方程 1 = 10 [exp(qVa/kT) - 1]。

在大多数情况下，对超大信号瞬态进行精确计算需要关注过剩载流子的寿命概念。载流子在中性区扩散并与多数载流子复合。在相关情况下，复合速率决定了载流子寿命，它是复合中心特性的函数。这些复合中心由禁带内具有能量的局域电子态组成，通常靠近本征能级。对于间接带隙半导体，如硅，电子与空穴的复合需要动量变化以及能量损失。因此，直接复合不太可能发生，载流子通过带隙中心复合，如第5.1节所述。pn结二极管是集成电路的基本构建模块。广泛使用氧化物区域作为隔离元件以避免意外

然而，在直接带隙半导体中，例如砷化镓，不需要动量的变化，电子和空穴可以直接复合，电子从导带落入价带填充空穴。由这种跃迁产生的能量通常以光子形式发射出来，光子可以从设计适当的半导体结构中逸出。这种发光二极管（LED）尤其在反向和低正向……

参考文献(b) 鉴于(a)的结果，电荷配置是否合理？证明由方程5.3.15描述的特性所预测的极限反偏电流。在硅中，集成电路的条件可以通过参考已发表的、由结方程数值解获得的曲线来得到。红外LED广泛使用。红色LED通常用于家用电器中的指示器和小型显示器（例如时钟）。发射的颜色与带隙有关，当存在极高密度的载流子时，会发生俄歇复合。在俄歇复合中，

第5章 pn 结中的电流 习题

参考文献

![公式 plane x = - W /2 on the p-type side :/ ~ I--- WI2 = /I](assets/formula/p0141_f2.png)

。ICs 器件的值低两个数量级以上。）5.8 空穴越过正偏 pn 结注入到比 Lp（空穴扩散长度）长得多的 n 区。利用式 5.3.12 证明，Lp 是空穴在 n 区复合前扩散的平均长度。 6. 1. L. MOLL，《半导体物理学》，McGraw-Hill，纽约，1964，第117页。 C. M. WOLFE、N. HOLONYAK, JR. 和 G. E. STILLMAN，《半导体的物理性质》，Prentice-Hall，Englewood Cliffs，NJ，1989，第9章：异质结构。(d) 如果图 P5.3b 所示的补偿正电荷密度存在于硅中，计算 NdO 的值，使得 (c) 部分的场将存在。将此表示为自由电子密度的分数。 7. P. U. CALZOLARI 和 S. GRAFFI，Solid-State Electron，15，1003（1972）。 8. B. L. SHARMA 和 R. K. PUROHIT，《半导体异质结》，Pergamon 5.9* 对于理想 pn 结中的正偏电流，

Press, Oxford, 1974, 第1.1节。H. KROEMER，VLSI Electronics Microstructure 第4章，并由此注意其离电中性有多近。9. H. UNLU 和 A. NUSSBAUM，Solid-State Electron，30，结二极管，证明空穴电流与 Science，第10卷：VLSI 中的表面与界面效应，硅块有多接近。 (使用 x = 0 处的值)。1095 (1987)，总电流可通过改变相对 ed. N. G. EINSPRUCH 和 R. S. BAUER，Academic Press，10. R. W. DUTTON 和 Z. Yu，Technology CAD：计算机 Orlando，1985。5.4t 如果电子的复合发生在结两侧的掺杂。如果我们称 Simulation of IC Processes and Devices，Kluwer Acad- G. W. NEUDECK，The PN-junction Diode，第II卷 Mod- 空穴电流与总电流之比为 ')', 通过类施主复合中心表示 '}'，emic Publishers，Boston，1993。ular Series on Solid-State Devices，Addison-Wesley Inc，作为 Nu 和 Nd 的函数。计算 '}' 对于

一个硅 pn 结的横截面（该位点的 Tn 可以粗略估算 11. K. M. CHAM, S.-Y. OIl, D. CHIN, and 1. L. MOLL, Reading, MA, 1983. 结，其 n 侧的电阻率为 0.001，通过考虑自由电子进入一个区域 计算机辅助设计与 VLSI 器件开发，D-cm，而 p 侧的电阻率为 1 fl-cm。假设其中其热能 ~kT 小于能量 Kluwer Academic Publishers, Boston, 1986, Tp = 0.1 Tn，并且两个中性区都比与库仑吸引相关的载流子被吸引到中心。发生这种情况时的半径描述了可以取为等于 (Tn'5.lOt 一个 pn 结二极管具有图 P5.1O 所示的配置。5.1 * A 0.6 fl-cm，n 型硅样品包含 1015(a) 基于此获得 (Tn 的表达式，假设(b) 在时间 t = 0 时光被关断。计算 cm -3 产生率

复合中心位于该模型处，并对硅在300 K时进行评估。1. Na = Nd = No » ni•总空穴密度的时间响应，并用(Tn =(Tp = 10- 15 cme求出本征费米能级。2. W « L，少数载流子扩散长度；(b) 考虑(Tn寿命对温度的依赖性。热速度为107 cm s - 1，并假设VIii = 107 cm S-1，由该模型结合其他与温度相关的项，电子俘获率如何3. 所有扩散系数 = D，所有寿命 = T。5.3（本题旨在提供关于半导体中电中性概念的视角。）对于该中心是否依赖于温度？（假设该中心存在于非本征硅中。）4. 空间电荷区宽度 « w。该中心存在于非本征硅中。(b) 计算在以下区域中的产生率：5. 外加电压为VB，其中VB »As

假设图 P5.3a 中自由电子的分布可以在没有中和电荷的硅块中维持，则只有少数载流子浓度被显著降低到其平衡值以下。5.5t 第 5.2 节中通过复合中心进行的复合分析假设了低水平注入且无电流流动，因此我们可以取 n1 = 10^15 cm^-3，W = 1 μm，Dn = 7 cm² s^-1，并求出过剩载流子衰减的特征时间。T = 300 K。按照类似的分析，求出在可忽略宽度的薄片中单位面积单位时间产生的光生电子-空穴对。6. 在 x = +W 处复合速度为无穷大。5.2* 光入射到掺杂有 10^16 cm^-3 施主的硅棒上，产生 10^21 cm^-3 s^-1 的电子-空穴对，并在整个样品中均匀产生 Go 空穴-电子对。如果一束光在整个样品中均匀产生 Go 空穴-电子对。存在 10^15 cm^-3 的体复合

nation centers at E; with"effective lifetime" in the opposite case of high- along the x-direction is incident on the diode at the(a) Calculate the field and current at x = 0 that is reo plane x = - W /2 on the p-type side electron and hole capture cross sections of 10- 14 crn2 level injection in an n-type semiconductor, assum- quired to sustain this distribution of free charge. (Note ing that charge neutrality holds. Let n' = p' » no,(a) Calculate the steady-state hole and electron con- that both a drift and diffusion component will be centrations with the light turned on. Po, and compare the decay time or effective lifetime I Light present.):/to that found in the casc of low-level injection for both (Tn i= (T and (T~ I--- WI2=(T P Jl"/I I 5.6 Consider the continuity equation for minority- I carrier holes that are injected across a pn junction into: P n an n-type region that is short so that recombination I of the holes takes place essentially only at the contact x at x = WB• Show by

直接使用式 5.3.10 可知，空穴沿 x 方向呈线性分布，正如式 5.3.17 所发现的那样。o o W_x W-x 5.7 一个理想 pn 结二极管具有长的 p 区和 n(a)(b)区，并且在空间电荷区中的产生或复合可忽略不计，因此电流-电压 FIGURE P5.3 FIGURE P5.1 0

第 5 章 pn 结中的电流

(a) 假设低水平注入，求并画出二极管中性区中的(b) t 如果能够将 n 层完全耗尽，在部分 a(i) 的条件下，你预期流过少数载流子浓度会发生什么？接触 A 的电流会发生什么变化？解释你得出结论的原因。
(b) 用 Go 和二极管特性计算光照二极管中流过的电流。5.14t 一个结面积为 10^{-5} cm² 的硅二极管由(c) 用与二极管相关的常数表示，当光束被移除时（稳态）流过什么电流 [13]？均匀掺杂的 p 型区制成，该区具有 5 X lOIS 受主 cm-3，并与掺杂有 1015 施主 cm-3 的 n 型区形成突变结。该二极管 5.11 * 考虑一个理想的、长基区的硅突变 pn 结二极管，具有均匀横截面且两侧掺杂恒定，可由最简单的理论充分描述；即一维流动且以体复合为主。

![公式 N = lOIS cm-3 N = 1016 cm-3 T = 10-S s = T A = 10-4 cm²,](assets/formula/p0142_f1.png)

![公式 1017 cm-3, Tn = 10-6 s, Nd = lOIS cm-3, and Tp = lO-S s.](assets/formula/p0142_f2.png)

在结的另一侧。该二极管由 1 Ω·cm p 型和 0.2 Ω·cm n 型材料制成，其中少数载流子寿命分别为 Tn = 10^{-6} s 和 Tp = lO-s s。该二极管组合及少数载流子在正向偏置下的输运是通过纯扩散进入中性区，从空间电荷区边缘开始。（“理想”意味着空间电荷区内的效应可忽略不计，并且少数载流子仅通过电荷中性区中的扩散机制流动。）该结二极管将用于一个需要整流比的电路，该整流比为正向电流 IF 与反向电流 IR（IIF/IRI）在 0.5 V 时为 104，最大反向饱和电流为 100 nA。空间电荷区中的复合-产生可忽略不计，并且每个区域中的少数载流子寿命为 100 ns。(a) 内建电压的值是多少？(b) 计算施加时空间电荷区边缘处的少数载流子密度。

(b) 二极管电压为 0.589 V（23 × kT / q）时的最高温度是多少？仅考虑主要的温度依赖性（即忽略 D、jL、Tp 以及 Nc 和 Nv 随温度的变化）。在此温度下性能是否足够？(c) 在 (b) 部分所施加的偏置电压下，画出结两侧多数载流子和少数载流子电流随距结距离的函数关系。(d) 计算在 (b) 部分所施加的偏置电压下，少数载流子和多数载流子电流大小相等的平面位置。

5.15 证明在 Un = Up 的 pn 结空间电荷区中，当 p = n 时复合速率最大，如方程 5.3.23 所示。

5.16† 利用方程 5.3.25 之后段落中给出的硅结二极管数值，并结合该方程本身，绘制在半对数坐标下 I,/ Ir 与所加电压 Va 的关系图。

al regions of a pn-junction diode forward bias. 该二极管由一个突变结组成，在正向偏置下具有显著的 复合 在空间电荷层中。假设(a) 注入的空穴电流是注入的 5.17 考虑一个突变二极管，偏置使得 (CPi - 电子电流。 Va) = 5 V。该二极管具有以下特性：Na =1017 cm-3， Tn = 10^{-6} s， Nd = lOIS cm-3， 以及 Tp =(b) 对复合的净速率 在 lO-S s。 空间电荷层等于电子在 p 型区复合的净速率的一半。(a) 使用公式 5.3.29 确定比值 J,/Ig 证明总二极管电流由以下给出(取 Xi = Xd)。 通过将一个描述空间电荷区复合电流的项加到空间电荷区边缘的扩散电流之和上。(b) 讨论该比值的预期温度依赖性。 5.1St 一个理想的短基区二极管由突变结制成

5.13 考虑问题4.10横截面中所示的集成电路结构，其中一个结中Nd» Na且Na = 10^17 cm^-3。（假设n区为重掺杂。）p区在空间电荷区边缘与所有复合发生的接触之间的宽度为3 µm。二极管的面积为10^-5 cm²。
(a) 忽略串联电阻但考虑所有结，画出当(i)电压Vc（两种极性）施加到接触C且接触A接地而接触B保持开路时，以及(ii)电压VB（两种极性）施加到接触B且接触A接地而接触C保持开路时，电流测量中预期看到的两组I-V特性曲线。
(a) 如果0.5 mA流过二极管，计算存储在中性p区中的电荷。
(b) 确定正向偏置下存储在变窄的空间电荷层中的电荷。
(c) 电流源需要多长时间来改变，而不是

少数载流子分布为 0.5 rnA，使二极管从“关断”状态切换到在准中性区内达到稳态。条件（Va = 0）到电流为 0.5 rnA 的稳态？（即，比较两种情况下的物理过程。）5.19 考虑正向偏置下肖特基二极管的小信号等效电路。将该电路与图 5.14 所示的 pn 结二极管电路进行比较。讨论两个电路的差异和相似之处。5.20 定性地考虑穿通对图 5.17d 所示结构的影响如下：(a) 画出在 n 处的能带图

n 型外延层，n+ 埋层是过剩少数载流子的有效吸收区。沿一条穿过扩散 p 区中部并延伸到衬底的轴处于热平衡；(b) 在衬底接地的情况下，考虑在上方 pn 结施加足够的反偏，使得外延 n 区与 p 衬底之间的结变为正偏。当这种情况发生时，衬底中的空穴可以注入到上方 p 区。（在稳态下，流过空穴的空间电荷限制电流。）画出这种条件下的能带图。5.21* 计算理想长基区硅二极管的小信号增量电阻和电容，使用以下参数：N = 10^15 cm^-3，N = 10^16 cm^-3，T = 10^-5 s，τ = τ_d，a'n p，A = 10^-4 cm²，T = 300 K。图 P5.23(a) 对于 0.1、0.5 和 0.7 V 正偏。(b) 对于 0、5 和 20 V 反偏。5.24

在高电流密度下，施加在二极管两端的电压中有相当大的一部分会降落在器件的中性区上。(c) 如果该中性区长度为0.1 cm，求 p 型准中性区的串联电阻。在考虑实际二极管的响应时，必须将这个电阻添加到模拟理想二极管的元件中。对于在结的轻掺杂一侧具有 Nd 施主的一侧突变结，求使 Va 的10%出现在 n 型中性区两端的电流和施加电压 Va。假设横截面积为 10^{-5} cm²，n 型硅中中性区的长度为 10 fLm，Nd = 5 ×10¹⁵ cm-3，Tp = 1 ns。5.22 一个 pn 结最初处于截止状态。将一个电流阶跃施加到该器件上，其极性使器件导通。从物理上解释为什么空间电荷区宽度变化所需的时间要短得多。


