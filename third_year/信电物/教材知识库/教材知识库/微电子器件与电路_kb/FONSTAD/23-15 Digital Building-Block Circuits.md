---
book: "Microelectronic Devices and Circuits"
code: "FONSTAD"
chapter: "15 Digital Building-Block Circuits"
sid: "23"
start_page: 511
---

## 15 Digital Building-Block Circuits

> 页码 511–516

本章我们开始讨论双极晶体管和场效应晶体管作为开关，用于执行数字逻辑运算和存储数字信息的应用。这些“数字”应用利用晶体管的大信号特性，并利用它们是非常非线性元件这一事实。因此，它们与第 11 章至第 14 章所探讨的应用相当不同，那些应用利用了晶体管的增量线性特性，并涉及它们在用于线性放大小时变信号电路中的使用。当我们谈到在数字世界中工作时，我们处理的是整数形式的信息。这与以信号形式存在的信息形成对比，后者其幅度可以落在连续变化尺度上的任意位置，正如我们在谈到在模拟世界中处理时所使用的那样。因此，不是以任意（在界限内）幅度的时变信号 vl(t) 的形式处理信息，

开关的导通和截止状态。它也足够简单，能够为像你我这样的人类设计者所理解和实用。因此，我们将专门研究使用二进制信号的数字电路，这些电路因此使用只有两个数字的数制。我们称这两个数字为零（0）和一（1），或者等价地，LO 和 HI。在接下来的几节中，我们将首先考虑晶体管如何用作开关来执行数字（特别是二进制）逻辑功能。然后，我们将研究逻辑电路的具体实现，首先用 MOSFET 实现，然后用双极晶体管实现。最后，我们将研究晶体管开关如何用于存储二进制信息，并讨论具有代表性的存储单元设计。15.1 通用二进制逻辑电路 处理和存储二进制信息的基本构建模块是反相器。因此，我们将在本节中首先以非常一般的形式研究这个电路，然后研究具体的 MOSFE

以及 BJT 实现，见第 15.2 节和第 15.3 节。15.1.1 通用反相器 反相器是一种电路，当输入信号为低电平（即小信号）时，其输出信号为高电平（即大信号）；当输入信号为大信号时，其输出信号为小信号。这种关系如图 15.1a 和 b 所示。反相器是逻辑门和存储单元的基本构建模块；复杂的逻辑电路由许多基于反相器的级相互连接而成。因此，一级的输出用作另一类似级的输入，当我们说高电平时，我们指的是与具有低输入的相同反相器级的高输出相同的输入信号。类似地，当我们说低电平时，我们指的是与具有高输入的相同反相器的低输出相同的输入信号。这听起来非常循环，确实如此，因为这正是我们想要和要求的。这种关系如图 15.1c 所示。输入和输出信号可以是电压或电流，两种类型的反相器都存在。然而，实际上，大多数反相器是基于电压的，并且往往看起来非常像共发射极/共源极线性放大器级。一般来说，如图 15.2a 所示，它们由一个晶体管（其作用类似于开关，称为驱动器件）和另一个我们称为负载的元件组成。基本思想是，当输入为低电平时，开关断开，没有电流流过负载，输出电压为高电平。当输入

DIGITAL BUILDING-BLOCK CIRCUITS 501

![插图](assets/figure/p0512_g1.png)

高时，开关闭合，电流流过负载，输出电压为低。该开关，或称驱动器件，是一个晶体管，除非由输入信号开启，否则它不导通。因此，驱动器既可以是增强型 FET，正如我们将在第 15.2 节中看到并且如图 15.2 所示，也可以是双极结型晶体管，正如我们将在第 15.3 节中看到并且如图 15.2b 所示。另一方面，耗尽型 FET 作为驱动器并不是一个有吸引力的选择。15.1.2 用反相器实现逻辑功能我们通过真值表来表示或定义逻辑运算，真值表是一种图表，它为一组完整的每个输入指定输出。作为一个例子，反相器的真值表如图 15.3 所示，同时还有一个通用反相器级。“1 low(4(4(b)图 15.2(a) 使用广义开关和负载来实现反相器功能；(b) 使用双极结型晶体管开关或驱动器的具体晶体管反相器；(c) 具体晶体管反相

使用增强型 MOSFET 驱动器。

I(4(b)图 15.3(a) 通用反相器级；(b) 其真值表。基本的反相器级可以通过将若干个不同的输入经由若干个耦合的驱动器器件组合起来，从而扩展以执行更复杂的逻辑操作。作为第一个例子，考虑 AND 功能及其反相，即 NAND 功能。逻辑 AND 是一种仅当所有输入均为 1 时输出才为 1 的功能；否则为 0。对于 NAND，仅当所有输入均为 1 时输出才为 0；否则为 1。相应的真值表如图 15.4 所示。我们可以通过将若干个驱动器（每个输入一个）串联来 realized NAND，如图 15.4b 所示，用于二输入门。图 15.4b 中的输出 Vc 表示 NAND 输出。在输出端加上一个反相器就得到各输入的 AND。图 15.4b 中的输出 VD 表示 AND 输出。另一组重要的逻辑操作是 OR 功能及其反相，即 NOR 功能。逻辑 OR 是一种功能，对于该功能

![插图](assets/figure/p0513_g1.png)

如果任一输入为 1，则输出为 1；对于 NOR，如果任一输入为 1，则输出为 0。这两个功能的真值表如图 15.4~ 所示。输出 Vc 表示 NOR 输出，VD 表示 OR 输出。我们可以通过将若干驱动器并联来 realized NOR 功能，如图 15.4d 所示。同样，OR 通过在 NOR 门之后放置一个反相器来获得。最后，我们指出，一旦我们有了 AND 和 OR 功能，就可以在这两个基本功能的基础上构建更复杂的功能。有些复杂功能甚至可以通过将一些驱动器并联、一些串联，用单个门来实现。例如，考虑图 15.4e 所示的真值表。实现该真值表的三输入门如图 15.4f 所示。构建逻辑功能的过程可以无限继续下去。这不是本书的目的，但基本反相器级所起的核心作用对你们来说应该非常清楚。W

我们将把重点放在第 15.2 节和第 15.3 节中的反相器设计上，但这样做实际上是在为任意复杂逻辑电路的设计奠定基础。$$
\begin{array}{ccc}\underbrace{\begin{array}{c}\mathbf{NAND}/\mathbf{AND}\\\hline\mathbf{P}\end{array}}_{\begin{array}{c}v_{A}\quad|\quad v_{B}\quad|\quad v_{C}\quad|\quad v_{D}\\\hline0\quad|\quad|\quad1\quad|\quad0\end{array}}&\quad\begin{array}{c}\underbrace{\begin{array}{c}\begin{c}\begin{array}{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{array}{c}\begin{c}\begin{array}{c}\begin{array}{c}\begin{array}{c}\begin{array}{c}\begin{c}\begin{array}{c}\end{array}{c}\begin{array}{c}\end{array}{c}\be\cdots
$$ ccc c NAND / AND P c v A | v B | v C | v D 0 | | 1 | 0 c c

![公式 NAND/AND 'i-pq + -](assets/formula/p0514_f2.png)

$$
\frac{\frac{v_{A}}{1}\vert\frac{v_{B}}{0}\vert}{0}
$$v A 1 v B 0 0

NAND/AND 输入 输出 'i-pq P +v + NOWOR IrJuJ 输出 El - vD vE vB vC - VA 0 0 1 0 0 0 1 0 0 1 0 1 1 0 0 0 1 1 0 1 1 1 0 0 0 1 0 0 1 1 1 1 0 1 0 1 0 1 1 1 F l 图15.4 基于反相器级扩展的逻辑操作：(a) AND和NAND功能的真值表；(b) (a)的电路实现；(c) OR和NOR功能的真值表；(6) (c)的实现；(e) 多操作真值表；cf，(e)的电路实现。503

![插图](assets/figure/p0514_g1.png)

$$
\frac{\frac{v_{A}}{1}\vert\frac{v_{B}}{0}\vert}{0}
$$

> 原图：![公式](assets/formula/p0514_f3.png)


#### 15.1.3 Objectives in Inverter Design

> 页码 516–557

对准相应器且第一个 ES OUT1 =f IN1 对准

我们可以识别任何反相器的若干关键特性，这些特性为设计特定反相器电路提供了有用的准则。特别地，有它工作的高电平和低电平；它工作的速度；它消耗的功率；速度与功率之间设计权衡的限制，这一限制通过功率-延迟积来量化；其输出能够连接的级数，我们称这一特性为扇出；它接受多个输入的容易程度（其扇入）；它呈现给前级的负载；它对噪声的敏感度，通过引用所谓的噪声容限来量化；最后，它的尺寸和复杂度（即其可制造性）。我们将在下面依次考虑这些特性中的每一个。a) 高电平和低电平，如图 15.1c 所示，反相器的高电平和低电平必须满足一种非常特定的关系。具体而言，当输入

![公式 I.’OUT1 = f (I.’INl>](assets/formula/p0515_f1.png)

ut 为 Vm，则输出必须为 Vw，其中 Vm 是产生输出 V’O 的输入。对于给定反相器电路，确定这些电压电平的第一步是确定该电路的大信号转移特性（即 VOUT 对 VIN）。一个典型示例绘于图 15.5~~ 中。有了这一信息，我们所寻求的自洽高、低电压集合便可 readily 确定。参看图 15.1~~，我们看到第一级反相器的输入和输出 vm1 和 ~必须通过第一级由反相器转移特性相关联：I.’OUT1 = f (I.’INl>(15.1)同时，vm2 和 vom 必须通过第二级以相同方式相关联：vOUT2 = f (VIN2)(1 5.2a)然而，由于 V / I N ~ 是 ‘VOUTI，且 YOUT;! 是 vml，这最后一个方程也可视为 vml 和 ~即 0~1 之间的另一种关系；VINl = f(VOUT1)(15.2b)将式 (15.1) 和式 (15.2b) 结合，得到要求解 VIN1 的单个方程

VINI = f [f (I.’rNI)I(15.3)求解该表达式最简单且最有启发性的方法是图解法，如图 1 5 3 所示。实线为 En。(15.1)，虚线为 Eq. (15.2b)。它们的交点代表 Eq. 15.3 的解。观察图 15.5b，我们看到有三个可能的 VIN 满足 Eq. (15.3)（以及三个对应的 VOUT 值）。在这三个 vIN1 解中，最低者对应于 VLO，最高者对应于 VHI。中间值 VTR 不是稳定解。（“TR”代表“trigger”，当我们下面讨论噪声容限时，这个名称会变得清楚。）

VOuT t 数字构建模块电路 505 VOuTl 4.

vHI

VTR

VLO VIN 1$$
\frac{d\nu_{\mathrm{0U T}}}{d t}=\frac{i_{L}}{C_{L}}
$$

$$
\frac{d\nu_{\mathrm{0U T}}}{d t}=\frac{i_{L}}{C_{L}}
$$

> 原图：![公式](assets/formula/p0516_f1.png)

$$
_\mathrm{N}+\frac{1}{2}P_{\mathrm{O F F}}+f_{\mathrm{C L C}}
$$一般来说，i L 将是 POUT 的函数，正如我们在第 15.2 节和第 15.3 节中考察具体反相器设计时将看到的那样。从断开到导通的开关时间由开关晶体管，即驱动晶体管决定，它必须在输出节点从 vm 摆动到 VLO 时对其放电。它传导该放电电流以及负载电流，因此我们有以下关联驱动漏极电流和输出电压的表达式：(15.5a)由此得到(1 5.5b)在该表达式中，i D D 和 i~ 都是 VOUT 的函数，并且一般来说 i D D 远大于 iL。在许多反相器中，该瞬态显著快于从导通到断开的瞬态。正如我们在写出式 (15.4a) 之前所述，上述方程仅当我们能够假设电荷存储可以建模为理想线性电容器时才有效，但我们就负载电流在输出节点充电中的重要性以及驱动电流与负载电流在放电中的差异所得出的基本结论

$$
_\mathrm{N}+\frac{1}{2}P_{\mathrm{O F F}}+f_{\mathrm{C L C}}
$$

> 原图：![公式](assets/formula/p0517_f1.png)

它同样具有相当的普遍性。节点充电（或放电）的速率与流入（或流出）该节点的净电流成正比、与存储在该节点的电荷量成反比这一概念也是如此。我们将在第 16 章中更详细地研究所有这些问题，该章专门分析开关瞬态和速度。c) 功耗。反相器级所消耗的功率取决于其逻辑状态，因此我们所说的反相器平均功率，是指它平均有一半时间处于每种状态时所消耗的功率。此外，反相器每次改变状态时都会消耗额外的功率，因为这样做时能量必须被存入或取出器件中的电荷存储。因此，平均功耗中还有一个分量取决于反相器被开关的频率，即时钟频率。将这些分量合在一起，我们得到以下表达式：1 1 PAVE = ZPON + ~P

OFF + ~CLOCKECYCLE(15.6)其中 PON 和 P o p 分别是反相器“开”态和“关”态耗散的平均功率，CLOCK 是时钟频率，是每个周期开关过程中耗散的能量。前两项中的因子假设反相器一半时间开、一半时间关，如我们所述，并且假设开关时间是总周期时间的一小部分。

数字构建模块电路 507

如果情况并非如此，这些因子应相应调整。此外，将 ECYCLE 乘以 CLOCK，而不是乘以 CLOCK 的一部分，假设反相器每个周期都开关，这显然是对平均栅极的最坏情况假设。d) 功率-延迟积。对前两个小节中关于开关速度和功耗讨论稍加思考就会发现，这两个量随某些设计变量（如负载电流）以相同方式变化，而随另一些变量（如电荷存储的大小）以相反方式变化。一般来说，我们希望提高电路速度并降低其功耗，并且由于这些因素的相互依赖关系，方便定义一个第三量，清楚地表明我们的设计选项是什么（即，我们可以做什么来改善两方面的性能，以及何时必须折衷）。常用于此目的的参数是功率-延迟积。所谓“延迟”，我们指的是 t

一个完整逻辑周期的最小长度（即低到高转换与高到低转换的开关瞬态之和）。显然，为最大速度进行设计等价于为最小延迟进行设计。将一个周期内的平均功耗与最小延迟相乘，得到我们称为功耗-延迟积的量。功耗-延迟积具有能量的单位，是理解反相器设计折衷的一个有用参数。e) 扇入与扇出。反相器级的扇入是它所具有的输入数目。当然，一个简单反相器只有一个输入信号，但由于我们是将反相器视为多输入逻辑门的基础，正如我们在图15.4中所做的那样，我们将要在每种情况下考虑如何为NAND和NOR功能向基本反相器级添加多个输入，以及这些输入对反相器性能有何影响。反相器级的扇出是能够

n 可连接到其输出端，而仍使电路保持功能并维持有用的高、低输出电平。因此，扇出在很大程度上取决于后续各级需要多少输入电流以及反相器级能够提供多少输出。某一级的开关速度也会受到连接到其输出端的级数的影响，而这可能对扇出构成另一项限制。在实践中，3 或 4 的扇入和扇出通常足以满足反相器设计。至少需要 2 才能做任何有用的事，而多于 4 则很少需要。f) 噪声容限。从功耗角度考虑，希望将反相器中的电压电平保持得尽可能低。考虑到在这方面限制我们的因素，我们通常发现最小电源电压由反相器状态的稳定性决定。任何电气系统中都存在随机的电压和电流波动，

而这种“噪声”可能会在波动足够大时无意中使一串反相器（即一系列门）改变状态。衡量波动必须多大才能使给定反相器脱离某一特定状态的量度，就是该状态的噪声容限。我们可以从反相器的转移特性曲线求出其噪声容限。参见图 15.5b，回想一下，对于 vm 和 VOUT 存在第三个解，我们曾说过它是不稳定的，并且落在我们选定用于确定 Vi0 和 VHI 的两个解之间。这第三个解，V IN = VOUT = VTR，是不稳定的，因为 VIN 偏离该值 VTR 的任何微小波动都会使电路切换到另外两个解之一（切换到哪一个取决于波动的符号）。这很重要，因为如果我们现在认为自己处于两个稳定解点之一，并且出现了一个足够大的电压波动，暂时把我们推过不稳定点 VTR，那

e 反相器会无意中切换状态。当我们把若干个反相器连接成链时，如果增量电压增益的幅度超过 1，这些波动就会通过该链被放大。因此，即使初始波动不足以将我们推过 VTR，它也可能变得足够大，从而切换后一级；因此，关键裕量是 VLO 与 VHI 之间的电压差，以及传输特性曲线上斜率幅度（即增益）超过 1 的最近点。这些点在 Fig. 15.6 上标记为 V ~ L 和 V ~ H。我们将低电平和高电平状态的噪声裕量 NMLO 和 NMHI 分别定义为 (&L - VLO) 和 (VHI - K H )。也就是说 NMLO = ( V l L - VLO)(15.7a)以及 应当清楚，我们希望这两个噪声裕量相等且尽可能大。因此，最优情况下，我们希望将反相器设计成具有尽可能尖锐且陡峭的传输特性，并使陡峭部分居中于

VHI 和 VLO。后一特性与将 V- 设计为近似 (Vm + V~0)/2 相一致。g) 可制造性。正如我们刚刚概述的所有性能考量一样重要，还需关注基于给定反相器设计构建集成电路的问题。我们称之为可制造性。它受以下因素影响：电路及制造工艺的复杂度、构成模块电路的尺寸以及实现目标逻辑功能所需的构成模块单元数量，还有设计对工艺变化的容差。我们在此不打算详尽处理这些问题，但会不时加以评论，重要的是你要对这些保持敏感。

VOUT 数字构成模块电路 509$$
\begin{array}{c}\gamma_{\mathrm{L}0}\cdot\gamma_{\mathrm{IL}}\\\downarrow\rightarrow\mid\rightarrow\quad\mid\rightarrow\quad\mid\rightarrow\quad\mid\\\mathrm{II.O.margin}\quad\rightarrow\quad\mathrm{HI.margin}\end{array}
$$array c L 0 IL II.O.margin HI.margin array

$$
\begin{array}{c}\gamma_{\mathrm{L}0}\cdot\gamma_{\mathrm{IL}}\\\downarrow\rightarrow\mid\rightarrow\quad\mid\rightarrow\quad\mid\rightarrow\quad\mid\\\mathrm{II.O.margin}\quad\rightarrow\quad\mathrm{HI.margin}\end{array}
$$

> 原图：![公式](assets/formula/p0520_f1.png)

$$
\begin{array}{c}\gamma_{\mathrm{L}0}\cdot\gamma_{\mathrm{IL}}\\\downarrow\rightarrow\mid\rightarrow\quad\mid\rightarrow\quad\mid\rightarrow\quad\mid\\\mathrm{II.O.margin}\quad\rightarrow\quad\mathrm{HI.margin}\end{array}
$$ c L 0 IL II.O.margin HI.margin

LO margin HI margin 图 15.6 典型反相器级的转移特性，其中标出了单位增量电压增益点 V~L 和 V l ~，并分别标出了高、低噪声容限 NMHI 和 N M L ~。15.1.4 确定转移特性 从前面对反相器设计目标的讨论可以清楚地看出，反相器的转移特性是其关键特征之一。因此，理解如何针对给定反相器确定该特性，以及如何随后设计特定反相器以实现期望的转移特性，非常重要。一般来说，转移特性可以通过对驱动器顶部节点处的电流求和来确定。来自电压源并经过负载器件的电流以及从输出端流入后续栅极的电流通常仅是 VOUT 的函数，而经过驱动器的电流则是 vm 的函数，并且可能也是 VOUT 的函数。基尔霍夫

$$
\begin{array}{c}\gamma_{\mathrm{L}0}\cdot\gamma_{\mathrm{IL}}\\\downarrow\rightarrow\mid\rightarrow\quad\mid\rightarrow\quad\mid\rightarrow\quad\mid\\\mathrm{II.O.margin}\quad\rightarrow\quad\mathrm{HI.margin}\end{array}
$$

> 原图：![公式](assets/formula/p0520_f1.png)

对该节点应用电流定律，从而得到 vm 与 VOUT 之间的所需关系。如果我们有驱动器和负载器件端特性的解析表达式，就可以解析地确定传输特性。我们将在后续各节中看到许多这样的例子。或者，以图形方式确定传输特性通常既方便和/或具有启发性。为此，我们可以绘制一族将驱动器电流与 VOUT 关联的曲线，以 V I N 作为阶梯变量。在同一张图上，将负载电流与流入下一级的电流之差绘制在相同的坐标轴上；这条曲线称为负载线。负载线与驱动器的交点

 0.00 1 0.00 + = 0.00 1 0.00 + = 0.00 1 0.00 + 0.00 1 0 1 +

![公式 1 + vDD 300 t /r](assets/formula/p0521_f1.png)

对齐矩阵 0.00 1 0.00 矩阵 + = 矩阵 0.00 1 0.00 矩阵 + = 矩阵 0.00 1 0.00 矩阵 + 矩阵 0.00 1 0 1 矩阵 +

![公式 1 + vDD 300 t /r](assets/formula/p0521_f1.png)

1 + vDD

对齐矩阵 0.00 1 0.00 矩阵 + = 矩阵 0.00 1 0.00 矩阵 + = 矩阵 0.00 1 0.00 矩阵 + 矩阵 0.00 1 0 1 矩阵 +

![公式 1 + vDD 300 t /r](assets/formula/p0521_f1.png)

300 t /r

对齐矩阵 0.00 1 0.00 矩阵 + = 矩阵 0.00 1 0.00 矩阵 + = 矩阵 0.00 1 0.00 矩阵 + 矩阵 0.00 1 0 1 矩阵 +

![公式 1 + vDD 300 t /r](assets/formula/p0521_f1.png)

4.5v

对齐矩阵 0.00 1 0.00 矩阵 + = 矩阵 0.00 1 0.00 矩阵 + = 矩阵 0.00 1 0.00 矩阵 + 矩阵 0.00 1 0 1 矩阵 +

![公式 1 + vDD 300 t /r](assets/formula/p0521_f1.png)

图15.7(a) 反相器静态传输特性的图解确定，反相器如(b)所示。实际传输特性可在图15.11中找到。在给定XN处的曲线给出相应的V~UT。这一过程在图15.7中对一个我们将在15.2.3节研究的反相器进行了说明。15.2 MOSFET逻辑

MOSFET已被证明是集成电路逻辑中极为理想的器件，因为它相对简单（与双极晶体管相比）、尺寸小且功率需求低（很大程度上由于其无限大的输入电阻）；只有在速度方面，MOSFET逻辑电路才不及双极逻辑电路。在本节中，我们将考察几种MOSFET逻辑家族。它们基本上都是共源电路，仅在负载器件的性质上有所不同。我们用来说明不同MOSFET逻辑家族的示例都将使用n沟道增强型MOSFET作为驱动器件，因为

它们比 p 沟道器件更快。然而，历史上最早的商用 MOSFET 逻辑使用的是 p 沟道 MOSFET，因为制造增强型 n 沟道 MOSFET 比制造增强型 p 沟道器件更困难。问题在于 Si-SiO2 界面处天然存在的正表面态电荷密度（见第 9.5 节，第 257 页）。在人们学会如何控制、最小化并最终抵消这种电荷的影响之前，n 沟道器件往往只能是耗尽型器件。当然，我们不必过分担心这些问题，因为在我们大多数人出生之前它们就已经被解决了，但它们仍然值得记住，因为它们有助于解释我们将在

IIIA! RTIINC-BIGr'K (IRCLITS

研究中涉及的各种逻辑家族在当前占主导地位的技术演进中所起的作用。因此，我们将在以下各节的若干处提及这段历史。15.2.1 电阻负载最简单的 NMOSFET 反相器是一个带有电阻负载的增强型驱动器。如图 15.8 所示。为分析该电路，我们首先写出负载电流作为输出电压函数的表达式。这一关系对我们很重要，因为它在两方面发挥作用：第一，在开关瞬态中；第二，在转移特性中。我们稍后将讨论开关瞬态；现在我们先关注转移特性。在该反相器中，(D) - I(T!(15.8)R1。寻找静态转移特性所遵循的通用步骤是：将该负载电流表达式与驱动器漏极电流的表达式相等，并求解所得关于 Vout 的方程，其中以 Vin 为变量。驱动器电流的表达式取决于

![插图](assets/figure/p0522_g1.png)

![公式 (D) - I(T!](assets/formula/p0522_f1.png)

$$
\nu_{\mathrm{O U T}}=V_{D D}-(V_{D D}-\nu_{\mathrm{L O}})e^{-t/R_{L}C_{L}}
$$这些特性在图 15.8b 中针对一组代表性参数绘制：VDD = 5 V、VT = 1 V 和 RLK = 2 V-l。这些值给出了合理的转移特性，其中 VLO 约为 0.6 V [由式(15.11b)在 XN = V’D，即 VHI 时求解得到]，VHI 等于 5 V [由式(15.9b)]：非常希望 VLO 小于 VT，以便当输入为低时驱动器件截止。电路设计者通常必须选择 RL 和 K 来实现这一结果。我们不再进一步关注改进这类反相器级的设计，因为电阻负载几乎没有商业意义。相反，我们将把注意力转向其他负载。然而，在离开电阻负载之前，我们还应指出几个额外的要点。首先，注意导通到截止的开关瞬态只是一个时间常数为 RLCL 的指数函数，假设动态负载是值为 CL 的线性电容器。也就是说，我们有(15.8‘)A

$$
\nu_{\mathrm{O U T}}=V_{D D}-(V_{D D}-\nu_{\mathrm{L O}})e^{-t/R_{L}C_{L}}
$$

> 原图：![公式](assets/formula/p0524_f1.png)

假设反相器在 t = 0 时开关，并且对于 t ≤ 0 有 VOUT = VLO，我们得到 VOUT 为 VOUT = VDD - (VDD - VLO) e - ~ / R L C L 对于 t ≥ 0(15.12)当我们在下文讨论其他负载以及在第 16 章详细讨论开关瞬态时，我们将把这一结果作为参考点。其次，注意由于当反相器处于其“截止”状态时 iD 为零，POW 也为零。这是坚持 VLO 小于驱动器件的阈值电压的主要动机。最后，由于本节我们将考察的所有级都使用相同类型的开关（或驱动）器件，它们具有相同的扇入和扇出特性；因此，在继续考察其他可能的负载之前，现在讨论这些特性是合适的。首先，每一级的输入是一个 MOSFET 栅极，因此不存在对前级输出的静态加载。扇出的限制因此将由动态因素决定，这是第 16 章的主题。

16. 第二，为了获得多个输入，我们按图15.4~1所示串联添加驱动器件以用于NAND操作，或按图15.4~所示并联添加以用于NOR操作。*正如我们所看到的，一个重要的设计参数是驱动器K因子，当我们有多个驱动器件时，我们希望调整它们的尺寸，使得它们合在一起产生目标K值。当驱动器（假设有n个）串联时，这意味着我们希望栅极长度之和nL除以栅极宽度W（我们假设这n个驱动器都相同）等于目标W/L比。由于我们通常按照所能制造的最小栅极长度来设计器件，这意味着每个输入器件应当具有一个*对于CMOS，情况稍复杂一些，我们将在15.2.4节讨论。$$
is always either saturated or cut of(K_{L}(V_{D D}-\nu_{\mathrm{O U T}}-V_{T})^{2}/2,whereK_{L}less than(V_{D D}-V_{T})^{\cdot}i_{L}is0other.
$$总是要么饱和，要么截止K L V D D - O U T -V T 2 /2，其中K L 小于 V D D -V T i L 为0其他。

$$
is always either saturated or cut of(K_{L}(V_{D D}-\nu_{\mathrm{O U T}}-V_{T})^{2}/2,whereK_{L}less than(V_{D D}-V_{T})^{\cdot}i_{L}is0other.
$$

> 原图：![公式](assets/formula/p0525_f1.png)

$$
\begin{aligned}&(\nu_{\mathrm{IN}}-V_{T})=0\quad(\Sigma_{D}\text{out}0.1)\quad&(15.1)\\&i_{D}=0\quad&(15.1)\\&\therefore\nu_{\mathrm{OUT}}=V_{DD}-V_{T}\quad&(15.1)\\&0\leq(\nu_{\mathrm{IN}}-V_{T})\leq\nu_{\mathrm{OUT}}\quad&[Q_{D}\text{saturated}]\\&i_{D}=\frac{K_{L}}{2}(V_{DD}-\nu_{\mathrm{OUT}}-V_{T})^{2}=\frac{K_{D}}{2}(\nu_{\mathrm{IN}}-V_{T})^{2}\quad&(15.1)\\&\therefore\nu_{\mathrm{OUT}}=V_{DD}-V_{T}-\sqrt{\frac{K_{D}}{K_{L}}}(\nu_{\mathrm{IN}}-V_{T})\quad&(15.1)\\ \end{aligned}
$$ IN -V T =0 D out 0.1 15.1 i D =0 15.1 OUT =V DD -V T 15.1 0 IN -V T OUT Q D saturated i D = K L 2 V DD - OUT -V T 2 = K D 2 IN -V T 2 15.1 OUT =V DD -V T - K D K L IN -V T 15.1

nW 的栅极宽度（即 n W / n L = W / L）。当驱动器并联时，情况更为复杂，因为任意组合的驱动器导通都会切换反相器的状态，并且不可能对所有可能的输入都具有相同的有效 K 因子。也就是说，如果只有一个输入为高电平，则有效驱动器栅极宽度为 W；如果两个为高电平，则为 2W，依此类推。幸运的是，MOSFET 反相器级的性能通常随着驱动器 K 因子的增加而提高，因此如果在我们的设计中假设一个高电平输入，那么随着更多高电平输入，情况只会变得更好。因此，对于多个并联驱动器，我们将每个驱动器的目标 W / L 比设计为相同值。15.2.2 增强型负载 使用电阻作为负载的一个主要问题是所需电阻占用较大的面积。例如，在上述示例中，R L K 乘积为 2 V-l，并且如果我们假设典型的 K 值为 50 至 100 p,A/V2，我们会发现电阻值为 20 至 40 k a！如此大的值

$$
\begin{aligned}&(\nu_{\mathrm{IN}}-V_{T})=0\quad(\Sigma_{D}\text{out}0.1)\quad&(15.1)\\&i_{D}=0\quad&(15.1)\\&\therefore\nu_{\mathrm{OUT}}=V_{DD}-V_{T}\quad&(15.1)\\&0\leq(\nu_{\mathrm{IN}}-V_{T})\leq\nu_{\mathrm{OUT}}\quad&[Q_{D}\text{saturated}]\\&i_{D}=\frac{K_{L}}{2}(V_{DD}-\nu_{\mathrm{OUT}}-V_{T})^{2}=\frac{K_{D}}{2}(\nu_{\mathrm{IN}}-V_{T})^{2}\quad&(15.1)\\&\therefore\nu_{\mathrm{OUT}}=V_{DD}-V_{T}-\sqrt{\frac{K_{D}}{K_{L}}}(\nu_{\mathrm{IN}}-V_{T})\quad&(15.1)\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0525_f2.png)

可从沉积并图案化在 Si 晶圆表面上的薄膜电阻膜获得，但大多数制造商并未开发此类技术，而是转而研究使用另一个 MOSFET 作为负载。最适合用于此目的的 MOSFET 是增强型 MOSFET，与用于驱动器的那些相同。它们将具有相同的阈值，但可以具有不同的 K 值，因为改变 K 仅涉及改变 W / L 比。我们将研究使用增强型负载的两种方式：将栅极和漏极连接，使负载 MOSFET 处于饱和状态；以及将栅极连接到单独的电源，使负载 MOSFET 始终处于其线性区。下面我们依次讨论每一种。a) 饱和负载。将增强型 MOSFET 用作负载的最简单方式是按图 15.9~1 所示连接其栅极和漏极。以这种方式连接时，对于负载 MOSFET，VDS 始终大于 (VGS- Vr)，因此它始终要么饱和要么截止。于是负载电流

就 VOUT 而言，为 KL(V'D - VOW - V T ) ~ / ~，其中 KL 指的是负载器件，只要 VOW 小于 (VDD - V,);否则 iL 为 0。同样，驱动器件漏极电流的正确表达式取决于 v p ~和 VOUT 的相对大小，并且我们同样有三个区域：区域 I:(VIN - V,) 5 0[QD 截止] i D = 0(15.13a)。'. V O W = VDD - v,(15.13b)区域 II:[QD 饱和]0 5 (VIN - V,) 5 VOUT i D = -(VDD - VOW - KL KD - V T ) ~(15.14a)= ~(VIN 2.*. VOUT = VDD - Vr -(1 5.14b)

数字构建模块电路 515

0 0 1 2 3 4 5(c 1 图 15.9(a) 采用 n 沟道增强型驱动器和饱和 n 沟道增强型负载的 MOSFET 反相器级；(b) 静态转移特性，假设 VDD = 6 V、V, = 1 V、KD = 50 pA/V2 和 KL = 10 pA/V2；(c) 负载的电流特性。区域 III: 0 I VOUT 5 (vw - VT)[QD 线性](15.15a):. VOUT: VIN 的二次函数；凹向上(1 5.15b)该静态转移特性绘制于图 15.9b 中，假设 V'D = 6 V、VT = 1 V、KL = 10 pA/V2 和 KD = 50 pA/V2。使用这些参数时，VHI 与我们的电阻负载示例中相同（即 5 V），因此两种反相器都必须

![插图](assets/figure/p0526_g1.png)

$$
\begin{array}{r l}&{\mathrm{a e a r~r e s i s t o r.}}\\ &{\mathrm{b~=~5~V,~}V_{G G}=}\\ &{\mathrm{n~i n~F i g.~}15.10\mathrm{b};}\end{array}
$$在导通到关断的瞬态过程中，将它们的动态负载充电到相当的水平。此外，当 VOW = 0 时，两个电路中的 iL 相同，这确保了两者中的 PoN 相似。基于这两个考虑[即 VHI 和 iL(O) 的可比值]，我们可以在这些两个反相器的性能之间进行有意义的比较。特别地，通过比较我们在图 15.8 和图 15.9 中分别绘制的两个负载电流表达式，我们可以立即看到，该电路在导通-关断循环中的切换速度将比电阻负载的反相器慢得多。通过饱和增强型 MOSFET 负载的电流明显低于通过电阻负载的电流，因此 dvou~/dt 将更小。问题在于负载的有效电阻太大；要使其更小，我们必须更强地开启负载 MOSFET，而这样做需要在栅极上施加更多偏置。我们将在接下来看到如何做到这一点。b) 线性负载

$$
\begin{array}{r l}&{\mathrm{a e a r~r e s i s t o r.}}\\ &{\mathrm{b~=~5~V,~}V_{G G}=}\\ &{\mathrm{n~i n~F i g.~}15.10\mathrm{b};}\end{array}
$$

> 原图：![公式](assets/formula/p0527_f1.png)

d. 对饱和负载高有效电阻问题的“修复”方法是在负载 MOSFET 的栅极上施加偏置 VGG，如图 15.loa 所示。负载电流现在为(15.16a)L J，在 VGG 非常大的极限下趋近于(15.16b)。将最后一个表达式与 方程 (15.7) 比较，你可以看出它们具有相同的形式，并且强偏置的 MOSFET 负载看起来像一个线性电阻。该反相器电路在 V D ~= 5 V、VGG =15 V、VT = 1 V、KD = 50 pA/V2 和 KL = 2 pA/V2 时的转移特性如图 15.10b 所示；负载电流相对于 VOW 的曲线如图 15.10~ 所示。实际上，向电路中添加第二个电压源 VGG 是一种麻烦的复杂化，但并不像你最初可能猜想的那样，是因为它消耗大量额外功率。这个源实际上提供的功率非常少，因为它只连接到 MOSFET 栅极，因此不提供静态电流。添加 VGG 的问题在于它必须连接到 eve

电路中的逻辑门，这使得整个集成电路比原本更大，并使版图复杂化。尽管如此，这些电路仍使用了多年，采用 p 沟道 MOSFET，之后才发展出制造 n 沟道 MOSFET 的技术以及我们接下来将讨论的反相器级。15.2.3 耗尽模式负载：n-MOS 当我们使用增强模式负载时，必须施加大的栅极偏置才能获得接近具有电阻负载的相当反相器的开关速度，但我们真正想要的是开关得更快。为此，我们需要一个负载，通过它的电流不会随着输出

VCC$$
\begin{aligned}&v_{OUT}=\\ &4.4\begin{vmatrix}\\ &\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\vdots&\vdots&\vdots\\&\frac{1}{\sqrt{N}}&\cdots&\frac{1}{\sqrt{N}}\\&v_{INN}=v_{INN}&\cdots&\frac{1}{\sqrt{N}}\\ &\end{vmatrix}\\ \end{aligned}
$$

$$
\begin{aligned}&v_{OUT}=\\ &4.4\begin{vmatrix}\\ &\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\vdots&\vdots&\vdots\\&\frac{1}{\sqrt{N}}&\cdots&\frac{1}{\sqrt{N}}\\&v_{INN}=v_{INN}&\cdots&\frac{1}{\sqrt{N}}\\ &\end{vmatrix}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0528_f1.png)

$$
\begin{aligned}&v_{OUT}=\\ &4.4\begin{vmatrix}\\ &\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\vdots&\vdots&\vdots\\&\frac{1}{\sqrt{N}}&\cdots&\frac{1}{\sqrt{N}}\\&v_{INN}=v_{INN}&\cdots&\frac{1}{\sqrt{N}}\\ &\end{vmatrix}\\ \end{aligned}
$$I///,/ / / /

00 K.)

电阻负载

0 1 2 3 4 5(C)图 15.10(a) 采用 n 沟道增强型驱动器和线性 n 沟道增强型负载的 MOSFET 反相器级：(b) 假定 VDD = 5 V、VGG = 15 V、VT = 1 V、KD = 50 pA/V2 和 KL = 2 pA/V2 时的静态转移特性；(c) 负载的电流特性。517

$$
\begin{aligned}&v_{OUT}=\\ &4.4\begin{vmatrix}\\ &\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\frac{1}{\sqrt{1}}&\cdots&\frac{1}{\sqrt{N}}\\&\vdots&\vdots&\vdots\\&\frac{1}{\sqrt{N}}&\cdots&\frac{1}{\sqrt{N}}\\&v_{INN}=v_{INN}&\cdots&\frac{1}{\sqrt{N}}\\ &\end{vmatrix}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0528_f1.png)

$$
\begin{array}{r l}&{\quad n\mathrm{-c h a n n e l~M O S F E T.)~W h e n~}\nu_{\mathrm{O U T}}\mathrm{~i s~g r e a t e r~t h a n~}(}\\ &{\quad i_{L}\mathrm{~i s~}K_{L}[-V_{T L}-(V_{D D}-\nu_{\mathrm{O U T}})/2](V_{D D}-\nu_{\mathrm{O U T}}).}\\ &{\quad\mathrm{T h e~t r a n s f e r~c h a r c e t r i s t i c~o f~t h i s~i n v e r t e r~i s~m o~}}\end{array}
$$n 沟道 MOSFET 阵列。当 OUT 大于 iL 时，即 KL‑VTL‑VDD‑OUT/2VDD‑OUT。该反相器的转移特性为$$
\begin{aligned}&w=V_{001}=V_{1N}\\&i_{D}=\frac{K_{L}}{2}V_{TL}^{2}=K_{L}\\ \end{aligned}
$$对齐 w=V 001 =V 1N i D = K L 2 V TL 2 =K L 对齐

该转移特性在图15.11b中用实线绘制，其中 V DD =3；V 0 V T D =1；V，V T L =‑1；V,K D =50；A / V 2，以及；K L =250；A / V 2。相应地，V T D 为5V，V D 约为0.7V，V T D 约为3.2V。

$$
\begin{array}{r l}&{\quad n\mathrm{-c h a n n e l~M O S F E T.)~W h e n~}\nu_{\mathrm{O U T}}\mathrm{~i s~g r e a t e r~t h a n~}(}\\ &{\quad i_{L}\mathrm{~i s~}K_{L}[-V_{T L}-(V_{D D}-\nu_{\mathrm{O U T}})/2](V_{D D}-\nu_{\mathrm{O U T}}).}\\ &{\quad\mathrm{T h e~t r a n s f e r~c h a r c e t r i s t i c~o f~t h i s~i n v e r t e r~i s~m o~}}\end{array}
$$

> 原图：![公式](assets/formula/p0529_f1.png)

$$
\begin{aligned}&w=V_{001}=V_{1N}\\&i_{D}=\frac{K_{L}}{2}V_{TL}^{2}=K_{L}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0529_f2.png)

$$
This transfer characteristic is plotted in Fig.15.11b(solid curve)usingV_{D D}=3\;\mathrm{V}_{0}V_{T D}=1\;\mathrm{V},V_{T L}=-1\;\mathrm{V},K_{D}=50\;\mu\mathrm{A}/\mathrm{V}^{2},\mathrm{a n d}\;K_{L}=250\;\mu\mathrm{A}/\mathrm{V}^{2}.Correspondensity,V_{T D}is5V,V_{D}is approximately0.7V andV_{T D}is approximately3.2V.
$$

> 原图：![公式](assets/formula/p0529_f3.png)

电压 V O U ~ 增大，直到 VOUT 达到 VHI。一种近似此行为的器件是 VGS = 0 的耗尽型 MOSFET；使用此类 MOSFET 作为负载的反相器如图 15.11a 所示。对于该电路，当 VOUT 小于 (VDD + VTL) 时，负载电流 iL 为 KLV;~/Z，其中 VTL 是负载器件的阈值。（注意，对于耗尽型 n 沟道 MOSFET，VTL 为负。）当 VOW 大于 (V’D + VTL) 时，负载电流 i L 为 KL[-VTL - (VDD - vOUT)/21(vDD - VOUT)*该反相器的转移特性更为复杂，因为负载器件和驱动器件都可能具有若干不同的状态。结果表明，该特性有四个区域：区域 I：( V I N - VTD) I[QD 截止，Q L 线性]0(15.17a)(15.17b)区域 11：0 5 (vm - VTD) 5 (VDD) + VTL) 5 VOUT[QD 饱和，Q L 线性]..,(15.18a)vow：VIN 的二次函数；凹向下(15.18b)区域 111：0 5 (vm - VTD) 5 VOUT 5 +(VDD + VTL)[QD 和 Q L 饱和]( 15,19a)vow：任意

从 PlvTLl 到 (VDD + VTL)K D(15.19b)vm vTD + F I V T L I(15.19~)KD 区域 IV：0 5 VOW 5 (vm - VTD)[QD 近似，Q L 饱和]iD = yv,, =KD ( vm - vTD - 7 ) V O U T KL 2 VOUT(15.20a)VOW：vm 的二次函数；开口向上(1 5.20b)该转移特性绘制于图 15.11 b（实线曲线）中，使用 VDD = 5 V、VTD = 1 V、VTL = - 1 V、K D = 50,uA/V2 和 KL = 250 pA/V2。相应地，Vm 为 5 V，VLO 约为 0.7 V，V m 约为 3.2 V。由式 (15.19~) 可见，在区域 III 中曲线垂直处的输入电压（也是 VTR 的值）由阈值电压和 KL 与 K D 之比决定。我们可以利用这种依赖关系来优化该逻辑系列中的噪声容限。该特性中的区域 III 值得进一步讨论。按照我们的简单大信号模型，它是垂直的，但实际上它具有有限的斜率，因为

VOuT (VI 数字构建模块电路 519$$
\begin{aligned}&\begin{bmatrix}\\ &0&1&1&1&1&1\\&0&1&2&3&4&5&\nu_{OUT}(V)\\&&&&(c)&&&\\&&&&&&\ddots&\\&&&&&i_D&&\\&&&&&&&\\&&&&&&&\\&\end{bmatrix}\\ &=\frac{1}{2}\\ \end{aligned}
$$

![插图](assets/figure/p0530_g1.png)

$$
\begin{aligned}&\begin{bmatrix}\\ &0&1&1&1&1&1\\&0&1&2&3&4&5&\nu_{OUT}(V)\\&&&&(c)&&&\\&&&&&&\ddots&\\&&&&&i_D&&\\&&&&&&&\\&&&&&&&\\&\end{bmatrix}\\ &=\frac{1}{2}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0530_f2.png)

$$
\begin{aligned}&\left\{\begin{array}{l}100\uparrow\\ \\ 50\uparrow\\ \end{array}\right\}\\ \end{aligned}

\begin{aligned}&\begin{bmatrix}\\ &0&1&1&1&1&1\\&0&1&2&3&4&5&\nu_{OUT}(V)\\&&&&(c)&&&\\&&&&&&\ddots&\\&&&&&i_D&&\\&&&&&&&\\&&&&&&&\\&\end{bmatrix}\\ &=\frac{1}{2}\\ \end{aligned}
$$电阻负载\ \\I '\0 - I I I 0 1 2 3 4 5

![插图](assets/figure/p0530_g1.png)

$$
\begin{aligned}&\left\{\begin{array}{l}100\uparrow\\ \\ 50\uparrow\\ \end{array}\right\}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0530_f1.png)

$$
\begin{aligned}&\begin{bmatrix}\\ &0&1&1&1&1&1\\&0&1&2&3&4&5&\nu_{OUT}(V)\\&&&&(c)&&&\\&&&&&&\ddots&\\&&&&&i_D&&\\&&&&&&&\\&&&&&&&\\&\end{bmatrix}\\ &=\frac{1}{2}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0530_f2.png)

$$
\begin{aligned}&\begin{bmatrix}\\ &0&1&1&1&1&1\\&0&1&2&3&4&5&\nu_{OUT}(V)\\&&&&(c)&&&\\&&&&&&\ddots&\\&&&&&i_D&&\\&&&&&&&\\&&&&&&&\\&\end{bmatrix}\\ &=\frac{1}{2}\\ \end{aligned}
$$iD t c- - -

(4(e)

图15.11(a) 采用n沟道增强模式驱动器和n沟道耗尽模式负载的MOSFET反相器级；(b) 假设V'o= 5 V、VTD = 1 V、VTL = -1 V、KD = 50 p,A/V2、KL = 250 pA/V2时的静态转移特性；(c) 负载的电流特性；(d和e) 分别在VBSL = 0和V B S L. 0 (= VOUT)时，在最陡部分附近构建转移特性的图解说明。

由于两个MOSFET的有限输出电导以及衬底效应对负载MOSFET的影响。这也许最容易通过图解看出。在简单模型中，我们假设负载和驱动器器件的输出特性在饱和时是平坦的，如图15.11d所示。如果确实如此，将存在一个vm值，使得负载线和驱动器特性在相当大的VOUT范围内重叠。然而，非零输出电导的效应是在这些特性中引入轻微斜率，如图15.11e所示，因此它们仍能相交，但永远不会重叠。对于负载器件，随着VOUT变化而变化的衬底偏置导致负载线出现明显的斜率，如图1 5. 1 1 ~和e中的虚线负载线所示。因此，输出特性在区域111中将不是垂直的，而是具有有限斜率，如图15.1 lb中标记为V B S L # 0的虚线曲线所示。因此，虚线i

$$
\begin{aligned}&\begin{bmatrix}\\ &0&1&1&1&1&1\\&0&1&2&3&4&5&\nu_{OUT}(V)\\&&&&(c)&&&\\&&&&&&\ddots&\\&&&&&i_D&&\\&&&&&&&\\&&&&&&&\\&\end{bmatrix}\\ &=\frac{1}{2}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0530_f2.png)

图15.17b和c展示了在负载上考虑非零衬底偏置vgs（=VOUT）的影响。我们可以使用小信号模型来评估该斜率；事实上，我们在第11.4.1b节中已经这样做了，尽管当时并未从这一角度思考。在第11章中，我们考虑了同一电路在该转移特性的区域I1和I11中各点偏置时的增量增益。回顾该讨论可知，区域I11中的增量增益（即斜率）为-grnD/(goL -k go0 -k grnbL)，或者近似为-grnD/gmbL，因为goL和go0应当非常小。这又可以写为-KA/*/TK;/~，以这种形式我们可以对其进行估算。在图15.11b的示例中，我们有(KD/KL)I/~大致为0.4，因此如果我们假设rj为例如0.1，我们求得斜率为4。这远小于无穷大，如果我们想要对此进行更精确的建模，显然必须修正我们的大信号模型以考虑VT对VBS的依赖性。

反相器级。就我们目前的目的而言，无需这样做，但重要的是你要意识到我们简单的模型存在局限性。总的来说，当任何模型预测某事物要么为零要么为无穷大时，你都应当持怀疑态度。从这一讨论中得出的另一个同样重要的教训是，增量模型和大信号模型必须一致，并且必须给出相同的结果。如果一个模型预测了另一个模型没有预测到的东西，而相关效应已包含在前者中而未包含在后者中，那是可以的，但你要认识到并理解，如果预测不同而你无法找出原因，那么就有问题。就耗尽型负载而言，在集成电路中实现这种配置要求我们能够在同一芯片上制造两种类型的 MOSFET。由于早期 n 沟道 MOSFET 的问题在于其阈值难以控制且往往为负（即它们是耗尽型的），因此开发

$$
i_{D}=0

\begin{aligned}&0\leq(V_{IN}-V_{TN})\leq V_{OUT}\\&(\nu_{IN}-V_{DD}-V_{TP})\leq(\nu_{C}\\&\quad K_{N}\\ \end{aligned}
$$更高的增益并且本质上更快。因此，既然需要离子注入才能使 n 沟道逻辑工作，那么将一些器件注入以使其阈值变为正、而让其他器件保持负阈值，几乎没有额外的工艺成本。由于先前的技术使用 p 沟道 MOSFET，这种“新的”n 沟道、耗尽模式负载、硅栅 MOSFET 逻辑技术被简称为 n-MOS。n-MOS 的巨大优势在于在相当功率下提高了速度，这既因为使用了 n 沟道 MOSFET，也因为负载电流在 VOUT 非常接近 VHI（= V’o）之前一直保持很高，如图 15.11~ 所示。因此，在大部分开态到关态的瞬态过程中，d v o u ~ / d t 保持很大。有了这种负载，我们终于做得比使用简单 albeit 大的电阻器所能做到的更好。在下一小节中，我们将看到如何做得更好。15.2.4 互补负载：CMOS

一种在速度和功率方面改进耗尽模式负载的方法，而这两者是性能

$$
i_{D}=0
$$

> 原图：![公式](assets/formula/p0532_f1.png)

$$
\begin{aligned}&0\leq(V_{IN}-V_{TN})\leq V_{OUT}\\&(\nu_{IN}-V_{DD}-V_{TP})\leq(\nu_{C}\\&\quad K_{N}\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0532_f2.png)

我们倾向于关注的因素，因为它们随负载不同而不同，是在导通到关断的开关瞬态期间将负载电流增大到其“导通”值 ION 以上。这起初听起来有点棘手，但如果使用 p 沟道增强型 MOSFET 作为负载，并将其栅极连接到驱动器的栅极，从而也连接到 V I N，就会变得非常容易，如图 15.12~ 所示。现在当 vm 为 VHI 且我们一直称为驱动器的器件“导通”时，负载 MOSFET 关断，因此 ION 为零。于是 PON 为零，并且由于 POW 也为零，功率仅在该反相器开关期间耗散。在导通-关断开关周期中，驱动器被关断，但负载被导通，其负载特性看起来与耗尽型负载的特性完全相同。通过调整器件尺寸使 KL = KD 且 VTL = -VTD，可以使导通到关断和关断到导通这两个开关瞬态变得同样快。区分驱动器和负

在这种对称情况下的器件。静态转移特性现在有五个区域；因此推导它很繁琐，但仍然非常直接。为完整起见，我们将在此列举这众多区域，但特别提请注意区域 I11 和 V（我们将在下文稍后讨论这两个区域）：区域 I：( V I N - V ~ N )5 0 5 VOUT[Qn 截止](vm - VDD - VTP) 5 (VOW - VDD) 5 0[ Q, 线性] i D = 0(1 5.2 1 a)VOUT = VDD(15.21b)区域 II：(vm - VTN) 5 VOUT[ Q n 饱和]0 I(vm - VDD - V T ~ )[ Q, 线性]5 (VOUT - VDD) I 0$$
\frac{\rho}{\rho}
$$7 +vDD$$
\stackrel{\rightharpoonup}{\rightharpoonup0}
$$- 0 - 0

(4 图 15.12(a) 带 n 沟道增强型驱动器和 p 沟道增强型负载的 MOSFET 反相器级（这种带互补 MOSFET 对的反相器称为 CMOS）；(b) 假设 Voo = 5 V、VTN = 1 V、VTP = -1 V 和 KN = Kp = 50 pA/V2 时的静态转移特性。(c) 针对两个 VIN 值，通过 Q p 提供给下一级的电流作为 VOUT 的函数，

$$
\frac{\rho}{\rho}
$$

> 原图：![公式](assets/formula/p0533_f1.png)

$$
\stackrel{\rightharpoonup}{\rightharpoonup0}
$$

> 原图：![公式](assets/formula/p0533_f2.png)

数字构建模块电路 523

vom：VIN 的二次函数；开口向下(15.22b)$$
i_{D}=\frac{K_{N}}{2}(\nu_{IN}-V_{TN})^{2}=\frac{K_{P}}{2}(\nu_{IN}-V_{DD}-V_{TP})^{2}
$$i D = K N 2 IN -V TN 2 = K P 2 IN -V DD -V TP 2

(vm - VTN) 5 VOUT[en$$
i_{D}=\frac{K_{N}}{2}(\nu_{IN}-V_{TN})^{2}=\frac{K_{P}}{2}(\nu_{IN}-V_{DD}-V_{TP})^{2}
$$i D = K N 2 IN -V TN 2 = K P 2 IN -V DD -V TP 2

区域 III：饱和]0 I$$
i_{D}=\frac{K_{N}}{2}(\nu_{IN}-V_{TN})^{2}=\frac{K_{P}}{2}(\nu_{IN}-V_{DD}-V_{TP})^{2}
$$i D = K N 2 IN -V TN 2 = K P 2 IN -V DD -V TP 2$$
(=V_{DD}/2if V_{TP}=-V_{TN}and K_p=K_N)
$$=V DD /2若 V TP =-V TN 且 K p=K N$$
\begin{aligned}&\left\{\begin{aligned}\\ &i_{D}=0\\&v_{OUT}=0\\&\cdots\cdots\cdots\cdots\\ &\end{aligned}\right.\\ \end{aligned}
$$(VOUT - VDD) 5 (VIN - V'D - VTP) 5 0[Q，饱和]- v T N ) ~ = VU‘' - VDD - VTP)*KN KP( 15.23a)i D = +vIN(15.23b)( = vDD/2 若 VTP = -VTN 且 K, = K N )VOUT：介于 (vm - VTN) 与 (VIN - VTP) 之间的任意值 (15.23~)区域 IV 0 5 VOUT(VIN - VTN) [en 线性](VOUT - VDD) 5 (vw - V'D - VTP) 5 0 [Q，饱和](15.24a)VOUT：vm 的二次函数；开口向上(1 5.24b)区域 V 0 5 VOW 5 (vm - VTN) [en 线性](VOUT - VDD) 5 0 5 (vm - VDD - VTP)CQp 截止l i D = 0( 15.25 a)vow = 0(15.25b)图 15.12b 示出了 VDD = 5 V、VTN = 1 V、VTP = - 1 V 且 KN = Kp = 50 pA/V2 的 CMOS 栅极的转移特性。对于该栅极，VLO 为 0 V，VHI 为 5 V，VTR 为 2.5 V，且曲线非常陡峭，你将认识到这些特性（基于我们在 15.1.3 节中的讨论）对于良好的噪声容限极具吸引力。然而请注意，要实现如此对称的转移特性，需要我们使 KN 与 K p 相等，并且阈值电压具有相同的幅

$$
i_{D}=\frac{K_{N}}{2}(\nu_{IN}-V_{TN})^{2}=\frac{K_{P}}{2}(\nu_{IN}-V_{DD}-V_{TP})^{2}
$$

> 原图：![公式](assets/formula/p0534_f1.png)

$$
(=V_{DD}/2if V_{TP}=-V_{TN}and K_p=K_N)
$$

> 原图：![公式](assets/formula/p0534_f2.png)

$$
\begin{aligned}&\left\{\begin{aligned}\\ &i_{D}=0\\&v_{OUT}=0\\&\cdots\cdots\cdots\cdots\\ &\end{aligned}\right.\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0534_f3.png)

度，V 区之所以令人关注，是因为在那里以及在 I 区，其中一个 MOSFET 处于截止状态，因此当 Vm 增大到 VDD 时，V'O 一直降到零。也就是说，电压在整个可用范围内摆动。I11 区之所以令人关注，是因为简单大模型预测它将是垂直的。然而，正如耗尽型负载的情况一样，我们知道由于任何真实 MOSFET 都具有有限的输出电导，它并非真正垂直。（在此反相器中没有衬底效应，因为我们可以将两个衬底分别短接到各自的源极。）对该反相器在 I11 区偏置点进行小信号分析，得到电压增益为 -2g,/(g,N + gap)。这也是该区域转移特性的斜率，尽管它不是~

MICROELECTRONIC DEVlCES AND CIRCUITS

无穷大，但显然确实非常大，这与我们发现耗尽型负载反相器的情况不同。秘诀在于能够保持衬底偏置 YBS 不随 VOUT 变化；在该族中，两个器件上它都为零。要在此反相器族中制作多输入门，我们必须同时添加驱动器和负载器件。例如，要制作一个 n 输入 NOR 门，我们将 n 个 n 沟道 MOSFET 并联，如图 15.4d 所示，并将 n 个 p 沟道 MOSFET 串联。要制作 NAND 门，n-MOSFET 串联，p-MOSFET 并联。在所有情况下，n 沟道和 p 沟道器件的栅极对每个输入成对连接。该反相器族称为 CMOS，即互补 MOS；术语互补来源于同时使用了 n 沟道和 p 沟道增强型器件。在同一硅衬底上同时制作 n 沟道和 p 沟道 MOSFET（图 11.17 给出了一个示例，工艺在附录 G 中讨论）需要多得多的额外工艺

但在许多情况下是非常值得付出努力的。主要原因是 CMOS 中静态功率为零，功率仅在开关过程中耗散。参考式 (15.6)，我们发现对于 CMOS，有 pave = f CLOCKECYCLE = f CLOCKCLV2D(15.26)其中为得到最后一个表达式，我们假设输出节点上存储的电荷可以建模为理想线性电容器 CL。因此功率-延迟乘积就是 CLV’D，这一结果清楚地显示了降低电源电压的优势。CMOS 与 n-MOS 一样，是一种潜在非常快速的技术；两者都已用于非常快速的 MOS 逻辑电路。然而与此同时，CMOS 电路中静态功率耗散可忽略这一事实，也使其应用于许多相对较慢的电路中。许多不需要极快速度的器件，例如简单的袖珍计算器和手表，因其低功率需求而使用 CMOS。15.3 双极反相器 双极结型晶体管是区

与 MOSFET 截然不同，而这些差异正如我们将看到的，导致了对反相器设计挑战的不同解决方案。一方面，BJT 的工作电流水平高于 MOSFET，这使得设计出速度远超 MOSFET 所达到水平的双极反相器系列成为可能。然而与此同时，BJT 不像 MOSFET 那样具有无穷大的输入电阻，其工作过程可能涉及大量电荷存储。这些“问题”往往使 BJT 反相器设计复杂化，并导致比使用 MOSFET 时相对更复杂的反相器电路。因此，双极逻辑往往应用于高速至关重要的场合，并且值得为此付出使用 BJT 所必须承担的复杂性和功耗代价。它还被越来越多地与 MOSFET 结合使用，采用众多 BiMOS 工艺中的一种，将 MOS 和双极器件集成在同一集成电路芯片上。在这些电路中，每个器件

![公式 P +vcc +](assets/formula/p0536_f1.png)

数字构建模块电路 525 可用于其功能最佳之处：MOSFET 用于大部分计算和存储器，而双极型则用于提供与片外世界接口所需的大电流。在以下小节中，我们将首次考察双极型晶体管反相器设计。我们从围绕电阻和单个晶体管开关构建的简单双极型反相器开始。在分析该电路并考虑其局限性之后，我们研究其向更高性能的晶体管-晶体管逻辑 TTL 的演进。最后，我们简要介绍更先进的双极型逻辑家族。15.3.1 简单双极型反相器 你能想象的最简单双极型反相器是一个用作开关的单个 BJT 和一个电阻负载，如图 15.13~ 所示的电路。该电路类似于图 15.8 中所示的带电阻负载的 MOSFET 反相器。然而，稍加思考该电路就会发现，它将汲取过量的电

它从前一级汲取电流。也就是说，当输入为高电平时，几乎没有限制电流的因素。这种负载显然也影响“高”电压电平，将其限制在约 0.6 V 的量级。尽管可以使用这种反相器执行逻辑运算，但电压摆幅和噪声容限非常低，并且随着扇出增加而变得更差。此外，功率需求过大，该电路根本不具吸引力。我们立即看出，BJT 的低输入电阻需要更复杂的响应。为限制输入电流，一个简单的“修正”是在基极串联一个电阻，如图 15.13b 所示。该电路现在的功耗要小得多{: P +vcc I + 图 15.13 简单双极反相器：(a) 用作开关并带电阻负载的单个 BJT；(b) 同一电路在基极电路中加入电阻，以限制对前一级的负载并增大输出电压摆幅。（后一电路是基

sic 用于电阻-晶体管逻辑（RTL）的构建单元。）$$
\sum\limits_{i}^{i}
$$i i$$
\frac{\frac{\left\lfloor\frac{\gamma}{\gamma}\right\rfloor}{\left\lfloor\frac{\gamma}{\gamma}\right\rfloor}+0.6V}{\frac{\gamma}{\gamma}-0.6V}=\frac{\frac{\left\lfloor\frac{\gamma}{\gamma}\right\rfloor}{\left\lfloor\frac{\gamma}{\gamma}\right\rfloor}+0.6V}{\frac{\gamma}{\gamma}-0.6V}
$$+0.6V -0.6V = +0.6V -0.6V

hungry 并具有合理的高、低电压电平。为计算传输特性，我们需要考虑来自后级的负载，因为它确实通过负载抽取电流，这与 MOSFET 反相器中的情形不同。因此，我们希望针对如图 15.140 中所建模的电路计算 VOW 与 VJN 的关系，其中我们使用了简化的分段线性转折点模型而非完整的 Ebers-Moll 模型。请注意，我们已假设输出扇出到 n 个相似的级，因此输出端看到的有效电阻为 RB / n。图 1 5. 1 4 ~中各二极管的转折点定义了传输特性中的区域，我们可以在每个区域中写出关联 VOUT 与 VIN 的表达式。例如，当 VIN 小于 0.6 V 时，晶体管截止，VOUT 恒定且等于 [0.6 + (VCC - O.~)RB/(RB + nRc)]。当 VIN 大于 0.6 V 时，i~ 为 ( v p ~ - 0. 6 ) / R ~。VOUT 的值则由[RBVCC + 0.6 Rc(PF + n) - 给出

$$
\sum\limits_{i}^{i}
$$

> 原图：![公式](assets/formula/p0537_f1.png)

$$
\frac{\frac{\left\lfloor\frac{\gamma}{\gamma}\right\rfloor}{\left\lfloor\frac{\gamma}{\gamma}\right\rfloor}+0.6V}{\frac{\gamma}{\gamma}-0.6V}=\frac{\frac{\left\lfloor\frac{\gamma}{\gamma}\right\rfloor}{\left\lfloor\frac{\gamma}{\gamma}\right\rfloor}+0.6V}{\frac{\gamma}{\gamma}-0.6V}
$$

> 原图：![公式](assets/formula/p0537_f2.png)

PFRCI.'IN]/(RB + nRc)，只要它大于 0.6 V。当 VOW 降到 0.6 V 以下时，后续各级中的晶体管关断，VOUT 变为 [VCC - PF(VIN - 0.6)Rc/R~]，并继续下降直至达到 0.2 V，此时它保持该值不变。当然，在该区域内晶体管处于饱和。这些转移特性在图 15.14b 中针对一个反相器绘出，其中 VCC = 5 V、RB = 10 kΩ、Rc = 1 kΩ、BF = 50，且扇出为 1 和 4。这种简单的电阻-晶体管逻辑(RTL)反相器级存在局限性，促使设计人员寻找替代方案。首先，它使用大阻值电阻，这 0.4 V 5<4.6<3.15 3 + 2 VIN 1 I+ I+ 0.6 7 0.6 V 0.2 y 0.6 V I I I)0 1 2 3 4 5(a) 图 15.13b 的电阻-晶体管逻辑电路，采用 Ebers-Moll 模型的断点二极管近似建模；(b) 用该模型计算得到的静态转移特性，Voo = 5 V、RB = 10 kΩ、Rc = 1 kΩ、PF = 50（特性

特性是针对扇出为1和4的情况给出的）。

数字构建模块电路 527

在集成电路中始终是一个关注点。其次，它对后级的扇出和扇入敏感（尽管此处我们未考察扇入）。* 最后，该电路因晶体管被驱动进入饱和而变慢。要关断晶体管，这些过剩电荷必须通过 R g 移除，而与该路径相关的 RC 时间常数可能很大。这个问题的一种解决方案是用其他元件，特别是二极管和晶体管，来替代基极中的限流电阻（即 RB 电阻）。我们接下来将考虑这种做法。15.3.2 晶体管-晶体管逻辑：TTL

图 1 5. 1 3 所示的非常简单的双极反相器的主要问题在于，它从前一级汲取大电流并将输出电压钳位在低值。添加基极电阻可解决这些问题，但正如我们刚刚看到的，这并非完全令人满意的解决方案。另一种方法是从

主电源以及级内部，然后利用输入在 VIN 为高电平时将其送入基极，或在 VIN 为低电平时将其分流到地。这一概念如图 15.15a 所示。然而，这种想法的一个问题是，它仍然把输入限制在非常低的上限（即约 0.6 V），因为输入仍未与开关晶体管的基极缓冲隔离。提供所需缓冲的一种方法是在输入端使用一个二极管，如图 15.15b 所示。现在当输入为“高”时，输入二极管反向偏置，前一级没有负载。当输入为低时，电流源不再被分流到地，而是被输入二极管的正向压降箝位在地之上 0.6 V。然而，这还不足以使晶体管关断，因此必须在开关晶体管基极上串联第二个二极管，以确保开关晶体管确实不会导通。实际上，我们不需要走到

在这一级中使用真正的电流源会有麻烦，但可以更容易地使用电阻，如图15.15~所示。这种反相器构成了所谓的二极管-晶体管逻辑（DTL）的基础，并广泛用于分立元件逻辑。图15.15~中的DTL反相器的问题出现在我们试图关断开关晶体管、使其脱离饱和进入截止时。为此，必须移除器件基极和集电极区域中的多余电荷，而在此电路中，这些电荷无法从基极抽出，因为连接到基极节点的二极管阻挡了电流从基极流出。解决方案是将图15.15~中所示的反并联二极管替换为如图15.15d所示的npn晶体管。当输入为高电平时，电路的行为与之前大致相同。它现在确实会给前级带来一点负载*这一说法假设多输入门是通过添加更多输入电阻连接

并联在单个开关晶体管基极上，而不是像图15.4那样通过增加额外的开关晶体管来实现。$$
\frac{p+V_{C C}}{1}
$$p+V C C 1$$
\rightharpoonup0}\\ {+
$$0 +$$
\begin{array}{r l}{\lefteqn{\bigcirc\circ\Gamma}}\\ {\lefteqn{\leftharpoondown}}\\ {\leftharpoondown}\end{array}\quad\begin{array}{r l}&{{}\quad+}&{{}\quad\uparrow\quad\downarrow\quad\downarrow\quad\uparrow}\\ &{\underbrace{\nu_{\tt I N}}}&{{}\quad\uparrow\quad\downarrow\quad\downarrow}\\ &{\bigcirc}&{{}\quad\downarrow\quad\downarrow}\end{array}\quad\xrightarrow[\begin{array}{r l}\end{array}]{}
$$阵列 r l 阵列 阵列 r l + I N 阵列 阵列 r l 阵列

0 + VIN I RC 0 + VOUT - - VIN p+ "cc' I -$$
2^{+V_{C C}}
$$2 +V C C

p+ vcc$$
\frac{\cos\alpha}{-0}
$$-0

- VIN 0 I - 0

图15.15(a) 带有集成电流源的简单双极反相器，用于减小输入负载，但输入端隔离或缓冲不足，无法实现大的电压电平摆幅；(b) 在(a)电路基础上增加二极管，将输入端与基极-发射极结隔离，从而实现所期望的减小负载，并允许更大的输入电压摆幅；(c) 将(b)电路中的电流源替换为电阻后的电路；(d) 将(c)电路中的背靠背二极管替换为晶体管后的电路。

$$
\frac{p+V_{C C}}{1}
$$

> 原图：![公式](assets/formula/p0539_f1.png)

$$
\rightharpoonup0}\\ {+
$$

> 原图：![公式](assets/formula/p0539_f2.png)

$$
\begin{array}{r l}{\lefteqn{\bigcirc\circ\Gamma}}\\ {\lefteqn{\leftharpoondown}}\\ {\leftharpoondown}\end{array}\quad\begin{array}{r l}&{{}\quad+}&{{}\quad\uparrow\quad\downarrow\quad\downarrow\quad\uparrow}\\ &{\underbrace{\nu_{\tt I N}}}&{{}\quad\uparrow\quad\downarrow\quad\downarrow}\\ &{\bigcirc}&{{}\quad\downarrow\quad\downarrow}\end{array}\quad\xrightarrow[\begin{array}{r l}\end{array}]{}
$$

> 原图：![公式](assets/formula/p0539_f3.png)

$$
2^{+V_{C C}}
$$

> 原图：![公式](assets/formula/p0539_f4.png)

$$
\frac{\cos\alpha}{-0}
$$

> 原图：![公式](assets/formula/p0539_f5.png)

数字构建模块电路 529

因为晶体管 QB 处于其反向有源区，且 PR 不为零，但这是一个小效应。真正的变化发生在开关周期期间，此时 vm 突然变低。QB 随后在其正向有源区工作，并实际上从 Q D 的基极抽取电流；这导致开-关切换时间大大缩短。图 15.15d 中所示的反相器概念是晶体管-晶体管逻辑（TIL）的基础。多年来，人们在这种基本结构上开发了许多改进和调整，实际上有许多针对特定应用优化的 TTL 类型：低功耗/低速、高功耗/高速等。我们将把注意力集中在图 15.16~ 所示的两输入 TTL 门极上。为了帮助你理解这个电路，图 15.16b 中展示了一个类似的 DTL 门极。首先看 DTL 电路，并将其与图 15.15c 中的 DTL 反相器进行比较，我们看到在 QD 的基极端子中串联添加了一个额外的二极管 t

为了提高低输入时的噪声容限；也就是说，现在 QD 在输入超过 1.2 V 而不是 0.6 V 时才会开始导通。回到图 1 5. 1 6 中的 TTL 门电路，我们看到图 15.16b 中添加的二极管在 TTL 门电路中变成了与 Qs 构成达林顿连接的另一个晶体管 Qo。这个额外的晶体管有助于缓冲输入并提高噪声容限。它确实会阻止 QB 从 Q s 的基极抽出存储电荷（QB 现在从 Q D 抽出电荷），但电阻 RE 可以足够小，使得 Qs 在开-关切换周期内能够通过它快速向地放电。这个 TTL 门电路的另一个新特点是输出电路中使用了晶体管 Q L。这种输出组合 QL 和 Qs 称为“图腾柱”连接；它的功能类似于推挽输出级（见第 13.2.5 节），并且类似于在 n-MOS 中使用耗尽型负载或在 CMOS 中使用 p 沟道负载。当输出从低电平切换到高电平时，电流

对输出节点充电（即主要是后级的输入电容）所需的电流通过 Q L 提供，而不是像以前那样通过 RC 提供。QL 提供一个更大的恒定电流，例如很像 n-MOS 中的耗尽模式，这缩短了开-关切换时间。当输出从高电平切换到低电平时，负载通过 Q s 放电。最后，注意图 15.16~1 中的电路是一个双输入门，而不是简单的反相器。有趣的是，多个输入是通过向 Q B 添加发射极来实现的。将任一发射极拉低都会使 QB 导通并导致高输出；因此从逻辑上讲这是一个 NAND 门。在结构上，添加另一个发射极只需扩大基极区的面积并将添加的发射极置于其中。它不涉及额外的工艺。我们在不增加额外工艺的情况下还能做的另一件事是向电路中添加二极管，以防止门中的晶体管进入饱和。这一改变具有

$$
q+V_{C C}

q+V_{C C}

q+V_{C C}

\frac{1}{1}\sum\limits_{a_{1}}\frac{1}{a_{2}}\sum\limits_{b_{1}}\frac{1}{1}\sum\limits_{c_{2}}\frac{1}{c_{2}}

\frac{9+V_{C C}}{}

\frac{9+V_{C C}}{}

-0}\\ {+

\frac{9+V_{C C}}{}

-0}\\ {+

-0}\\ {+

\frac{\frac{1}{\frac{2}{3}}}{(b)}
$$1 2 3 b

$$
q+V_{C C}
$$

> 原图：![公式](assets/formula/p0541_f1.png)

$$
\frac{1}{1}\sum\limits_{a_{1}}\frac{1}{a_{2}}\sum\limits_{b_{1}}\frac{1}{1}\sum\limits_{c_{2}}\frac{1}{c_{2}}
$$

> 原图：![公式](assets/formula/p0541_f2.png)

$$
\frac{9+V_{C C}}{}
$$

> 原图：![公式](assets/formula/p0541_f3.png)

$$
-0}\\ {+
$$

> 原图：![公式](assets/formula/p0541_f4.png)

$$
\frac{\frac{1}{\frac{2}{3}}}{(b)}
$$

> 原图：![公式](assets/formula/p0541_f5.png)

$$
\frac{\frac{1}{\frac{2}{3}}}{(b)}
$$1 2 3 b

0 I 0 I 6 - - (b)图15.16(a) 具有第二级输入缓冲和图腾柱输出级的两输入TTL NAND/AND门；(b) 类似的DTL级，用以说明输入端附加二极管压降在提高开启电压和触发电压方面的作用。与基极-集电极结。当该结反向偏置时，如在正向有源区或截止区那样，反向偏置的钳位二极管对门的操作没有影响。然而，当基极-集电极结正向偏置时，钳位二极管导通并将电流从晶体管结分流走。流过基极-集电极结的电流极少（如果有的话），并且晶体管中没有多余电荷存储。如果钳位二极管在给定电流水平下的多余电荷存储远小于晶体管，我们就获得了巨大的速度优势。

数字积木式电路 531

幸运的是，制造满足我们为钳位二极管设定的两个标准（即低开启电压和小电荷存储）的二极管非常容易，只需在轻掺杂集电极区上制作金属接触即可。回顾我们在第6.4节中关于n型和p型硅接触的讨论，我们说过必须在接触附近的n区进行重掺杂才能获得良好的欧姆接触。如果不这样做，我们得到的接触具有非线性电流-电压特性，而如果n区是轻掺杂的，如典型集电极中那样，该特性实际上就是一个非常好的二极管的特性。此外，该二极管具有相对较低的开启电压，并且当它正向偏置时，所有电流都由从半导体流向金属的载流子组成（即注入半导体的少数载流子可忽略不计）。这种二极管称为肖特基二极管，是一种理想的钳位器，并且易于实现。该概念

$$
\frac{\frac{1}{\frac{2}{3}}}{(b)}
$$

> 原图：![公式](assets/formula/p0541_f5.png)

肖特基钳位及其实现如图 E.6 所示，见附录 E。（附录 E 详细讨论了金属-半导体二极管；理解肖特基钳位和图 E.6 并不需要阅读该附录，但你可能会觉得它很有趣。）随着肖特基钳位和不饱和 TTL 电路的引入，在一些设计中，对于更复杂门电路的部分电路，甚至已经可以重新采用二极管-晶体管逻辑。你应当记得，我们支持 TTL 优于 DTL 的主要论据是，在 DTL 中我们无法从饱和开关晶体管的基极抽出电荷。由于不再需要这样做，DTL 的这一缺点也随之消失。15.3.3 发射极耦合逻辑：ECL 另一种非常成功地利用双极晶体管实现二进制逻辑的方法，是以发射极耦合对的传输特性为基础。这一特性我们在第 12.2.1 节中计算过，并在图 12.4 中给出，它确实具有正确的形状，并且实际上非常

尖锐，其宽度仅为几 k T / q。更重要的是，正如我们将看到的，可以设计基于发射极耦合对的逻辑反相器，其中晶体管不饱和，因此速度非常快。此外，我们可以从同一个门获得输出及其反相。这种逻辑类型称为发射极耦合逻辑，或 ECL。一个说明性的 ECL 反相器如图 15.17 所示。输入施加到发射极耦合对中的一个晶体管 Q 1，参考电压 VREF 施加到另一个晶体管 Q2 的基极。VREF 通常选择为 VLO 和 VHI 之间的中间值；即，(1 5.27)L 输出通过发射极跟随器 Q3 取自 Ql 的集电极（如果需要反相输出）或 Q 2（如果需要非反相输出）。为了理解该反相器的操作和设计，首先考虑将 VLO 施加到输入，在这种情况下 Q1 应截止，Q2 应导通。$$
\left[\begin{array}{l}{+V_{C C}}\end{array}\right]
$$array l +V C C array

$$
\left[\begin{array}{l}{+V_{C C}}\end{array}\right]
$$

> 原图：![公式](assets/formula/p0543_f1.png)

p +vcc$$
6\begin{array}{c|c}\xi&\cdot&\cdot\\4&\overbrace{\cdots}^{}V_{CC}=5\ V_{0}\\3&\underbrace{\cdots}_{|}\\\end{array}
$$6 阵列 c|c 4 V CC =5 V 0 3 | 阵列$$
\begin{aligned}&\Delta\mathrm{H}_{\mathrm{S}}=\Delta\mathrm{H}_{\mathrm{S}}\mathrm{~S}_{\mathrm{C}}-V_{\mathrm{H}},\quad\\ &\quad V_{\mathrm{H}\mathrm{I}}=\quad V_{\mathrm{C}C}-0.6\\ &\quad\ldots\\ \end{aligned}

\frac{R_{2}}{R_{2}}=\frac{(V_{CC}-V_{LO}-0.6)}{(V_{BE}-0.6)}
$$R 2 R 2 = V CC -V LO -0.6 V BE -0.6

对齐 1000,0 组 0.41 R 2 R 3 = 2 V H -V L0 V H +V L0 -1.2 2 = 1000-1.41 对齐$$
\begin{aligned}&time that\\&\quad V_{LO}+0.6=V_{CC}-\frac{R_1}{R_3}\left(V_{HI}-0.6\right)\\&\quad d learning terms,this becomes\\&\quad\frac{R_1}{R_3}=\frac{\left(V_{HI}-V_{LO}\right)}{\left(V_{HI}-0.6\right)}\end{aligned}
$$

![公式 5 - - ----------- v,-=5v ------------ 3 -](assets/formula/p0543_f2.png)

$$
\begin{aligned}&\Delta\mathrm{H}_{\mathrm{S}}=\Delta\mathrm{H}_{\mathrm{S}}\mathrm{~S}_{\mathrm{C}}-V_{\mathrm{H}},\quad\\ &\quad V_{\mathrm{H}\mathrm{I}}=\quad V_{\mathrm{C}C}-0.6\\ &\quad\ldots\\ \end{aligned}
$$

> 原图：![公式](assets/formula/p0543_f3.png)

$$
\frac{R_{2}}{R_{2}}=\frac{(V_{CC}-V_{LO}-0.6)}{(V_{BE}-0.6)}
$$

> 原图：![公式](assets/formula/p0543_f4.png)

![公式 - _ R2 - 2(Vi-YLo) (Vm + VLO - 1.2)](assets/formula/p0543_f5.png)

$$
\begin{aligned}&time that\\&\quad V_{LO}+0.6=V_{CC}-\frac{R_1}{R_3}\left(V_{HI}-0.6\right)\\&\quad d learning terms,this becomes\\&\quad\frac{R_1}{R_3}=\frac{\left(V_{HI}-V_{LO}\right)}{\left(V_{HI}-0.6\right)}\end{aligned}
$$

> 原图：![公式](assets/formula/p0543_f6.png)

5 - 4.4 - — v,-=5v 4 — 3.6 I 3 - I I 2.4 1.6 图15.17(a) 基本发射极耦合逻辑反相器（向Q2的基极提供参考电压V~F的电路未示出）；(b) 该反相器在VCC为3 V和5 V、逻辑摆幅为0.8 V时的转移特性。假设情况确实如此，我们看到节点1处于VCC，且VOUT为Vcc - 0.6 V。该输出电压必为VHI，因此有VHI = Vcc - 0.6(15.28)我们还可以求出节点2上电压的表达式，该电压必为VLO + 0.6 V。流过R3的电流（记作i 3）为(VREF - O.6)/R3，因此节点2上的电压也为VCC - R2(VwF - O.6)/R3。令这两个表达式相等，便得到R2/R3之比的表达式，即 - _ - (Vcc - VLO - 0.6)R2(15.29a)R3(VREF - 0.6)利用式(15.27)和(15.28)，该式也可写为 - _'R2 - 2(Vi-YLo)R3(Vm + VLO - 1.2)(1 5.29b)接下来考虑将VHI施加到输入端，这应使Ql导通、Q2截止。

当 Q1 导通时，节点 1 上的电压应为 VLO + 0.6。我们也可以将该节点上的电压写为 VCC - R1i3，其中 i3 不是 (VHI - 0.6)/R3。结合这些表达式，我们得到 VLO + 0.6 = Vcc - - R1 - 0.6)(V'(15.30a)R3 利用式(15.28)并重新整理各项，这变为 R1 - (Vi - VLO)- _(15.30b)R3( V i -0.6)

数字积木式电路 533$$
(V_{\mathrm{H I}}-V_{\mathrm{L O}}
$$为了完成设计方程的汇编，我们最后指出，电压摆幅(V'- VLO)受到约束。例如，当 VIN 为 VHI 且 Q1 导通时，我们不希望 Q1 饱和，因此节点 1 上的电压（此时为 VLO + 0.6 V）必须不低于 VHI - 0.4 V。因此我们必须有 VHI - (VLO + 0.6) 5 0.4(15.3 1 a)这告诉我们(V, - V,)5 1.0(15.3 1 b)类似地，我们假设当 VIN 为 VLO 时 Q1 截止，当 VIN 为 VH 时 Q2 截止。如果我们假设当 Q1 和 Q2 的发射极-基极电压小于 0.4 V 时它们将截止，我们发现 VREF 必须落在以下范围内：将此结果与式(15.27)结合，我们得到电压摆幅的下界，即(VHI - VJO) 5 0.4(1 5.33)将此结果与式(15.31b)结合，我们发现(VHI - VLO)受如下约束： 0.4 I(VHI - V j ) I(1 5.34)1.0 选择高端的摆幅是合理的，典型值为 0.8 V。一旦我们做出这一选择并确定

$$
(V_{\mathrm{H I}}-V_{\mathrm{L O}}
$$

> 原图：![公式](assets/formula/p0544_f1.png)

对于电源电压 VCC，我们可以使用式(15.28)至(15.30)来计算电阻值并确定各电压。例题。假设 VCC = 5 V 且 VHI - VLO = 0.8 V，则 V、VLO 和 VEF 分别为多少，R1、R2 和 R3 应取何值？若 VCC = 3 V，这些值将如何变化？讨论。计算各电压，得到 VLO = 3.6 V，VHI = 4.4 V，V = 4.0 V。由式(15.29b)和(15.30b)，对于电阻比我们求得~F R1/R3 = 0.21 且 R2/R3 = 0.235。因此，例如若 R3 为 1 kΩ，则 R1 必须为 210 Ω，R2 必须为 235 Ω。当 VCC = 3 V 时，我们得到 VLO = 1.6 V，Vm = 2.4 V，V = 2.0 V。电阻比现在为 R1/R3 = 0.445 且 R2/R3 = 0.57。取 R3 = 1 kΩ，我们得到 R1 = 445 Ω 且 R2 = 570 Ω。由此可以看出，我们仍可设计出在更低电源电压下给出相同电压摆幅幅度的反相器；这很重要，因为它将显著降低功耗。EC 的转移特性

我们刚刚针对上述示例对应条件分析的 L 栅极特性绘制在图 15.17b 中。图中给出了电源电压 VCC 分别为 3 V 和 5 V 时的曲线。在绘制这些草图时（它们确实只是草图），假设发射极-基极二极管在 0.4 V 的正向偏置下开始导通，并在 0.6 V 的正向电压下完全导通。ECL 中的电压摆幅比我们研究过的其他逻辑门要小得多，但转移特性也更陡峭。因此，并且由于这基本上是一种电流控制的栅极，尽管 ECL 的电压噪声容限相对较小，其噪声稳定性实际上非常好。要创建多输入 ECL 栅极，我们可以按照图 15.4d 的思路，将额外的输入晶体管与 Ql 并联。由于我们可以从单级获得反相和非反相输出，这样的栅极可以同时提供输入的 NOR 和 OR。要在 ECL 中实现 NAND 和 AND 功能，我们必须为每个输入复制整个发射极耦合对，并 co

将其输出在 Q 3 的输入端连接在一起，Q 3 随即实际上执行逻辑运算。在实际的 ECL 门中，VREF 将通过一个电阻分压器和缓冲晶体管从主电源 Vcc 获得。单个这样的参考电路可用于向单个芯片或集成电路中的若干个门提供 VREF 信号。通常，使用 -5.2V 电源为 ECL 门供电。使用负电源只是意味着图 15.17 中标记为 VCC 的端子实际上是接地的；该图中接地的端子连接到负电源。由于 ECL 在相对简单且极快的电路配置中实现了非饱和双极逻辑，它已成为主导的双极逻辑系列。它已在诸如砷化镓这样的化合物半导体以及硅中实现，并且是衡量竞争性高速技术的基准。15.4 存储单元是基本构建

块，就像反相器是半导体逻辑的基本构建块一样。存储单元本身也可以由反相器构建，如下文所述，但由于它们是如此专门且重要的元件，许多存储单元设计已被开发并针对其自身进行了优化，通常在很大程度上独立于反相器设计（独立，也就是说，除了与逻辑和存储器之间接口问题相关的问题之外）。在接下来的两个小节中，我们将首先研究直接源自反相器概念并代表所谓静态但易失性存储器的存储单元。我们还将简要研究符合非易失性静态存储单元条件的单元。最后，我们将研究动态存储单元；这些单元并非直接源自反相器设计，但当然与基于反相器的逻辑电路制造在同一芯片上，因此与

反相器并使用相同的工艺技术。

数字构建模块电路 535

通常，任何存储单元都被设计用于按行和列排列的二维单元阵列中。因此，除了单元如何存储信息之外，任何单元设计中同样重要的一部分是，该单元在阵列中被选中或识别的方式，以便向其中写入信息（即 1 或 0）或从中读出信息。目标是获得这样一种设计：施加到阵列某一行的信号与施加到阵列某一列的另一个信号将访问所选行与列交点处的单元，而不会影响阵列中的任何其他单元。我们将在稍后考察具体单元时看到如何做到这一点的示例。由于存储单元用于大型阵列中，其设计中两个显而易见的目标是：(1) 使它们尽可能小，(2) 将每个单元的功耗降至最低。在考察不同方法时，我们将希望牢记这些目标。

在以下小节中涉及存储器。15.4.1 静态存储单元 所谓静态存储器，我们指的是能够无限期保持其信息的存储器，但所谓无限期并不意味着永远；我们区分两种类型的静态存储器：易失性和非易失性。易失性存储器在电源被移除时会丢失其信息；从某种意义上说，信息会蒸发。非易失性存储器在断电时不会丢失其信息。我们将依次讨论各自的例子。a) 易失性静态存储单元。图 15.1 中两个反相器的环形连接~构成一个称为触发器的存储单元。这种环形连接，即触发器，具有两种状态：第一个反相器导通而第二个截止，或者第一个反相器截止而第二个导通。触发器将无限期地保持在它所处的任何一种状态，这就是为什么我们可以称它为静态的，除非电源被移除，这就是为什么它也是易失的。图 15.18a 中示出了一个 n-MOS 触发器的例子，以及一个 e

整个 n-MOS 静态存储单元，包括寻址 MOSFET，如图 15.18b 所示。基于我们在 15.2.3 节中的讨论，基本触发器的操作对你来说应当是显而易见的。该触发器通过附加的增强型 MOSFET 进行寻址和访问，这些 MOSFET 基本上以共栅极模式使用，以感测或“读取”触发器的状态，或者在向存储单元写入信息时，必要时实际改变触发器的状态。行选择线通常维持在低于增强型 MOSFET 阈值的电压，因此当相应的行选择线未被激活时，Q5 和 Q6 不会导通。要访问某一行，行选择线电压被升高到 VDD，使 Q5 和 Q6 导通。列读/写选择线在未激活时维持在待机电压 V m s ~，介于 VHI 和 VLO 之间。VREST 被选定，并且 Q5 和 的尺寸被设计成使其电导足够小，以至于在这种条件下使它们导通

$$
\sum_{d_{1}}^{Q_{+}+V_{DD}}q_{d_{1}}\sum_{d_{2}}^{Q_{+}}\sqrt{\frac{q_{3}}{d_{1}}\sqrt{\frac{q_{3}}{q_{1}}\frac{\frac{Q_{+}}{q_{2}}}{\frac{Q_{+}}{q_{2}}}\frac{\frac{Q_{DD}}{q_{1}}}{\frac{Q_{+}}{q_{2}}}}}
$$

$$
\sum_{d_{1}}^{Q_{+}+V_{DD}}q_{d_{1}}\sum_{d_{2}}^{Q_{+}}\sqrt{\frac{q_{3}}{d_{1}}\sqrt{\frac{q_{3}}{q_{1}}\frac{\frac{Q_{+}}{q_{2}}}{\frac{Q_{+}}{q_{2}}}\frac{\frac{Q_{DD}}{q_{1}}}{\frac{Q_{+}}{q_{2}}}}}
$$

> 原图：![公式](assets/formula/p0547_f1.png)

$$
\frac{\pi}{\pi}

\frac{\pi}{\pi}
$$ 列读/写选择反相 (a) n-MOS 触发器；(b) 一种围绕触发器构建并包含行和列读的 a-MOS 静态存储器单元。以及写访问电路。导致节点 1 升至 Vr 以上，并且闭合 126 不得导致节点 2 降至 V-, 以下。 后者不会发生，因为假设 Q2 保持截止，节点 2 显然会落在 V&T 与 VDD 之间（两者都将大于 V T e），但如果过多电流通过 Q5 流入该节点，节点 1 可能升至 VTe 以上。因此，Q5（和 Q6）的 K 因子必须小于 Ql 和 Q2 的 K 因子，且 V~不能太高。 （我们将在下文找到关于这些量的额外 T 约束。）为了读取所选行中特定单元的状态，相应的列线从 V&T 断开，并允许其呈现该单元对应节点 1 和 2 的电压。 通过感测两条线之间的电压差，我们可以确定节点 1 还是节点 2 更高，从而确定该单元中存储的是 0 还是 1。要将数据写入触发器，将其中一条列线降至地，而另一条保持在 V R ~ T。对于 th

$$
\frac{\pi}{\pi}
$$

> 原图：![公式](assets/formula/p0547_f2.png)

为了讨论起见，假设连接到 Q5 的列线接地。其意图是这将迫使节点 1 低于 VT，，使 Q 2 关断，进而使 Q 1 导通。当列线恢复到 VRE~T 时，触发器保持在被选中状态。然而，要使这一序列正常工作，Q5 的电导必须足够大，以使节点 1 上的电压降到 VTe 以下；这一要求对 Q5（以及 Q6）的 K 因子和 V ~ T 施加了另一个限制。我们不会去推导确定一组自洽的 K 因子和 VRE~T 值所需的数学，但这样做只涉及对我们的大信号 MOSFET 模型进行直接 albeit 繁琐的应用以及大量的代数运算。

数字构建模块电路 537

b) 非易失性静态存储单元。迄今为止，制造可快速写入数据的非易失性存储单元尚未被证明是可行的。也就是说，尚未能够找到一种在半导体存储单元中存储信息的方法，使得在需要时状态可以容易且快速地改变，同时在断电时也能保持其状态信息（即，一个非易失性单元）。对于非易失性单元，所取得的最佳成果是创建出其状态可以相对缓慢且费力地改变的单元，因此它们最好用于大部分情况下只被读取而很少甚至从不写入（即改变）的场合。然而事实证明，对此类以读为主的存储单元，甚至对只读存储单元（即从不改变、只被读取的单元）有着相当大的需求。此外，此类只读单元可以极其简单且非常小，因此它们可以构建成相对较大的阵列

![插图](assets/figure/p0548_g1.png)

s. 行选通 若行选为高电平，则开关闭合 列选通 列 i T I o 列 i + 1 T 行 j(e)图 15.19 静态、非易失性只读和以读为主存储单元：(a) 基本存储单元概念；(b) 其在 MOS 技术中的实现；(e) 其在双极技术中的实现。 在 (b) 和 (c) 中，左侧的器件表示存储 0，右侧的表示存储 1。非易失性存储器单元往往都基于一个相对简单的概念：在每个列线与行线交叉处放置一个晶体管开关。 其连接方式使得当行被激活时，开关要么闭合，要么保持断开，这取决于该位置是 0 还是 1，从而要么将列线连接到地，要么使其与地隔离。这一思想如图。 15.19 确保给定开关在行线被激活时不会闭合的最简单方法，是不形成控制电极与行线之间的连接，如图15.19b和图15.19c左侧所示，分别对应这种只读存储器（ROM）单元的MOSFET和双极版本。 显然，这类存储单元的信息必须在制造时写入。对于 MOSFET，已证明在某些结构中可以通过电学或光学方式改变阈值。这些器件可用于制造存储器。

这类可改变（尽管不容易）因而适用于以读为主存储器（RMM）的器件。其思路是，在如图 15.19b 所示的阵列中，连接通向每一个栅极，但其中一些器件的阈值电压被改变，使得施加到行线上的电压不足以使它们开启。低阈值器件确实开启并将相应的列线连接到地，但高阈值器件不会开启。已成功用于实现这类以读为主存储器的技术有若干种。大多数都涉及通过某种方式将电荷直接置于栅极电介质中，或置于栅电极与沟道之间的另一电极上，从而改变阈值。这样做通常涉及对器件施加非常大的电压，并瞬间击穿电介质，使电荷穿过它并进入所需位置。要擦除该存储器（即，使所有的

单元恢复到零），可以用高能紫外光照射这些单元。这种光足以在栅极绝缘体中产生空穴-电子对，使其暂时变成导体（这实际上是光电导，就像我们在 3.3 节中研究的那样），从而使存储的电荷泄漏掉。也有这种类型的存储单元技术，其中可以通过向单元施加足够高的擦除偏置来去除存储的电荷。15.4.2 动态存储单元在存储单元谱系的另一端，与静态存储单元相对的是即使持续施加电源也会失去其状态的单元。乍一看，这似乎不是一种非常有用的存储单元类型，但事实证明，这些单元可以做得如此紧凑和快速，以至于即使它们必须被反复读取和重写（我们称之为“刷新”）以避免其中存储的信息丢失，它们仍然是实用的。由于能够将单元做得小得多而获得的空间是非常

$$
\frac{n}{I_{0}}

\frac{1}{2}\frac{1}{1}
$$1 2 1 1

列 行 P 行 读-写 Q I't - C - - - 列 1 - 读写=(b)列 读 行 读 I(4 图15.20 动态随机存取存储器单元：(a) 单晶体管单元的电路原理图；(b) 截面图中所示的一种可能实现；(c) 三晶体管单元的原理图（后一种单元中的附加晶体管提供对存储电荷的放大，使得更容易感测单元的状态。）最简单的动态存储器单元由单个晶体管（通常为MOSFET）和一个电容器组成，如图15.20~所示。该单元的集成实现方式以截面图形式示于图15.20b中。其思想是，通过将相应的行线和列线拉高，使晶体管导通并给电容器充电，从而将1写入该单元。当这些线返回到其低电平时，电容器保持充电状态。要读取一个单元，将相应的行线拉高，再次使晶体管导通，而存在或不存在

![插图](assets/figure/p0550_g1.png)

$$
\frac{n}{I_{0}}
$$

> 原图：![公式](assets/formula/p0550_f1.png)

$$
\frac{1}{2}\frac{1}{1}
$$

> 原图：![公式](assets/formula/p0550_f2.png)

![公式 = -](assets/formula/p0550_f3.png)

$$
\mathcal{Q}\left(t\right)=C V_{D D}-I_{\mathcal{S}}t\qquad\mathrm{f o r}t<\frac{C V_{D D}}{I_{\mathcal{S}}}
$$可以非常简单地估计发生这种情况所需的时间，如下所示：假设电容值为 C，在零时刻它被充电到 V,,，二极管饱和电流为 1s。二极管电流基本上恒定为 -1s；该电流为 C dv/ dt，因此存储的电荷显然会随时间线性衰减，即 Q ( t ) = CVDD - Ist for t < - C VDD(15.35)IS，并且将在 C V D D / I ~秒内变为零。通常我们说，在我们不再能判断该单元最初是否被充电之前，Q(t) 可以衰减到其最大值的 50%。这便设定了最大刷新周期。这种单元的第二个问题是，每次读取时单元的状态实际上都被复位为零（关于这一点的更多讨论见下一段），因此每次读取单元时都必须重写数据。这需要额外的外围电路，并增加存储器访问时间。这种单元设计的最后一个问题是，当 th

$$
\mathcal{Q}\left(t\right)=C V_{D D}-I_{\mathcal{S}}t\qquad\mathrm{f o r}t<\frac{C V_{D D}}{I_{\mathcal{S}}}
$$

> 原图：![公式](assets/formula/p0551_f1.png)

当读取单元的状态时，最初存储在存储电容器上的电荷会在该电容器与列线及所连接电路的电容之间分配。如果这代表一个很大的电容负载，正如通常情况那样，那么即使 C 已完全充电，相应的电压变化也可能非常小且难以检测。解决该问题的方法是通过增加更多晶体管从而在单元中获得增益来放大电荷。实现这一思想的三晶体管单元如图 15.20~所示。这种设计并未消除单元易失性以及需要定期刷新它的问题，但由于该单元具有增益，可感知的电荷更少，并且刷新周期可以做得相当长。然而，在读取之后仍然有必要重写该单元。我们刚刚看到的一晶体管和三晶体管动态存储器单元被广泛用于在数字集成电路上实现快速随机存取存储器（RAMS），因为

由于其简单性、小尺寸和速度。它们是现代系统设计中非常重要的元件。15.5 小结 在本章中，我们研究了用于二进制逻辑和存储器的基本构建模块电路。对于逻辑，基本构建模块是反相器。我们已经表明，任何反相器的一个重要特征是其传输特性，并且我们已经确定了反相器的几个关键参数，这些参数为比较和优化反相器设计提供了准则，包括高电平和低电平电压、开关速度、扇入和扇出能力、功耗以及噪声容限。我们研究了 MOS 和双极型反相器。作为一般规律，我们发现 MOS 反相器可以相对简单，因为 MOSFET 具有高输入电阻。双极型反相器则往往比 MOS 反相器更大、更复杂，涉及更高的电流水平，并且耗散更多功率，但它们也更快。对于存储器，

基本的构建模块是存储器单元。我们已经考察了静态存储器单元，包括易失性和非易失性，以及动态存储器单元。在简要介绍中，我们已经看到 MOS 存储器单元可以实现

DIGITAL BUILDING-BLOCK CIRCUITS 541

甚至用单个晶体管实现，并可用于实现大规模、高密度随机存取存储器。习题 15.1 设计一个使用耗尽型负载的 MOS 逻辑电路，使其具有表 P15.1 给出的真值表。该功能称为多数逻辑功能。15.2 在任何 MOSFET 反相器设计中，一个重要的参数是 KL 与 KD 之比。(a) 通过绘制 Kr. =50、100、250 和 500 p,A/V2 时的特性曲线，研究改变该比值对图 15.11 中 n-MOS 反相器转移特性的影响。其他器件参数使用图注中给出的值。在草图中，对区域 I 和 111 进行精确绘制，对区域 I1 和 IV 进行草图绘制。忽略体效应（即假设 77 = 0）。(b) 根据 a 部分的结果，提出使噪声容限最佳的最佳 KL/KD。15.3 针对图 15.12 中的 CMOS 反相器回答习题 15.2 中提出的问题（即假设 KN = 50 pA/V2），并对 Kp = 50、100、250 和 500 pA/V2 的情况作答。15.4 本

问题，以及接下来的一个问题，涉及多输入 NOR 门中各驱动器 FET 的 K 因子设计。(a) 画出两输入 n-MOS NOR 门的电路原理图。(b) 假设一个输入为零，画出该门的转移特性；即以 vg = 0 时绘制 vc 对 VA 的曲线（该符号表示参见图 15.46）。假设 VDD = 5 V，VTD = 1 V，V T ~= -1 V，KD = 50 pA/V2，KL =200 pA/V2。(c) 以 vg = V A 重复 b 部分。将你的草图绘制在 b 部分所用的同一组坐标轴上。(6) 假设 KD = 25 pA/V2，重复 b 和 c 部分。(e) 根据你在 b 到 d 部分的结果，提出一种用于确定多输入 n-MOS NOR 门中 KD 尺寸的策略。15.5 针对多输入 n-MOS NAND 门回答习题 15.4 中提出的问题（参见图 15.4b）。15.6 你被分配的任务是在图 15.4 中逻辑门的 n-MOS 等效电路中布置驱动器器件的栅极，并被告知你有以下约束和设计目标：表

PlS.1 输入 输出 A B C D 0 0 0 0 1 0 0 0 0 1 0 0 0 1 0 0 1 1 0 1 1 0 1 1 0 1 1 1 1 1 1 1

最小栅极长度 L 为 1 μm。最小栅极宽度 W 为 2 μm。当给定级中的所有驱动器件均导通时，有效驱动器 K 因子 K D 为 50 pA/V2。最小几何尺寸器件（即 W = 2 μm 且 L = 1 μm）的 K 因子为 20 pA/V2。总栅极面积应保持最小。(a) 指定图 15.4b 中 AND 门内 D1、D2 和 D3 的栅极尺寸。(b) 对图 15.4d 中 OR 门内的 D1、D2 和 D3 做同样的事。(c) 对图 15.4f 中 逻辑 门内的 D1、D2、D3 和 D4 做同样的事。15.7 图 15.4 中针对多输入门给出的布局规则在 CMOS 中不太适用，因为 CMOS 反相器中的 n 沟道和 p 沟道 MOSFET 都会导通和关断（即既用作开关也用作负载）。认识到 n 沟道和 p 沟道器件的互补性质以及 NOR 和 NAND 功能的互补性质，画出以下 CMOS 门的电路原理图。(a) 二输入 NAND 门(b) 二输入 NOR 门(c) 三输入

put 栅极的真值表如图 15.4e 所示。15.8 为了降低其 CMOS 产品线的功耗，你的雇主让你评估将电源从 5 V 降至 3 V 对静态传输特性和噪声容限的影响。(a) 当 VDD = 3 V 时，计算并绘制图 15.12 中 CMOS 反相器的传输特性。其他条件均不变。(b) 从你在 a 部分的结果中应当可以清楚地看出，降低这些反相器中 n 沟道和 p 沟道 MOSFET 的阈值电压幅度将是有利的。假设首先 VTN = lVTpl = 0.75 V，然后 VTN = [ V ~ p l = 0.5 V，重新计算传输特性。(c) 一个需要 3 V 电源的逻辑门可以由三节 1.1 V 电池供电。然而，一旦实现用三节电池工作，合乎逻辑的下一步就是尝试用两节甚至一节电池来完成这项工作。请评论这样做对阈值 v 所施加的约束

电压以及噪声容限会发生什么变化。15.9 在图 P15.9 所示的电路中，晶体管 Q1 的 β=25，Ebers-Moll 模型参数 IES 和 ICS 分别为 8 和 5×10⁻¹⁶ A。通常，完整的 Ebers-Moll 模型并非必要，VBE,on≈0.6 V 和 VCE,sat≈0.2 V 已足够近似。(a) 在输入端开路且输出端未接负载（即输出端也开路）的情况下，下列各量分别为多少？你可以假定 VBE,on=0.6 V，并且应先确认 Q1 偏置在其正向有源区。(i) 集电极电流 IC(ii) 输出电压 VO(iii) 输入端电压 VI(b) 回答本问题时假定 VBE,on=0.6 V 且 VCE,sat≈0.2 V。还假定输出端如(a)部分那样保持开路。(i) 当 VIN=0 V 时，晶体管 Q1 偏置在哪个区（截止、正向有源或饱和），为什么？在这种情况下 vOUT 是多少（即当 vIN=0 V 时

+ VIN 180 k!2 5m 0 + YOLIT

图 P15.9 I- - - -

(ii) 当 vIN = 6 V 时，晶体管 Q1 偏置于哪个区（截止、正向有源还是饱和），为什么？在这种情况下 V 是多少？O~15.10 考虑图 P15.10a 中的电路，其中包含两个相同的晶体管 Q1 和 Q2。你可以使用 PF = 50、VBE,ON = 0.6 V 和 VCE,SAT = 0.2 V 来建模这些晶体管。(a) 当 VIN = 0 V 时，Q1 截止，Q2 饱和。VMID 和 VOW 是多少？(b) 估计 VIN 能有多大，才会使 VMID 和 VOUT 从 (a) 部分的值发生变化。(c) 为了降低功耗，希望使 RB 尽可能大。当 Q1 关断时，能保持 Q2 饱和的 RB 最大值是多少？(4 当 VIN = 0 使 Q1 关断且 Q2 饱和时，该电路的总功耗是多少？使用 RB = 15 WZ 和 RL = 5 ksz。现在考虑一个类似电路，使用两个相同的增强型 MOSFET 制造，如图 P15.10b 所示。(e) 对于 0 到 6 V 之间的哪些 V I N 范围，Q1 将关断？(f> 当 Q1 关断时，Q2 偏置于哪个区

![插图](assets/figure/p0554_g1.png)

$$
\sum\limits_{v_{\mathrm{I N}}}\sum\limits_{v_{\mathrm{I N}}}\sum\limits_{v_{\mathrm{O U T}}}\sum\limits_{v_{\mathrm{O U T}}}\sum\limits_{v_{\mathrm{O U T}}}\sum\limits_{v_{\mathrm{O U T}}}\sum\limits_{v_{\mathrm{O U T}}}
$$

> 原图：![公式](assets/formula/p0554_f1.png)

![公式 - I- - -](assets/formula/p0554_f2.png)

![公式 - - -](assets/formula/p0554_f3.png)

$$
\begin{array}{c}\underbrace{\left|\begin{array}{c}\quad\quad\quad\quad\right|}_{\substack{\text{P}_{\text{M N}}\quad\quad\quad\quad\

q+V_{C C}
$$q+V C C

15.11 图 P15.11 所示的反相器链由具有以下参数的硅 npn 双极晶体管构成：NE = l 0 N ~ = 100Nc；W E = W B =0. 2 ~ ~；以及 p = 20。电流源的值为 0.1 mA。(a) 画出一个反相器级的转移特性 VOUT 对 VIN，并确定其尺寸。(b) 该反相器的“高”和“低”逻辑电平是多少？15.12 画出以下发射极耦合逻辑 (ECL) 门的电路原理图：(a) 二输入 NOR(b) 二输入 OR(c) 二输入 NAND 你的 NAND 电路应能向你说明为什么设计人员在使用 ECL 时会避免 NAND 和 AND 功能。15.13 发射极耦合逻辑门的逻辑电平和转移特性仅取决于电路中电阻值的比值。(a) 为什么这是一种理想的情况？(b) 作为 ECL 设计人员，你如何选择图 15.17 中电阻 R1、R2 和 R3 的值？也就是说，R1 的最佳值是多少？请确保 I p +vcc I I I I VIN 图

$$
\begin{array}{c}\underbrace{\left|\begin{array}{c}\quad\quad\quad\quad\right|}_{\substack{\text{P}_{\text{M N}}\quad\quad\quad\quad\
$$

> 原图：![公式](assets/formula/p0555_f1.png)

$$
q+V_{C C}
$$

> 原图：![公式](assets/formula/p0555_f2.png)

URE P15.11..

说明“最优”对你意味着什么，以及为什么最优不等同于唯一。(c) 设计者会基于什么来选择图15.17中的R4？（你对这个问题的回答在你阅读第16章之前和之后可能会有所不同。）(6) 在第533页第15.33节示例中设计的每个ECL门中，即在5V和3V设计中，功耗是多少？


