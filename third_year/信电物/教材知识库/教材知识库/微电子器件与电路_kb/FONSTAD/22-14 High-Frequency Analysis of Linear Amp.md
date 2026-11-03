---
book: "Microelectronic Devices and Circuits"
code: "FONSTAD"
chapter: "14 High-Frequency Analysis of Linear Amplifiers"
sid: "22"
start_page: 477
---

## 14 High-Frequency Analysis of Linear Amplifiers

> 页码 477–509

既然我们已经研究了各种线性放大器配置的偏置和中频分析，并开始理解放大器设计的一些问题，本章我们将转向高频下放大器工作的考虑。器件、电路和系统设计者面临的一个普遍问题是如何从其设计中在越来越高的频率下获得越来越高的性能。为了我们自己做到这一点，我们将在此考虑线性放大器高频分析的几个方面。首先，我们考虑用于确定任意放大器设计中频频率范围界限的技术。然后，我们研究一些特定构建模块电路的高频行为，以试图深入了解我们应该期望各种常见放大器配置如何表现。最后，我们通过考察品质因数来结束，通过这些品质因数可以

在评估时不受使用它们的电路所施加的任何附加约束的影响。14.1 确定中频带范围的边界 在 11.2 节中，我们引入了放大器中频带频率范围的概念；我们说过，中频带范围在低频侧由我们称为 OLO 的极限界定，在高频侧由 WHI 界定。低于 OLO 时，我们为级间耦合和旁路电阻而添加到电路中的各种电容器不再是有效的短路。低于 OLO 的频率处增益小于中频带范围内的增益。高于 WHI 时，晶体管本身固有的电容器开始将大量信号电流分流到器件有源区周围，增益再次低于中频带范围内的增益。我们现在的任务是确定给定电路的 WLO 和 W H I 是多少。我们将描述的方法，即开路和短路时间常数方法，基于严格的线性电路分析，我们不打算在此复现这些分析，只是提及它们以表明这些方法在理论上是充分有据的。正如我们将在进行过程中指出的，它们是近似方法，只给出近似的边界。因此，就像我们学过的许多内容一样，它们需要建模技巧才能有效实现。我们首先考虑 WH]。然后我们做一个例子，并简要看一下 WLO。14.1.1 开路时间常数方法

常量 为确定OHI，我们需要知道在什么频率下一个或多个各种本征电容器——对于双极晶体管是CC和C，对于FET是Cgd和C——开始将可观的电流分流到与它们并联的电阻旁路。可以证明，我们可以通过对每个本征电容器单独考察、在假定所有其他本征电容器仍为理想开路的情况下计算与它们并联的电阻、然后将wm取为如此计算出的各种RC乘积的加权和，来获得OHI的保守估计。具体而言，该方法的过程如下：1. 选取一个本征电容器，称其为Cj，并假定所有其他本征电容器均为理想开路。2. 在所有独立源置零且所有其他本征电容器视为开路的情况下，确定与Cj并联的电阻，称其为Ri。3. 计算oi，定义

ed as (Rj Ci)-l。4. 对所有本征电容器重复步骤1至步骤3。5. 当已对所有相关电容器计算出wi后，计算w&，其定义如下：r(14. la)which is also(14.lb)$$
Disconsion.Applying Eq.(14.1a),we calculate that\omega_{\mathrm{H I}}^{*}is(1/1+1/5+1/10+1/30+1/50+1/100)^{-1}=(1.363)^{-1}=0.73MHz.Clearly the lowest open-invariant breakingin frequency,1MHz,dominates this result,and the poles at5and
$$讨论。应用式14.1a，我们计算出 H I * 为 1/1+1/5+1/10+1/30+1/50+1/100 -1 = 1.363 -1 =0.73 MHz。显然，最低的开路不变性破缺频率，1MHz，主导了这一结果，而位于5和

线性电路分析告诉我们，所讨论放大器的实际中频带高频转折点WHI将始终大于或等于ohI。即，@HI@fir(14.2)这种估算@HI的技术称为开路时间常数法。注意，如式(14.1)那样将各个转折频率相加，会使最小的oi获得最大的权重。它还会导致whI低于任何单个ai。例题。考虑一个包含六个限制高频性能的电容器的放大器。对应于这六个电容器的开路转折频率w i分别为1、5、10、30、50和100 MHz。估算该电路的@HI。讨论。应用式(14,1a)，我们计算出whI为(1/1 + 1/5 + 1/10+ 1/30 + 1/50 + 1/100)-1 = (1.363)-l = 0.73 MHz。显然，最低的开路转折频率，1 MHz，主导了这一结果，而位于5和10 MHz的极点也起着重要作用，共同

$$
Disconsion.Applying Eq.(14.1a),we calculate that\omega_{\mathrm{H I}}^{*}is(1/1+1/5+1/10+1/30+1/50+1/100)^{-1}=(1.363)^{-1}=0.73MHz.Clearly the lowest open-invariant breakingin frequency,1MHz,dominates this result,and the poles at5and
$$

> 原图：![公式](assets/formula/p0478_f1.png)

将 whI 降至 0.77 MHz。最后三个极点仅再降低约 5%。有趣的是，可以证明 ww，即真正的转折频率，总是可以写成如式 (14.1) 中那样的求和形式。然而，我们基于式 (14.1) 估算 ow 的方法是近似的，因为用于计算各个 w j 项的过程是近似的。稍加思考就会明白，这一事实并不令人意外，因为在许多电容器的转折点处，显然并非所有其他电容器都是开路的，尤其是那些 of 远大于 whI 的电容器。你可以考虑改进上述方法，例如通过修改计算 ohI 的过程：重新计算除最小者以外的所有 wi，并从第二小者开始，假设所有产生更小 wi 值的电容器均为短路。然而，这种改进很少有必要。事实上，当前方法给出了一个保守的（即偏低的）界

用于 OHI 意味着它提供了一个安全的“快速而粗略”的估计，通常足够。如果需要更精确的数值，使用任何可用的仿真程序进行计算机分析会更合理。14.1.2 短路时间常数法有一种类似于前一小节所用技术的技术来求 ωHI，可用于估计放大器中频增益的低频转折点 ωLO。这种技术称为短路时间常数法，关注用于耦合输入、输出和相邻级以及分流偏置电阻的外在电容器。其步骤如下：1. 选取一个外在电容器，称为 Cj，并假设所有其他电容器均为理想短路。2. 确定与 Cj 并联的电阻，称为 Rj，将所有独立源置零，并将所有其他外在电容器视为短路。3. 计算 ωj，定义为 (RjCj)-1。4. 对所有内在电容器重复步骤 1 至 3。5. 当所有相关电容器的 ωj 都已计算出来后，计算 ωLO，其定义如下：(14.3a) 也即 r 1(14.3b) 所讨论放大器的实际中频转折点 ωLO 将始终小于或等于 ωLo。即，WLO ≤ ωLo。注意，这次 方程 (14.3) 中各单个转折频率之和偏向于最大的 ωj，并导致 ωLo 大于任何单个

468. 微电子器件与电路

常数，关注用于耦合输入、输出和相邻级以及分流偏置电阻的外在电容器。其步骤如下：1. 选取一个外在电容器，称为 Cj，并假设所有其他电容器均为理想短路。2. 确定与 Cj 并联的电阻，称为 Rj，将所有独立源置零，并将所有其他外在电容器视为短路。3. 计算 ωj，定义为 (RjCj)-1。4. 对所有内在电容器重复步骤 1 至 3。5. 当所有相关电容器的 ωj 都已计算出来后，计算 ωLO，其定义如下：(14.3a) 也即 r 1(14.3b) 所讨论放大器的实际中频转折点 ωLO 将始终小于或等于 ωLo。即，WLO ≤ ωLo。注意，这次 方程 (14.3) 中各单个转折频率之和偏向于最大的 ωj，并导致 ωLo 大于任何单个

双 oj 术语。关于该技术的精度，可以在此作出与 OH 讨论中相同的评论。只需说，它是一种非常有用的估算 WLO 的粗略方法。14.2 特定电路拓扑的考察 14.1 节中概述的方法可用于量化中频段范围。但同样重要的是，作为电路设计者，你应当直观地感受到哪些电容器会限制电路的高频性能。为此，我们现在将考察几个标准基本单元级，以形成一些可供指导我们考虑更复杂电路的通用经验法则。14.2.1 共发射极/源极 我们将考虑的第一个电路是图 14.1a 所示的共发射极放大器。包含本征寄生电容 C 和 C 的该放大器小信号线性等效电路如图 14.1b 所示。注意$$
[\frac{p+V_{C C}}{T}]
$$

$$
[\frac{p+V_{C C}}{T}]
$$

> 原图：![公式](assets/formula/p0480_f1.png)

高频线性放大器分析 469$$
[\frac{p+V_{C C}}{T}]
$$p + vcc

Ri

“e( b )图14.1(a) 共发射极放大器，与11.3.1节首次介绍的相同；(b) 小信号线性等效电路，包括本征寄生电容C和C，在等效电路中我们引入了几个新元件，定义如下：RS RB1 11 RB2 11 RT( 14.4a)(14.4~)还要注意，我们在增量模型中包含了基极电阻P，因为它可能与Rs相当；r相对于Rs的大小是决定转折频率的关键。此前，在确定电压增益时，重要的是r相对于T的大小。我们将Rs与r之和写为R i。假设小信号正弦输入信号，我们可以计算复数电压增益A,(jw) E vout(jw)/vs(jw)，由此得到

(14.5)$$
\omega_{3}=\frac{g_{m}}{C_{\mu}}
$$3 = g m C$$
A_{v}(\mathrm{mid}-\mathrm{band})=-g_{m}R_{L}^{\prime}\frac{G_{S}^{\prime}}{\left(g_{\pi}+G_{S}^{\prime}\right)}
$$A v mid - band =-g m R L G S g +G S

![插图](assets/figure/p0480_g1.png)

$$
[\frac{p+V_{C C}}{T}]
$$

> 原图：![公式](assets/formula/p0480_f1.png)

$$
\omega_{3}=\frac{g_{m}}{C_{\mu}}
$$

> 原图：![公式](assets/formula/p0481_f1.png)

$$
A_{v}(\mathrm{mid}-\mathrm{band})=-g_{m}R_{L}^{\prime}\frac{G_{S}^{\prime}}{\left(g_{\pi}+G_{S}^{\prime}\right)}
$$

> 原图：![公式](assets/formula/p0481_f2.png)

其中 G& 定义为 l/Rh，或 l/(Rs + r x )。稍作代数运算并考虑分母中若干项的 relative 大小后可知，分母的根可近似为*(14.6a)(14.6b)分子的根为 0 3 = - g m(14.6~)c，我们还可以证明，在这三个频率中，w1 显然是最小的†。因此我们可以把 w1 解释为中频范围的上限 urn。远低于 w l 时，A,,(jw) 为实数并具有其中频值 A, (中频) = -gmRi Gi(14.7)(gi, + q)在 w = w1 处，A,,(jo) 的相位为 45"，其幅度为中频值的 0.707；对于 w > w1，/A,,(jw)l 按 l/o 减小。这些都很好，但这只是大量数学。你大概还没有从迄今的讨论中获得多少一般性见解。为纠正这种情况，我们需要先看我们对 w1 的表达式，即式 (14.6a)，然后看我们的电路，即图 14.lb。观察我们对 01 的表达式'，我们看到 w1 是特征频率 o

两个电导 g 和 G i 以及两个电容 C 和 C;L 的并联组合，其中我们将 CL 定义为 (Gt + G; + g, + gm)Ri - C,。如果 g m 远大于 Gh，正如通常情况那样，* 并且由于 g m 是 PF 倍大~*在得出这些根时，我们可以利用这样一个事实：如果我们有二次方程 ax2 + bx + c = 0，并且如果 a、b 和 c 满足 b2/ac >> 1，那么根可以近似为 b/a 和 c/b。[你自己试试；只需展开 ( x - b/a)(x - c/b)。] 一点简单的代数（不再有技巧）将向你表明，在当前情况下，b2 是 ac 加上许多其他项，因此它们的比值很容易远大于 1。在式 (14.6a) 和 (14.6b) 中，我们将 01 取为根 c/ b，将 w2 取为根 b/ a。?参照前面的脚注，如果我们有 b2/ac >> 1，那么我们显然有 b/a（即 wz）远大于 c / b（即 01）。比较式 (14.6b) 和 (14.6~) 向我们表明，wg 也大于 w1，因为式的分子

（14.6~）更大，而其分母更小。因此我们显然有 w l 4 02，wg。回想 Gk 包含 r x。因此 Gi 的最大值可为 l / r x，这与 g, 相当。通常 Gi 比这要小得多，这就是我们说可以忽略它的原因。

比 g,, 大，则乘以 C, 的因子约为 (1 + g m Rt)。将 gmRt 识别为晶体管的中频电压增益的幅度，vout/v,，我们理解这是一个很大的因子，并且 C, 在电路断点方面的影响现在看起来比其物理上要大得多。由于更大的电容器意味着更低的断点频率，这是一个显著的（通常是有害的）效应。我们将在 Sec. 14.2.2 中进一步探讨这一点，之后我们接下来看共源级。共源级的情况与共射极非常相似。图 1 1. 1 1 中所示共源级的小信号线性等效电路~在第 347 页，包括寄生电容 Cgs 和 C g d，如图 14.2 所示。我们没有包括源极到衬底或漏极到衬底的电容，因为它们很小，并且在我们研究的这一点上是不必要的复杂化。图 14.2 中的拓扑。

![插图](assets/figure/p0482_g1.png)

$$
\omega_{3}=\frac{g_{m}}{C_{g d}}
$$C g d 最低频率仍是 01，它实际上就是共源级的 wm。观察式 (14.9a)，首先要注意的是，跨接在输入与输出之间的电容器，即本电路中的 C g d，再次出现时被乘以一个很大的因子 (GT + g m) R i。GT 通常小于 g,,，因此因子 (GT + gm)Rt 近似为 gmRi，这再次是中频电压增益的幅度，正如在共发射极级中那样。我们将在第 14.2.2 节中广泛讨论这一现象。信号源电阻 RT 在本级中起着重要作用。注意，对于非常大的 RT（或很小的 GT），这最接近于电流源输入的情况，我们发现 w1（= WHI）非常小，并且中频范围被推向非常低的频率。因此，如果追求与频率无关的响应，这不是一种有吸引力的输入情况。（进一步讨论见第 14.3.2 节。）最后注意，如果 GT 非常大并且输入

$$
\omega_{3}=\frac{g_{m}}{C_{g d}}
$$

> 原图：![公式](assets/formula/p0483_f1.png)

t 近似为理想电压源，则 w1 趋近于 l/R;C,d。这种驱动条件产生最大的 OHI 和最宽的中间频带区域。在所有情况下，Cgd 在设定 corn 中起着重要作用。因此值得认识到，Cgd 在理想 MOSFET 中可以为零，而在现实中可以使用自对准栅极技术使其非常小，如第 10.1 节末尾所述。这与 BJT 中的情况形成对比，其中 C 不可避免，因为基极-集电极结是双极晶体管的固有部分。一般来说，对于 MOSFET，C,, 远大于 Cgd。然而，C,, 还是 Cgd 主导 01 [见式 (14.9a)]，取决于 Cgd 相对于 C,, 的大小以及米勒效应的程度（见下一节）。14.2.2 米勒效应我们在共发射极和共源极电路中看到的 C 和 Cgd 的放大称为米勒效应，最初是在真空管电路中描述的。通过观察 on 最容易理解

电路的，例如图 14.1b 中的共发射极级，并关注耦合输入与输出的电容器（即共发射极中的 C）两端的电压。C 左端相对于地的电压为 v；右端相对于地的电压为 vOut，其近似为 -g,Riv。我们必须说“近似”，因为这是中频段表达式，它忽略了可能有电流流过 C 这一事实。尽管如此，如果我们说 vOut 近似为 -gmRiv，我们看到 C 两端的电压为 (1 + g,RLv)，而从左端流入它的电流为 j o C p ( l + g,Ri)v。因此，从左端看入 C，它看起来比实际大得多。它看起来像一个电容 CL，其值为 (1 + gmRi)C。上述讨论可以推广到任何跨接在有增益的级上的电容器；图 14.3 说明了这一点。在图 14.3a 中，电容器 C M

线性放大器的高频分析 473

图14.3(a) 带有电容CM跨接输入与输出端的放大器级；(b) 将(a)中的跨接电容替换为从左端和右端看去的等效电容后的电路；(c) 图14.1b的共发射极放大器在考虑密勒效应并简化后的增量等效电路。图中显示电容跨接在具有电压增益Av的级的输入与输出端之间。该电容两端的电压显然为vl(1 -Av)，因此从左端看它是一个大小为(1 - A v ) C ~ 的电容，如图14.3b所示。从右端看它基本保持不变，图14.3b也表明了这一点。除了生动地说明密勒效应的含义外，图14.3b中的电路比图14.3a中的电路更容易分析，因为它自然地分成易于分析的部分。当CM如图14.3a所示跨接在输入与输出之间时，该电路必须

整体分析，练习很快就会适得其反。图14.1b中的等效电路在图14.3中已利用米勒效应结果进行了修改。电压增益取为-gmRt，即其中频值。若对该电路应用开路时间常数技术，我们得到两个频率：

(14.10a)

(14.10b)

显然，oa远小于ob，因此w&本质上就是w,。

转折频率。总之，我们已经了解到，位于密勒位置的电容器（即跨接在具有大负电压增益 A 的放大器的输入端与输出端之间）对电路高频响应的不利影响远大于我们仅根据其电容值所预期的程度。在密勒位置，电容器的表观容值大约增大 |A| 倍。这种效应之所以重要，是因为它能如此显著地降低放大器的 ωm，在高增益共射极和共源极放大器中尤为重要。通常密勒电容效应被视为一个问题，因为它降低了 ωHI；因此它是应当避免的。然而，在某些情况下，电路中实际上需要一个大电容器，并且可以利用密勒效应获得好处。一个有趣的例子见于 741 运算放大器集成电路中。在 741 电路中，寄生双极晶体

两个电容器（即 C 和 C 电容器）产生相对靠近的高频极点；图 14.4a 和图 14.4b 中的虚线曲线示出了这种情况。在第二个极点之上，增益的幅度下降，并且每个极点都会引入额外的相移（90°）。如果在远高于第二个极点处，增益的幅度仍大于 1，而此处相移为 180° 或更大，如图 14.4 中虚线曲线所示的情况，则输出与输入之间可能存在正反馈，电路可能振荡，这不是一种好情况。像 741 这样的运算放大器特别容易受到这一问题的影响，因为它们具有如此大的低频增益。幅度

IAJ

10,000

-180 1 1 1 = 1 1 1

![公式 --. -180"](assets/formula/p0486_f1.png)

1 I\ I I 1 1 I I I I I I I 1 I I I I I I I I I 运算放大器的高频分析 475\\\\4!\107 io8 0"-180"-360"-540"I I I I I l l 1. --. I \i I I r\\1 -720"(b)图14.4 典型运算放大器电压增益的波特图，未补偿（虚线）与补偿后（实线）：(a) 幅值；(b) 相位。

476 微电子器件与电路

增益必须大幅下降才能小于1，而如果极点靠得很近，在增益仍然很高时就会引入大量相移（见图14.4）。为解决这一问题，通过向电路中添加一个电容器（称为补偿电容器）有意引入一个较低频率的极点。极点 w, 被设置得足够低于下一个更高的极点，以致当达到那个更高极点时增益将小于1，如图14.4中的实线曲线所示。当然，添加补偿电容器会显著降低 OHI，但这是为消除振荡可能性并由此获得有用、稳定的高增益放大器所必须付出的代价。在许多早期的集成电路运算放大器中，提供了引出端，以便能够在电路外部添加一个分立补偿电容器，因为在集成电路本身上很难制造出足够大的电容器。在

在741中，电容器实际上制作在集成电路上；使其足够大的问题通过将其置于密勒位置来解决，如图14.5a所示，该图给出了741原理图；所讨论的电容器是C1，它跨接晶体管Q16。使用这一技巧，实际所需的电容仅为30 pF，而不是否则将需要的几纳法。然而即便如此，这个更小的电容器仍然占据几乎10%的芯片面积，并且比电路中的任何电阻或晶体管都大得多，如图14.5b中的显微照片清楚地表明的那样。14.2.3 退化发射极/源极 向共发射极或共源极级添加退化仅在以下方面改变密勒效应：由于该级的电压增益较小，因此桥接电容器C或Cgd的表观增大也较小。因此，对于退化发射极和退化源极级，OHI更大，但所获得的是

在更宽的中频范围内则以较低的增益为代价而丢失。两者的乘积称为增益带宽积，基本上保持不变。14.2.4 发射极跟随器与源极跟随器 连接晶体管输入侧与输出侧的电容器（即双极晶体管中的 C，以及 FET 中的 C g d）在发射极跟随器或源极跟随器电路的高频性能中也起着重要作用，但在这些电路中它不会遭受密勒效应放大。由于在这些电路中集电极和漏极端子在增量意义上接地，该电容器直接出现在该级的输入端。图 14.6 中对发射极跟随器示出了这一点。在图 14.60 中，画出了包含 C 和 C 的发射极跟随器放大器的小信号等效电路。在图 14.4b 中重新绘制了该电路，以强调 C 出现在输入端这一要点。（为便于讨论，我们再次使用双极晶体管电路；

对于FET电路也可给出类似的讨论。）回想一下，当从发射极跟随器放大器的输入端看进去时，Ri 看起来像 (PF + 1)Ri，我们意识到开路时间常数$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$array c O f f s t u l l array c|c|c|c|c|c| Q 3 O 7 Q 7 R 10 Q 6 R 20 Q 8 R 3 Q 11 R 4 Q 5 O 7 Q 12 R 5 Q 13 R 4 Q 14 R 5 Q 15 R 6 Q 14 R 4 Q 15 R 5 Q 16 R 6 Q 17 R 6 Q 16 R 5 Q 17 R 6 Q 18 R 6 Q 17 R 6 Q 18 R 7 Q 19 R 7 Q 18 R 10 Q 10 R 11 Q 10 R 11 Q 19 R 12 Q 11 R 20 Q 11 R 12 Q 18 R 13 Q 19 R 13 Q 18 R 13 array array array c|c|c|c|c|c|c|c| Q 16 O f f s t u l l Q 18 O

$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$

> 原图：![公式](assets/formula/p0488_f1.png)

$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$

![插图](assets/figure/p0488_g1.png)

$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$

> 原图：![公式](assets/formula/p0488_f1.png)

$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$

$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$

> 原图：![公式](assets/formula/p0488_f1.png)

$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$

![插图](assets/figure/p0488_g1.png)

$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$

> 原图：![公式](assets/formula/p0488_f1.png)

$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$

![插图](assets/figure/p0488_g1.png)

$$
\begin{array}{c}\text{O f f s t u l l}\begin{array}{c|c|c|c|c|c|}\overbrace{Q_{3}\times}^{\text{O}_{7}}&\overbrace{Q_{7}}^{\text{R}_{10}}&\overbrace{Q_{6}}^{\text{R}_{20}}&\overbrace{Q_{8}}^{\text{R}_{3}}&\overbrace{Q_{11}}^{\text{R}_{4}}\\\overbrace{Q_{5}\times}^{\text{O}_{7}}&\overbrace{Q_{12}}^{\text{R}_{5}}&\overbrace{Q_{13}}^{\text{R}_{4}}&\overbrace{Q_{14}}^{\text{R}_{5}}&\overbrace{Q_{15}}^{\text{R}_{6}}\\\overbrace{Q_{14}}^{\text{R}_{4}}&\overbrace{Q_{15}}^{\text{R}_{5}}&\overbrace{Q_{16}}^{\text{R}_{6}}&\overbrace{Q_{17}}^{\text{R}_{6}}\\\overbrace{Q_{16}}^{\text{R}_{5}}&\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{6}}\\\overbrace{Q_{17}}^{\text{R}_{6}}&\overbrace{Q_{18}}^{\text{R}_{7}}&\overbrace{Q_{19}}^{\text{R}_{7}}\\\overbrace{Q_{18}}^{\text{R}_{10}}&\overbrace{Q_{10}}^{\text{R}_{11}}&\overbrace{Q_{10}}^{\text{R}_{11}}\\\overbrace{Q_{19}}^{\text{R}_{12}}&\overbrace{Q_{11}}^{\text{R}_{20}}&\overbrace{Q_{11}}^{\text{R}_{12}}\\\overbrace{Q_{18}}^{\text{R}_{13}}&\overbrace{Q_{19}}^{\text{R}_{13}}&\overbrace{Q_{18}}^{\text{R}_{13}}\\\end{array}\end{array}\begin{array}{c|c|c|c|c|c|c|c|}\overbrace{Q_{16}}^{\text{O f f s t u l l}}\overbrace{Q_{18}}^{\text{O\cdots
$$

> 原图：![公式](assets/formula/p0488_f1.png)

图 14.5 741 运算放大器，展示了利用密勒效应单片集成补偿电容器：(a) 电路原理图，其中应注意 C1 跨接在 Q 16 上；(b) 集成电路芯片的显微照片，标出了端子 1 至 7 以及电容器 C1。（照片由 M.I.T. 的 P. Martin、T. McClure 和 R. Perilli 提供；芯片由 Analog Devices 的 J. Chernoff 和 D. Coan 提供。）477$$
\begin{array}{c}{{C_{\mu}\xrightarrow{\quad\boxed{\quad}\quad}}}\\ {{\underbrace{\quad}_{\quad}\quad}}\\ {{\underbrace{\quad}_{\quad}\quad}}\\ {{\underbrace{\quad}_{\quad}}}\\ {{\quad}_{\quad}}\\ {{\quad}_{\quad}}\end{array}\overbrace{\boxed{\quad}\quad}^{\quad\boxed{\quad}\quad}\quad{R_{L}^{\prime}\quad<}
$$array c C array R L <

"S$$
\begin{array}{c}{{C_{\mu}\xrightarrow{\quad\boxed{\quad}\quad}}}\\ {{\underbrace{\quad}_{\quad}\quad}}\\ {{\underbrace{\quad}_{\quad}\quad}}\\ {{\underbrace{\quad}_{\quad}}}\\ {{\quad}_{\quad}}\\ {{\quad}_{\quad}}\end{array}\overbrace{\boxed{\quad}\quad}^{\quad\boxed{\quad}\quad}\quad{R_{L}^{\prime}\quad<}
$$array c C array R L <

![插图](assets/figure/p0488_g1.png)

![插图](assets/figure/p0489_g1.png)

$$
\begin{array}{c}{{C_{\mu}\xrightarrow{\quad\boxed{\quad}\quad}}}\\ {{\underbrace{\quad}_{\quad}\quad}}\\ {{\underbrace{\quad}_{\quad}\quad}}\\ {{\underbrace{\quad}_{\quad}}}\\ {{\quad}_{\quad}}\\ {{\quad}_{\quad}}\end{array}\overbrace{\boxed{\quad}\quad}^{\quad\boxed{\quad}\quad}\quad{R_{L}^{\prime}\quad<}
$$

> 原图：![公式](assets/formula/p0489_f1.png)

$$
\varsigma=\frac{g_{m}}{C_{\pi}+g_{m}R_{S}^{\prime}C_{\mu}}
$$将其与共发射极的 om 即式（14.11）比较，我们看到发射极跟随器的 OHI 要高得多，因为 gm >> g。在 R$ 非常大的情况下，我们有此转折点更接近共发射极的转折点（式 14.11），而且实际上看起来略低一些，直到你也意识到，如果我们考察多级放大器以查看例如哪一级是限制级，我们会发现共发射极级的 RL

线性放大器的高频分析 479

比发射极跟随器的 R i 大得多。因此，发射极跟随器的优势远大于对式（14.11）和（14.12b）作表面比较所显示的程度。我们可以得出结论：发射极跟随器级通常比共发射极级快得多。源极跟随器级如图 14.7 所示，分析起来也很直接，并会引导我们得到类似的结论。进行开路时间常数分析，我们看到与 C g d 并联的电阻为 RT，而与 C,, 并联的电阻为 (RL + RT)/(l + g,RL)'。后一个电阻更小，但 C,, 比 C g d 更大，因此一般而言很难说哪一个时间常数更大（因而转折频率更低）。我们必须将它们合并来估计 ow 为 1 将分子和分母乘以 (1 + gmRi)GT，我们得到一种可与共源极结果式（14.9a）比较的形式：显然这是一个更高的频率，至少高出因子 (1

![插图](assets/figure/p0489_g1.png)

$$
\varsigma=\frac{g_{m}}{C_{\pi}+g_{m}R_{S}^{\prime}C_{\mu}}
$$

> 原图：![公式](assets/formula/p0489_f2.png)

![公式 +](assets/formula/p0490_f1.png)

+ gmRi)，由此可以得出结论：源极跟随器级通常比共源极级快得多。14.2.5 共基极/共栅极 共基极/共栅极级特别容易分析，因为在反馈位置（即耦合输入和输出）没有电容器，如图 14.8 所示。我们可以很容易地对这个电路应用开路时间常数法，并计算与 C 和 C 相关的时间常数为(14.14a)v h +"图 14.7 源极跟随器级的增量等效电路，包括 C 和 Cgd。

Rs e C$$
\omega_{\mu}=\frac{1}{R_{L}^{\prime}C_{\mu}}
$$= 1 R L C

b b 图 14.8 通用共基极级的增量等效电路，包括 C 和 C。$$
\omega_{\mu}=\frac{1}{R_{L}^{\prime}C_{\mu}}
$$= 1 R L C

1 o p = -(14.14b)$$
\omega_{\mu}=\frac{1}{R_{L}^{\prime}C_{\mu}}
$$= 1 R L C

$$
\omega_{\mu}=\frac{1}{R_{L}^{\prime}C_{\mu}}
$$

> 原图：![公式](assets/formula/p0491_f1.png)

将其与共源极结果，即式(14.9a)相比，我们看到它大了(1 + g,/GT)倍，这通常可能相当可观，因为正如我们所说，GT通常远小于gm。比较共基极/共栅极、共发射极/共源极、退化发射极/源极以及发射极/源极跟随器级，我们看到共基极/共栅极级和发射极/源极跟随器级具有最佳高频响应。14.2.6 共源共栅 我们现在能够理解我们最初在第13.2.2节中考虑的共源共栅配置背后的逻辑。在共源共栅中，第一级是共发射极或共源极级，其电压增益很小，但我们现在看到，这也意味着该级上的密勒效应将非常小，并且该级高频转折点的幅度将增大。第二级提供共源共栅的电压增益，是共基极或共栅极级，其本身具有很大的高频转折点。

因此，复合共源共栅放大器具有高增益，且其高增益可延伸至比简单共射极或共源极级高得多的频率。为定量说明这些要点，考虑图14.10a中的MOSFET共源共栅电路~及其在图14.10b（中频段）和图14.10~（中频和高频）中的小信号等效电路。首先参考中频段电路，我们可以看到gh2vgs2等于gmlvgsl，因此这两个受控电流源结果相等。*于是第一级电压增益vsg2/vgsl（注意下标的顺序）为-gml/gh2，由于Q2和Q1具有相等的静态漏极电流，该值也等于-(K1/K2)’I2除以(1+7)。第二级电压增益vout/vsg2为-gh,R~，因此共源共栅电压增益vout/vgsl为-gmlRD，这与偏置和负载相似的共源极级的增益相同。当然，我们本质上已从第13.2.2节知道了这一结果。现在来看高频模型，图14.10c，我们

可以看出，假设 K1 = K2，对于第一级中 A,, 仅为 -1 的情况，Miller 效应会使 C g d l 加倍。相比之下，在共源级中，Miller 效应会使得从输入端看进去的 C g d 有效增大 g,RD 倍，这无疑远大于 2。回顾我们在第 13.2.2 节对双极 cascode 的分析，我们看到那里第一级的电压增益同样为 -1，因此第一级 C, 上的 Miller 效应倍增因子同样仅为 2。如果你一直保持警觉，就会注意到，如果 K2 大于 K1，MOSFET cascode 第一级电压增益的幅度实际上可以小于 1，而我们可以通过使 Q2 比 Ql 更宽（即 W2 > Wl）来轻松实现这一点。使 K2 大于 K1 不会改变总体增益，但确实会进一步减小 Miller 效应。在双极 cascode 中，第一级电压增益为 -1，与晶体管 PF-valves 无关，（假设*注意我们

已定义 gh2 为 (1 + 17)g,2

RD

S i SI. g2 g2(c)图 14.10 MOSFET 共源共栅：(a) 电路原理图；(b) 中频带小信号等效电路；(c) 在中频和高频下有用的小信号等效电路，特别是用于确定中频带上限。

它们当然很大），因此我们不能使用类似的技巧将双极共源共栅中的密勒效应倍增因子降到 2 以下。14.2.7 达林顿对 我们在 13.2.3 节中研究过并在图 13.6b 中示出的传统达林顿对通常用于共发射极级，因此会受到共发射极拓扑典型的密勒效应的影响。然而，达林顿连接的情况比单晶体管更糟，因为达林顿对具有很大的输入电阻，而且达林顿对通常由输出电阻相对较高的级驱动。这些大电阻与第一个晶体管 C,1 的密勒效应倍增后的 C 并联；由此产生的 RC 时间常数相对大得多，而 wm 相对比单晶体管共发射极级低得多。达林顿连接的高频性能可以通过将第一个晶体管 Ql 的集电极连接到

![插图](assets/figure/p0493_g1.png)

![插图](assets/figure/p0494_g1.png)

![插图](assets/figure/p0494_g2.png)

向电源并在第一个晶体管上添加发射极电阻 REI；这些改动已在图 13.9 中说明。要理解这些改动为何会增大 w，参考图 14.11，该图比较了 I I CUl(b) 图 14.11 两种不同版本达林顿对的小信号高频线性等效电路：(a) 图 13.6b 所示基本达林顿的等效电路；(b) 图 13.9 所示改进型达林顿连接的等效电路。

“传统”与“改进型”达林顿连接。在改进型连接中，如图 14.11b 所示，第一级是发射极跟随器，且 C,1 的密勒倍增极小。同时，由于 REI 的存在，该连接中的 rnl 要低得多，REI 增大了 Ql 的静态集电极电流 Zcl；因此与 C,1 相关的 RC 时间常数小得多，此处的极点频率 oj 也比传统达林顿高得多。改进型结构中唯一明显的密勒效应是与 Cp2 相关的密勒效应。密勒倍增后的 Cp2 所看到的电阻是 r,~、RE^ 和 (rT1 + R s ) / P 的并联组合，其中 Rs 是等效源电阻（见式 14.4a）。由于 r,l 现在比以前小得多，后一项通常在该电阻中占主导，且与 Cp2 相关的 RC 时间常数比传统达林顿连接中小得多。14.3 本征高频极限

晶体管的高频性能指标 在前面的章节中我们已经看到，晶体管以及使用它的电路配置都会影响放大器的高频转折点。器件设计者通常希望获得独立于任何特定电路、并且在某种程度上是器件固有的品质因数。电路设计者的挑战在于找到一种电路拓扑，能够尽可能多地提取器件的固有性能能力。在本节中，我们将首先考虑双极晶体管的固有高频品质因数，然后考虑场效应晶体管的固有高频品质因数。14.3.1 双极晶体管 双极晶体管高频性能的第一个品质因数将涉及共发射极配置。回顾我们在 14.2.2 节中的讨论，我们看到密勒效应降低了高频转折点。通过使 RL 尽可能小以及使 Rs

尽可能大（即，使 Gs 小）。然而，这两种做法都会降低电路的电压增益，乍看之下似乎没有意义。然而，再稍加思考便会发现，尽管电压增益降低了，该级的电流增益仍保持很大（即近似为 P F），该级仍然有用。这些观察结果促使我们定义短路共发射极电流增益，并将其高频转折点作为双极晶体管的品质因数。这一概念如图 14.12~ 所示；将一个电流源施加到输入端，并将输出短路。* 短路共发射极电流增益 P ( j w ) 定义为(14.17)*注意，图 14.12~ 中未包含 r x，因为输入为电流源（即 Rs 为无穷大），且 r 对电路性能不起作用。

线性放大器的高频分析 485

b

图 14.12 小信号线性等效电路：(a) 适用于计算短路共发射极电流增益；(b) 适用于计算短路共基极电流增益。

![插图](assets/figure/p0496_g1.png)

参考图 14.12，我们发现 /3(jw) 可写为

(14.18)

在低频下，p ( j o ) 简化为 g,/g,, 或 PF。高频转折点显然在 g,/(C, + C,)。我们将该转折点定义为 u p。因此(14.19)可以论证，晶体管在 wp 以上仍有用，因为短路电流增益的幅值仍然大于 1。因此我们定义另一个频率品质因数 U T，即 /3(jw) 的幅值为 1 时的频率。考察式 (14.18) 可知(14.20a)$$
\begin{aligned}&(35)\;\tau_{01}\;\tau_{10}\;\tau_{10}\\&\quad C_{\pi}\;=\;g_m\tau_b+c\\&\quad\tau_{10}\;\tau_{10}\;\tau_b\\ \end{aligned}

\omega_{T}\approx\frac{1}{\tau_{b}}\quad\mathrm{f o}
$$T 1 b f o

这可以通过认识到 g i - g i 本质上就是 gi,, 并利用 C, 通常远大于 C, 从而 (C, + C,)2 - C i 本质上就是 (C, + C,)2 这一事实来简化。因此 W T 可近似为(14.20b)将该结果与 wp 的式 (14.15) 比较，我们看到 wT(14.21)P F w P 由于它比 wp 大得多，WT 是双极晶体管通常给出的共发射极高频品质因数。接下来注意，像与小信号增量等效电路相关的任何参数一样，U T（以及 up）取决于偏置点。参考式 (14,20b)，我们知道 g,, 随集电极偏置电流 IC 增大而增大，因此 WT 似乎也可能随 IC 增大而增大。在一定程度上确实如此，但存在极限，因为 C, 也随 IC 增大而增大。特别地，C, 是发射极-基极结耗尽电容与扩散电容之和。对后一分量使用式 (8.65)，我们可以写出 c,

$$
\begin{aligned}&(35)\;\tau_{01}\;\tau_{10}\;\tau_{10}\\&\quad C_{\pi}\;=\;g_m\tau_b+c\\&\quad\tau_{10}\;\tau_{10}\;\tau_b\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0497_f1.png)

$$
\omega_{T}\approx\frac{1}{\tau_{b}}\quad\mathrm{f o}
$$

> 原图：![公式](assets/formula/p0497_f2.png)

= gm7b -/-(14.22a)Ce-b,depl 其中 g m 为 qIlcl/kT，q 为 ( w; ) ~ / ~ D ~, J ~。显然，随着 IC 越来越大，耗尽电容对 C, 的贡献将变得不重要，并且对于较大的 IC，C, 可以近似为 C, z gmTb( 14.22b)在如此大的偏置水平下，基极-集电极结耗尽电容 C, 也可以忽略，并且 UT 趋近极限 1 U T = - 对于较大的 IC(14.23)Tb 我们从第14.2节知道，共基极级比共发射极级具有更高的高频响应，因此我们接下来考虑短路共基极电流增益 a ( j w ) 的高频转折点是很自然的。这一思想如图14.12b所示。我们如下定义 a(jo)：(1 4.24)参考图14.12b，我们看到(14.25)在低频下这显然是 a~，而我们将定义为 wa 的高频转折点为(g, + gm)W a =( 14.26a)c,$$
\omega_{\alpha}\approx\frac{g_{m}}{C_{\pi}}
$$g m C

$$
\omega_{\alpha}\approx\frac{g_{m}}{C_{\pi}}
$$

> 原图：![公式](assets/formula/p0498_f1.png)

$$
\omega_{\alpha}\approx\frac{g_{m}}{C_{\pi}}
:\omega_{\alpha}\approx\frac{1}{\tau_{b}}\quad\mathrm{f o}

\stackrel{\leftrightarrow}{\omega_{\alpha}>\omega_{T}>>\omega_{\beta}}
$$> T >>

Cn- 在大集电极电流偏置极限下，w, 趋近于与 up 相同的界限；也就是说，对于大 I C，我们有 1 0, =r -(1 4.27)76 比较 Eqs. (14.19)、(14.20b) 和 (14.26a)，我们看到所确定的各个品质因数之间存在以下关系：0, > U T >>(14.28)我们还应注意，由于 76 与 Dmin,~ 成反比，npn 晶体管将比 pnp 晶体管更快。此外，显然非常希望使 wg 尽可能小，以进一步降低 q,。在这一点上，适合最终回顾我们为准静态条件的假设，以便获得我们在晶体管准中性区中建立的流动问题的解。我们能否同时拥有准静态问题和高频工作？由于“准静态”和“高频”并非绝对，而必须始终在适当的背景下考虑，答案当然可以是肯定的，但这是某种

$$
\omega_{\alpha}\approx\frac{g_{m}}{C_{\pi}}
$$

> 原图：![公式](assets/formula/p0498_f1.png)

$$
:\omega_{\alpha}\approx\frac{1}{\tau_{b}}\quad\mathrm{f o}
$$

> 原图：![公式](assets/formula/p0498_f2.png)

$$
\stackrel{\leftrightarrow}{\omega_{\alpha}>\omega_{T}>>\omega_{\beta}}
$$

> 原图：![公式](assets/formula/p0498_f3.png)

必须检查的内容。为继续进行，我们注意到 oa 和 WT 都趋近于 (7b)-’，但始终小于它，其中 rb 可以解释为少数载流子渡越基极所需的平均时间。于是论点是，如果少数载流子能够足够快地穿过基极，从而足够快地调整准静态少数载流子分布，使其跟上信号电压，那么该结构看起来就是静态的（即它是准静态的）。显然，我们已经非常接近这一不再成立的极限，但尚未完全达到，14.3.2 场效应晶体管。以类似于我们通过计算器件的短路电流增益来获得双极晶体管本征高频品质因数的方式，我们评估场效应晶体管。特别地，我们计算共源短路电流增益 p ( j w )，并定义一个 WT，即 p ( j w ) 的幅度为 1 时的频率。相应的小信号等效

$$
\frac{\sum\limits_{i=1}^{n}}{1+\ldots}

\leftharpoondown

\leftharpoondown

\omega_{T}\approx\frac{g_{m}}{C_{g s}^{\prime}}
$$该表达式的频率依赖性与短路共发射极电流增益式(14. IS)相当不同，因为其最大幅值出现在 w = 0 处。其幅值随 w 增大而减小，直到 w 大于分子的零点，该零点出现在 o 为 g, / c g d 时。然而到那时，p ( j o )的幅值已远小于 1，因为它趋近于 Cgd/(Cis + C g d )，而通常 Cis 远大于 C g d。使 P ( j w )的幅值为 1 的频率，我们称之为场效应晶体管的 W T，为 r 1112(14.30a)。实际上 CLs 通常远大于 Cgd，在这种情况下 W T 可近似如下：wT sz - grn(14.30b)c;s 当我们在第 10 章首次引入 FET 栅极电容（Cgs、Cgd 和 Cgb）时，并不需要详细建模，但现在获得它们更详细的表达式是有用的。为了计算这些电容，我们首先需要找到栅极电荷 q G 作为函数的表达式

![插图](assets/figure/p0499_g1.png)

$$
\frac{\sum\limits_{i=1}^{n}}{1+\ldots}
$$

> 原图：![公式](assets/formula/p0499_f1.png)

$$
\leftharpoondown
$$

> 原图：![公式](assets/formula/p0499_f2.png)

$$
\omega_{T}\approx\frac{g_{m}}{C_{g s}^{\prime}}
$$

> 原图：![公式](assets/formula/p0499_f3.png)

关于 \(V_{GS}\)、\(V_{DS}\) 和 \(V_{BS}\) 的函数关系。我们所要寻找的电容将是 \(q_G\) 对相应电压的导数，并在静态工作点上求值。现在我们将针对 MOSFET 进行这些计算，首先是因为它是一种非常重要的器件，同时也是因为 MOSFET 的数学处理比 JFET 或 MESFET 更为容易；尽管如此，我们最终关于渡越时间重要性的结论对所有 FET 都是适用的。当我们需要使用具体的 MOSFET 模型时，我们将采用渐变沟道近似并忽略体效应，并且我们将把自己限制在栅极

线性放大器的高频分析 489$$
q_{G}=Q_{G T}-q_{N}}\\ {q_{G T}=0\quad, 

\begin{aligned}&Q_{GT}=Q_{GFB}-WLQ_D^*\\ &=\left[\left(\right)\right]+\left(\right)\right]\\ \end{aligned}
$$

$$
q_{G}=Q_{G T}-q_{N}}\\ {q_{G T}=0\quad,...
$$

> 原图：![公式](assets/formula/p0500_f1.png)

![公式 QGT = QGFB - WLQIT,](assets/formula/p0500_f2.png)

$$
q_{N}=W
$$q N =W

偏置在阈值以上，使得 MOSFET 不截止。于是我们可以说，栅极电荷 q G 将等于阈值处的栅极电荷 QGT 加上沟道电荷 q N 的负值；即，qG = QGT - q N(14.31)阈值处的栅极电荷 QGT 由平带处的任何栅极电荷 QGFB 加上阈值处耗尽区电荷的负值 WLQg(0, V B S ) 组成，其中 QL 由 方程 (10.13) 给出：QL(0, V B S ) = -J2e,iqNA(IWpI - V B S )(10.13)在阈值以上，该电荷不随 V G S 或 VDS 变化（然而它确实随 VBS 变化）。我们有 QGT = QGFB - WLQIT,(14.32)沟道电荷 q N 是沟道薄层电荷密度 q;(y) 在栅极面积上的积分：L q N =q;(Y)dy(1 4.33)其中 q;(y) 由下式给出 4; 01) = -cGx [VGS - VCS ( Y ) - VT ( V B S ) ](14.34)后一表达式是 方程 (10.5')，在使用 方程 (10.12a) 中 VT 的定义对其简化之后（我们也去掉了下标 S），并且 eo/ t o 已被替换为

$$
q_{N}=W
$$

> 原图：![公式](assets/formula/p0500_f3.png)

其中 C；x。为了计算式 (14.33) 中的积分，我们需要知道 v c s ( y )。为了求出它，我们回到式 (10.4b)，在此将其重写为：我们将式 (14.34) 代入 q i ( y ) 得到(14.35)这与我们在第 10 章中为计算端特性而积分的表达式相同，但现在不是从 0 到 L 以及从 0 到 V D ~ 积分，而是从 0 到 y 以及从 0 到 vcs(y) 积分 [其中 vcs(y) 是我们要求的量]。我们按如下步骤进行。将式 (14.36) 重写为(14.37)

并积分得到

对 V C S 求解这个二次方程，我们得到(14.38)

(14.40)$$
\begin{aligned}C_{gs}=\frac{\partial q_{G}}{\partial\nu_{GS}}\left|\mathcal{Q}\right.=\frac{2}{3}WLC_{OX}^{*}=\frac{2}{3}C_{G}\quad in\quad\mathsf{s}\mathsf{a}\mathsf{a}\mathsf{b}\\cdots
$$

![公式 lQ = - W L C z x = ~ C G - d q G c,, = dVGs Cd, = -](assets/formula/p0501_f1.png)

我们终于可以对式(14.33)进行积分了。完成积分并将所得表达式中的 q N 代入式(14.31)，我们便得到所要求的 q G 方程：(14.41)此时最容易的做法是分别针对饱和区和线性区的偏置独立评估该方程。在饱和区，io 为 p e W ( v ~ s - V T ) ~ / ~ L，因此式(14.41)中括号内的第一项为零，q G 简化为 q G（饱和）= Qcr + - WLC;, ( V G ~ - V,)2(14.42)3 计算栅极电容时，我们假定 QCT 和 VT 为常数，得到 - d q G 2 2 c,, = dVGs lQ = - W L C z x = ~ C G 在饱和区(14.43)3 其中我们将 CG 定义为 WLC;,，并且 Cd, = - d q G lQ = 0 在饱和区(14.44)d v D S 我们前面曾说过，理想情况下 c d s 在饱和区应为零，而式14.44恰好证实了这一结论。此外，我们看到 C,, 与 Czx 以及栅极面积 W L 成正比，正如我们所预期的那样。奇怪之处在于

$$
C_{g d}\approx0\qquad\mathrm{w h e n}~V_{D S}\approx V_{G S}-V_{T}
$$注意，我们将此表达式写为依赖于 VGS 和 V G D，而不是 VGS 和 V D S，因为我们是通过对 V G D 求导来得到 Cgd 的。求导时，假设 QT 和 VT 为常数，我们得到 以及(14.46)(14.47)其中分母中的 [term] 表示 [v& - 2 v T ( v G S - vGD) - v&]。这些表达式确实向我们表明一切都仍与 CG 成正比，但除此之外，它们更多是"引人深思"而非富有洞见。幸运的是，我们可以通过在两个极限下考察它们来了解更多：第一，对于接近饱和点的偏置点（即 VDS = VGS - V T ），第二，对于接近原点的偏置点（即 VDS = 0）。在接近饱和时我们得到 2 C,, = ~ C G 当 VDS z VGS - VT(14.48)Cgd= 0 当 VDS = VGS - VT( 14.49)这与我们在饱和时必须成立的情况一致，即式 (14.43) 和 (14.44)。对于小的 V'S，多次应用 L'H8pital 法则使我们得出以下结论：1 Cgs = ~ C G 当 VDS = 0(14.50)1 Cgd = ~ C G

$$
C_{g d}\approx0\qquad\mathrm{w h e n}~V_{D S}\approx V_{G S}-V_{T}
$$

> 原图：![公式](assets/formula/p0502_f1.png)

(14.5.1) 当 VDS = 0 时，这一结果同样合理。它告诉我们，当沟道两端处于相同电势时，结构是均匀且对称的，因此我们看到完整的氧化层电容，此时在源极和漏极之间均分。在这两个极限之间，随着 VDS 从 0 增大到 VGS - VT，Cgs 将从 CG/2 增大到 2CG/3，而 Cds 将从 CG/2 减小到零。最后，在回到 方程 (14.30b) 和 WT 之前，我们应当对 Cgb 稍作说明。我们没有费力去计算它，因为我们令 vbs 为零，等价地，我们假设 VT 和 QGT 为常数。如果 vbs 不为零，那么我们不仅应当计算 Cgb，还应当注意到 Cgs 和 Cgd 现在包含附加项，因为 VT 和 QGT 随 VBS 变化，从而随 VGS 变化，因为我们将会希望把 VBS 写成 VGS - VGB。* 我们拥有进行这一计算所需的全部表达式，但在此不再进一步展开。回到 方程 (14.30b) 中的 WT，我们看到在饱和区——即我们需要知道 Cgs 的区域——栅源电容不是偏置电流的函数。同时，跨导 gm 按 ID 的平方根增大[见 方程 (10.42b)]。因此我们看到 WT 随偏置点变化，并随 ID 增大而增大；具体而言，它按 ID 的平方根增大。WT 这一项也可以解释为渡越时间的倒数，正如在双极晶体管中那样。在这种情况下，相关的渡越时间是沟道中的载流子从沟道的源极端行进到漏极端所需的时间。为了看清这一点，回想饱和区中的跨导可以用 (VGS - VT) 表示为[关于 gm 见 方程 (10.42a)，关于 K 见 方程 (10.11a)]：(14.52) 将该表达式与

将饱和区中 C,, 的式 (14.43) 代入 U T 的式 (14.30b)，得到(14.53)现在，饱和区中沿沟道的电压降为 (VGS - V,)，因此平均电场为 (VGS - VT)/L，相应的载流子速度为 Pe(vGS - VT)/L。载流子从漏极到源极的渡越时间 rtr 因而可以通过将漏极到源极的距离 L 除以该速度来估算，由此得到 T 2(14.54)将该结果与式 (14.53) 中的 WT 比较，我们看到 WT 正比于，并且就所有实际目的而言等于 (rtT)-l。式 (14.53) 非常有启发性。它告诉我们，通过减小沟道长度 L 可以获得很大收益。它还告诉我们，通过在沟道中具有高载流子迁移率可以获得收益（即，n 沟道优于 p 沟道）。而且，它告诉我们，将栅极偏置在远高于阈值处是有利的。然而，使 (VGS - VT) 变大存在限制。特别是，栅极氧化物可能击穿，并且更根本地，载流子 v

速度可能饱和，从而对渡越时间设定下限。也就是说，如果饱和速度为 ssat，则最小渡越时间将为 L/sSat，UT 将限制在约小于 sSat/L。显然我们仍希望使 L 小，但现在 UT 随 L 减小而增加的程度将仅*我们可以证明，我们在假设 V 和 QGT 为常数时计算得到的 C，，等于如果不作此假设时计算得到的 sum(Cg, + Cgb)。也就是说，当 vb, 为零时，我们的结果实际上是严格成立的。

线性放大器的高频分析 493$$
\begin{array}{l}\underset{\beta}{\arg\ \operatorname{small\ small\ small\operatorname{\operatorname{}}}}s i g n}}}}a l}}}}}}}}=0.5\ \mathrm{V}.\\ \operatorname{\operatorname{small\operatorname{}}}}s i g n}}}}}}}}}}\sigma.\end{array}
$$array l small s i g n a l =0.5 V. small s i g n. array

![公式 = 0.5 V.](assets/formula/p0504_f1.png)

线性而非二次方。我们还希望获得尽可能高的 ssat，尽管实际上不同材料之间 ssat 的变化并不大。14.4 小结有许多计算机程序可用于分析宽频率范围内的电路性能。这些电路被电路设计人员和工程师广泛使用，但在本章中，我们集中于开发简化的分析方法，以期促进对限制各种电路配置性能的要素的直观洞察，尤其是在高频下。例如，我们已经看到，与电路中每个寄生电容器相关联的开路时间常数之和的倒数，可给出 &HI 的良好估计，即中频带范围的高频边界。我们还指出，该和由这些时间常数中最大的一个所主导。此外，我们已经看到，位于密勒位置的电容器（即从输入端桥接到

某一级的输出）将以该级在输入端的电压增益的幅度放大出现，并很可能在限制@HI方面起主要作用。考察具体级时，我们发现共基极/共栅极和发射极/源极跟随器级不受密勒效应影响，并提供最佳高频性能，而高电压增益的共发射极/共源极级则表现最差。我们还看到了共源共栅配置如何将共发射极/共源极和共基极/共栅极级结合起来，以同时实现前者的高增益和后者的宽带宽。最后，我们考虑了双极晶体管和MOSFET的固有高频限制。我们已经看到，两者在高偏置电流水平下表现最佳，并且两者最终都受到载流子穿过器件有源区的渡越时间的限制（即，在BJT中从发射极到集电极，在MOSFET中从源极到漏极）。

这一观察结果告诉我们，以电子构成主要信号电流的器件将比依赖空穴的器件更快，并且它说明了减小晶体管基区宽度和栅极长度的价值。习题 14.1 参考习题 7.7 中的 pn 结二极管。(a) 对两个偏置点，'= 0.25 V 和 V V'= 0.5 V，计算以下小信号模型参数。(i) 小信号电导 gd(ii) 小信号耗尽电容 Cdp(iii) 小信号扩散电容 Cdf(b) 对 a 部分中的两个偏置点，画出该二极管小信号导纳的幅值和相位的伯德图。注意标注转折频率。$$
\sigma_{\mu}=0.5\;\mathrm{p r},}&{{}\kappa_{L}=2\;\mathrm{k d},}&{}\\ {r_{x}=0,}&{{}\beta_{F}=200
$$=0.5; p r, L =2; k d, r x =0, F =200

(c) 只要事物相对于载流子通过器件所需的时间（即所谓渡越时间 t w）变化缓慢，准静态近似就相当好。(i) 通过将 tk 近似为该二极管 n 侧上过剩空穴的总数[即 p‘(x) 从 0 到 w 的积分]除以总空穴通量[即 Fh = Jdq = Dh p’(U)/(w, - x,)]，求出空穴穿过该二极管 n 侧的渡越时间表达式。你的答案应类似于第 156 页式 (7.44’) 之后的表达式。(ii) 计算该二极管的 t.tr。(iii) 在 b 部分的伯德图上标出 l / f U ( = o ~ )，并评论 a 部分中两个偏置点处准静态近似的有效性。14.2 (a) 画出图 1 1.1 Oa 所示电容耦合射极跟随器级的低频增量线性等效电路。你的电路应包含 CI 和 Co。(b) 假设正弦输入信号 vt(f) = V, sinot，求 tra 的字面表达式

![插图](assets/figure/p0505_g1.png)

$$
\sigma_{\mu}=0.5\;\mathrm{p r},}&{{}\kappa_{L}=2\;\mathrm{k d},}&{}\\ {r_{x}=0,}&{{}\beta_{F}=200
$$

> 原图：![公式](assets/formula/p0505_f2.png)

传递函数 l&(jw)/K(jo)。(c) 求传递函数极点的数值，假设 CI =1.5 /.LE Co = 25 /.LE RT = 4 kS1，RE = 3.4 kfl，RL = 50 S1，RBI = R B ~=40 WZ，Vcc = 8 V，&= 200，VBE,ON = 0.6 V，且 l V ~ l = 100V。(4 使用短路时间常数法 (i) 求与各晶体管 CI 和 Co 相关的短路时间常数，以及 (ii) 估算 wLo。(e) 将你在 d 部分计算的时间常数与你在 c 部分求得的极点进行比较；讨论其异同。14.3 在我们对第 14.2.5 节中共基极/共栅极电路的分析中，我们忽略了寄生基极电阻。本题进一步探讨该问题。(a) 使用开路时间常数法，求图 P14.3 所示共基极放大器高频截止 om 的数值，当 C, = 20 pF，Rs = 1 kS1 C p = 0.5 pF，R, = 2 kfl rx = 0，pF = 200 图 P14.3

(b) 现在假设 r x # 0，求与 C, 和 C, 相关的开路时间常数的表达式。(c) 求当 rx = 200 a 时高频截止的数值。14.4 逻辑反相器中的密勒效应倍增因子有多大？也就是说，当输入从 VLO 变为 VHI 且输出因密勒效应从 vm 切换到 VLO 时，反相器级中栅极到漏极、或基极到集电极的电容电荷存储大约增大多少？14.5 第 14.2.7 节的讨论解释了“改进型”达林顿连接（见图 13.9）优越的高频性能，但将许多细节留给读者。本题鼓励你补充其中一些细节。(a) 你对电路的理解往往受到其绘制方式的影响。改进型达林顿的小信号高频线性等效电路的一种配置方式如图 14.11b 所示。重画该等效电路，

将 g、lv、.l 相关电流源重新定位为与 REI 并联，并将 C,1 重新定位为与 vi,, 并联。(b) 第 14.2.7 节的讨论指出，改进连接中的 r,l 比基本连接中的更小。两种连接中的 C,1 和 C,1 有何不同？(c) 估算图 14.11 中两个电路的高频转折点 wm，假设两者都连接到 l-kS1 负载，且其输入端连接到等效输出电阻为 100 k a 的电流源。两个晶体管均有 /3 = 200，且 Q2 偏置在 1 mA。假设基区渡越时间为 10 ps，Cr 主要由扩散电容分量主导，C, 为 1 pF 且与偏置无关，且 RE 为 10m。(6) 根据你在 c 部分中的计算，每种连接中哪个电容器主导高频性能？(e) 图 14.11 中的等效电路未包含 rol 和 r,2。对这种省略加以论证或批评。14.6 回顾一下该晶体管

在问题 8.1 中描述的晶体管。这种垂直结构用于一个集成 npn 晶体管，其基极-发射极结为 10 pm ×10⁰ pm（cm²），基极-集电极结为 20 pm × 125 pm（2.5 × cm²）。(a) 计算该结构中的基极渡越时间 Tb。(b) 当 Zc = 1 mA 且 VCE = 10 V 时，计算该晶体管的 WT。(c) 用 (i) IC = 0.1 mA 和 (ii) Zc = 10 mA 重复 part b。(6) 评论你在上述 part b 和 part c 中的结果，并将它们与 part a 中的 l / q 进行比较。14.7 制造商提供其晶体管小信号高频特性信息的一种常见方式是，在规定测量条件下给出电流增益带宽积（fr）、集电极-基极电容（Ccb）和发射极-基极电容（c&）的典型值和最小值（或最大值）。例如，可能给出以下信息：(a) 描述一种从该信息中获得高频混合-π模型中的 C 的方法

并为其计算一个值，(b) 对 C 做与 a 部分相同的工作。(c) 计算该晶体管的基区渡越时间 q。

14.8 在本问题中，我们要分析图 13.10 所示的发射极跟随器/共基极组合的高频性能；我们称该电路为发射极耦合共射共基。(a) 画出该放大器的增量等效电路，其中包括 Q1 和 Q2 的 C 和 C 项。(b) 估算与每个 C 和 C 相关的开路时间常数，并指出其中哪些（如果有）可预期主导 WHI。(c) 你在 a 部分画出的电路拓扑与改进型达林顿连接（如图 14.11b 所示）的对应电路非常相似，但各元件的尺寸和 C,2 的位置差异很大。比较高频模型，并就其对各极高频性能的影响评论这些差异。14.9 有源负载在放大器电路输出端除了增加电阻外还增加电容。确定高频增量等效电路，包括寄生电容

对于以下每一种情况，给出电容的表达式，用相关的晶体管小信号模型信号参数表示。(a) 图11.7~中的BJT负载。(b) 图11.12~中的饱和增强型MOSFET。(c) 图11.12b中的线性增强型MOSFET。(6) 图11.12~中的耗尽型MOSFET。(e) 图11.12d中的互补MOSFET。14.10 我们使用半电路分析技术来简化对称差分放大器电路的分析。现在考虑使用半电路来估算差分放大器高频拐点的含义。(a) 一个完全对称差分放大器的om将如何与该放大器的差模半电路所计算出的WHI相关？(b) 显然，如果使用共模而非差模半电路，你会估算出不同的w m。这意味着什么？14.11 某个n沟道MOSFET的沟道长度为2微米，一个g

氧化层厚度为 40 nm，电子沟道迁移率为 600 cm²/V s。阈值电压为 1 V。(a) 当 VGS 为 3 V 时，电子通过该沟道的渡越时间是多少？(b) 在相同偏置下，该晶体管的 wT 是多少？(c) 如果沟道长度减小到 1 pm，栅氧化层厚度减小到 30 nm，你在 a 和 b 中的答案如何变化？假设当栅氧化层厚度减小时，迁移率也降低到 400 cm²/V s。(4 假设 sat 为 lo7 cmls，计算这两个沟道的最小渡越时间。如果速度饱和不是影响因素（或者如果使用 方程 (10.77) 的饱和模型），还要计算该渡越时间对应的栅源电压 VGS 的值；也就是说，在 (V& - VT) = Lssat/pe 中求 VGS。(e) 是什么限制了我们不能将任何 MOSFET 偏置到沟道中载流子速度饱和的程度？14.12 在第 11 章中，我们多次使用漏极与

以及MOSFET的栅极端子。例子可见图11.15~以及习题11.12。我们当时看到，使RG非常大对于实现高增益和高输入电阻很重要，但我们没有提到这样做对电路频率响应的影响。使用习题11.12的电路，确定有限RG对该级OHI的影响。

线性放大器的高频分析 497

14.13 对于习题12.3中的电路，完成以下各项：(a) 计算差模增益的高频转折点。假设为理想电压源输入（即零源极电阻）。(b) 计算差模增益的低频转折点。(c) 共模增益的高频转折点比差模增益转折点更高还是更低？解释你的答案。


