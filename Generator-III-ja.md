# 中点条件からの幾何学的モジュラー作用の復元

*Geometric Modular Action on Cut Families from a Single Dilation Factor*

<p class="author">Riku Tono</p>

**要旨**　ある切断のモジュラー群は、他の切断をどう動かすか。非正の中心と非負の入力を独立に選び、両者の中点に環を運ぶという一つのモジュラー時刻での条件を課す。この条件は、交差する切断を含む全切断・全倍率でのアフィン作用と同値である。証明では順序からモジュラー作用素の積の強収束を導き、得られた等長半群が正エネルギーのユニタリ群に延びることを示す。半側性はこの過程で従う。

## 1. 中心定理

リンドラー地平面の母線に沿う座標を $u$、横座標を $y$ と書く。切断 $u>A(y)$ では $A$ が大きいほど領域が狭くなる。この順序だけを残し、実順序ベクトル空間 $E$ の正錐 $E_+$ が $E=E_+-E_+$ を満たすとする。主な例は点ごとの順序をもつ

$$
\mathscr F=C_c^\infty(\mathbb R^n;\mathbb R)\oplus\mathbb R\mathbf1,\qquad n\ge1
$$

である。複素ヒルベルト空間 $\mathcal H$ 上のフォン・ノイマン環 $\mathcal A_A$（$A\in E$）に共通の巡回分離単位ベクトル $\Omega$ があり、$A\le B$ なら $\mathcal A_B\subseteq\mathcal A_A$ とする。$\Delta_A$ を $(\mathcal A_A,\Omega)$ のモジュラー作用素とし、次の規約を使う。

$$
K_A=-\frac{\log\Delta_A}{2\pi},\qquad
M_A(r)=e^{i(\log r)K_A},\qquad
\operatorname{Ad}V(X)=VXV^* .
$$

**定理 1（中点条件による復元）**　上の仮定の下で、次の二条件は同値である。

$$
\begin{aligned}
\mathrm M\quad &\operatorname{Ad}M_{-g}(1/2)(\mathcal A_B)=\mathcal A_{(B-g)/2}
&& (g,B\in E_+),\\
\mathrm{GM}\quad &\operatorname{Ad}M_A(r)(\mathcal A_B)=\mathcal A_{A+r(B-A)}
&& (A,B\in E,\ r>0).
\end{aligned}
$$

より一般に、任意の一つの $0<\lambda<1$ を固定する。次の条件も同値である。

$$
\mathrm M_\lambda\quad
\operatorname{Ad}M_{-g}(\lambda)(\mathcal A_B)
=\mathcal A_{\lambda B-(1-\lambda)g}\qquad(g,B\in E_+).
$$

> **$\mathrm M\iff\mathrm{GM}\iff\mathrm M_\lambda$**　倍率だけを固定する。中心 $-g$ と入力 $B$ は独立に動く。特定の一対の環を調べるだけでは、この仮定を満たしたことにはならない。

<!-- page -->

### 1.1 復元される並進

定理 1 の同値な条件の下で、加法群 $E$ のユニタリ表現 $U$ が一意に定まる。$U$ は $\Omega$ を固定し、各 $f\in E$ について $s\mapsto U(sf)$ は強連続で、次式を満たす。

$$
\begin{aligned}
\operatorname{Ad}U(f)(\mathcal A_A)&=\mathcal A_{A+f},\\
M_A(r)U(f)M_A(r)^*&=U(rf),\\
M_{A+f}(r)M_A(r)^*&=U((1-r)f).
\end{aligned}\tag{1}
$$

$U(sf)=e^{isG_f}$ と書けば $f\ge0$ で $G_f\ge0$ である。一意性は上の共変性を含むもので、同じ環を移す任意のユニタリが一致するとは限らない。さらに、$A\le B$ なら $r\ge1$ で $A+r(B-A)\ge B$ だから

$$
\operatorname{Ad}M_A(r)(\mathcal A_B)\subseteq\mathcal A_B
\qquad (A\le B,\ r\ge1) .\tag{2}
$$

これが本稿の向きの半側モジュラー包含である。特に $A=0$ に限った条件 $\mathrm H_0$ も結論に含まれる。ラベルの連続性・単射性、$\mathcal H$ の可分性、並進群の存在は仮定しない。全ての環が同一で $U=I$ の場合も許される。

### 1.2 なぜ一つの倍率で足りるのか

同じ中心で中点操作とその逆を繰り返しても、倍率は $2^{\mathbb Z}$ に限られる。例えば $3/2$ はその極限にも現れない。一方、二つの中心から同じ環へ至る操作を組み合わせれば、半直線上の任意の正の変位を実装できる。問題は、この実装から連続な群をどう選ぶかにある。

§3 では、変位の実装を使って単調なレゾルベントの跳びを除く。§4 では、レゾルベントの差を平均してモジュラー作用素の積の強極限を作り、半群則を証明する。§5 の独立な補題は、離散的な拡大則と標準実部分空間の保存からユニタリ性と連続的な拡大則を同時に導く。§6 で初めて、異なる方向を組み合わせる。

**シリーズとの関係**　Generator I は (GM) から共通ブーストと並進の交換関係を得た。本稿はその出発点を中点で判定し、§7 で生成子の式まで回収する。Generator II の横位置ごとに倍率を変える作用は、ここでのスカラー倍率 $r$ の範囲を超える。

<!-- page -->

## 2. 先行研究と本稿の新規性

### 2.1 幾何学的作用を何から導くか

Casini・Testé・Torroba [CTT, §6, 式 (6.1)] は、ヌル切断に対するモジュラー流の標準的な作用として $\gamma_2\mapsto\gamma_1+e^{2\pi s}(\gamma_2-\gamma_1)$ を扱った。$r=e^{2\pi s}$ と置くと (GM) の右辺である。自由場では Morinelli・Tanimoto・Wegener [MTW, 定理 4.3, 式 (19)] がヌル切断のモジュラー生成子を横方向の直積分で与えている。

本稿の問いは、このアフィン作用をどれだけ限られたモジュラー時刻の情報から判定できるかである。対象は切断に対応する環の像である。個々の局所場の像、領域の交わりと環の交わりの一致、特定の場の方程式は使わない。

### 2.2 半側性と強極限の論理的な順序

Borchers [B] は正エネルギー並進とモジュラー群の交換関係を導いた。Wiesbrock [W] と Araki・Zsidó [AZ, 定理 2.1] の構成では、一対 $N\subseteq M$ に対して全ての $t\le0$ で $\Delta_M^{it}N\Delta_M^{-it}\subseteq N$ と仮定する。[AZ] の式 (2.19) であり、$r=e^{-2\pi t}$ では (2) に当たる。Longo [L, 定理 1] の式 (2.1) も半直線全体の包含を使う。

[AZ, §7, 式 (7.12) 直後] の波動作用素には次の強極限が現れる。

$$
\underset{u\to-\infty}{\mathrm{s}\!-\!\lim}\ \Delta_N^{-iu}\Delta_M^{iu}.
$$

$M=\mathcal A_0,\ N=\mathcal A_{sf}$ とし、$\tau=-\log\lambda/(2\pi)>0$、$u=-j\tau$ とすると §4 の積そのものである。[AZ, §7, Step 2] は既に半側性を使う。本稿では、異なる中心での一倍率の等式を使い、半側性を得る前にこの列の収束を証明する。その極限が、あらかじめ指定された切断の環を運ぶことも示す。

### 2.3 一つの恒等式と一つの時刻

Margaritis [Ma, 定理 3.17, 式 (6)] は標準実部分空間の真の包含 $K\subsetneq H$ について、$t(a)=\log(1+a)/(2\pi)$、$F(a)=\Delta_H^{-it(a)}\Delta_K^{it(a)}$ とし、$a,c,a+c>-1$ の全域で $F(a)F(c)=F(a+c)$ を課す。ここでは一対の両端と連続範囲の時刻を使う。定理 1 では一時刻で環の族に条件を課し、相対積の群則は導出する。

<!-- page -->

### 2.4 離散共変性から連続共変性へ

Davidson [Da, 定理 3] は、ユニタリ群が与えられた状況で、全倍率の共変性と標準実部分空間の保存から正性を得る。Brunetti・Guido・Longo [BGL, 命題 2.7] の逆向きの定理でも、拡大則は全モジュラー時刻にわたる。Neeb [N1, 定理 2.3, 命題 2.6] により、標準実部分空間を保つ有界作用素にはモジュラー帯上の正則延長がある。

**本稿の寄与**　定理 1 は、既知のアフィン作用を特徴づける固定倍率の条件を与える。証明上の要点は、順序と輸送から得る局所一様な強収束、および等長半群の一倍率の拡大則から全倍率を導く補題 5 にある。後者では Schwarz–Pick 不等式が二点で飽和し、Harnack 不等式がその間を決める。上記の文献を調べた範囲では、同じ仮定から同じ結論を得る定理を確認できなかった。

## 3. 半直線上の輸送と連続性

以下では $\mathrm M_\lambda$ を仮定する。逆向きは (GM) に $A=-g,\ r=\lambda$ を代入すればよい。$V$ が $\Omega$ を固定するユニタリで $\operatorname{Ad}V(\mathcal A_X)=\mathcal A_Y$ のとき、$V$ は $X$ を $Y$ に運ぶと書く。Tomita 作用素の定義グラフが移るので、閉包と極分解により $V\Delta_X V^*=\Delta_Y$、従って $VM_X(r)V^*=M_Y(r)$ となる。

### 3.1 二つの中心を組み合わせる

$m_A=M_A(\lambda)=\Delta_A^{i\tau},\ D=m_0$ と置く。$a,c\ge0$ に対し

$$
W_a=m_{-\lambda a/(1-\lambda)}^*D,\qquad
L_c=Dm_{-c/(1-\lambda)}^* .\tag{3}
$$

$W_a$ は $X\ge0$ を $X+a$ に運ぶ。実際、$D$ は $X$ を $\lambda X$ に運び、$m_{-\lambda a/(1-\lambda)}$ は $X+a$ を同じ $\lambda X$ に運ぶ。$L_c$ は $X\ge-c$ を $X+c$ に運ぶ。後者では $(X+c)/\lambda\ge0$ を $m_{-c/(1-\lambda)}$ に入れると $X$ に至る。

ここまでで分かるのは環の像である。例えば $W_aW_b$ と $W_{a+b}$ は同じ非負ラベルを同じ環に移すが、ユニタリの等号を使うことはできない。

<!-- page -->

### 3.2 順序から得る片側極限

$f\in E_+$ を固定し、§4 まで $\mathcal N_x=\mathcal A_{xf}$ と置く。$\Delta_x,m_x,W_x,L_x$ の添字も同様に読む。$x\in\mathbb R$ で、$W,L$ の引数は非負とする。内積は第 2 変数で線形とする。

**補題 2**　各 $a>0$ について $P_x(a)=(I+a\Delta_x)^{-1}$ は $x$ について単調非増加かつ強連続である。$m_x$ と $m_x^*$ も強連続である。

**証明**　閉 Tomita 作用素を $S_x$ と書く。$y\ge x$ なら $\mathcal N_y\subseteq\mathcal N_x$ により $S_y\subseteq S_x$ である。[N2, 定理 3.1 の証明] と同じ順序を、変分表示で確認する。

$$
\langle\xi,(I-P_x(a))\xi\rangle
=\inf_{\eta\in\operatorname{Dom}S_x}
\left(\|\xi-\eta\|^2+a\|S_x\eta\|^2\right).
$$

極小点は $P_x(a)\xi$ である。$y$ では領域が狭くなるので $0\le P_y(a)\le P_x(a)\le I$。$P_x=P_x(1)$ と書く。単調有界性から左右の強極限 $P_{x\pm}$ が存在する。$P_{x+1}\le P_{x\pm}\le P_{x-1}$ だから $0,1$ はどちらの極限の固有値でもない。

従って $p\mapsto((1-p)/p)^{i\tau}$ とその複素共役を適用でき、$m_x$ と随伴の左右の強極限を得る。実際、両端近くを連続なカットオフで除けば連続関数計算が使える。除いた部分の誤差は各ベクトル上で、両端の少し広い近傍を覆う連続関数のスペクトル積分で抑えられる。極限作用素のスペクトル測度が両端に質量をもたないので誤差は任意に小さくなる。極限はユニタリである。

### 3.3 跳びの消去

$\epsilon\downarrow0$ で $W_\epsilon\to W_*$、$W_\epsilon^*\to W_*^*$ が強く成り立ち、$W_*$ はユニタリである。$x\ge0$ に対して (3) と右極限から

$$
W_\epsilon P_xW_\epsilon^*=P_{x+\epsilon},\qquad
W_\epsilon P_{x+}W_\epsilon^*=P_{(x+\epsilon)+}.
$$

左辺の極限はそれぞれ $W_*P_xW_*^*$ と $W_*P_{x+}W_*^*$、右辺の極限はともに $P_{x+}$ である。よって $P_x=P_{x+}$。$x>0$ なら $\epsilon<x$ として $W_\epsilon^*$ で $P_x,P_{x-}$ を左へ移し、同様に $P_x=P_{x-}$ を得る。任意の $x$ の近傍は $c>\max(0,-x)$ を選んで $L_c$ で正の側に移せる。最後に $P_x(a)=P_x[aI+(1-a)P_x]^{-1}$ と上の関数計算を使えばよい。特に $W_\epsilon\to I$。$\square$

<!-- page -->

## 4. モジュラー作用素の積と等長半群

**補題 3**　$s\ge0$ に対し $T_{s,j}=m_s^jD^{-j}$ は強極限 $T_s$ をもつ。各ベクトル上で収束は $s$ の有界区間上一様である。従って $s\mapsto T_s$ は強連続であり、各 $T_s$ は $\Omega$ を固定する等長作用素である。

### 4.1 平均したレゾルベントの差

**証明**　$0<h\le1,\ a>0$ とする。$F_x=P_x(a)-P_{x+h}(a)$ は正縮小作用素なので $F_x^2\le F_x$。積分区間の重なる部分を消去すると

$$
\begin{aligned}
\int_0^1\|F_x\eta\|^2\,dx
&\le \left(\int_0^h-\int_1^{1+h}\right)
             \langle\eta,P_x(a)\eta\rangle\,dx\le h\|\eta\|^2,\\
\int_0^1\|F_x\eta\|\,dx&\le\sqrt h\,\|\eta\|.
\end{aligned}\tag{4}
$$

第 2 式は Cauchy–Schwarz による。重要なのは $a$ に依存しないことである。

### 4.2 正則化した虚数冪

主値分枝を使い、$g(z)=\sqrt z/(1+\sqrt z)^2$ と置く。$q(z)=g(z)$ と $q(z)=z^{i\tau}g(z)$ のいずれも負の実軸で切った平面で $|q(z)|\le C_\tau\min(|z|^{1/2},|z|^{-1/2})$ を満たす。実際、$\operatorname{Re}\sqrt z\ge0$ であり $|z^{i\tau}|\le e^{\pi\tau}$ である。$\rho>0$ に対し

$$
q(\rho)=\int_0^\infty \frac{k_q(v)}{1+\rho/v}\,\frac{dv}{v},\qquad
k_q(v)=\frac{q(-v-i0)-q(-v+i0)}{2\pi i} .\tag{5}
$$

鍵穴型の積分路で $q(z)/(z-\rho)$ を積分し、Cauchy の公式を適用した。大小の円弧は上の評価で消え、切断の上側を原点に向かって進むと表示の符号になる。$k_q\in L^1(dv/v)$ なので、スペクトル定理により作用素ノルムで積分できる。$P_x(1/v)$ は $v>0$ でノルム連続で、その局所的な連続性の評価は $x$ によらない。補題 2 と合わせて積分順序を交換できる。

$g_x=g(\Delta_x)$ と書く。式 (4) に $a=1/v$ を入れ、(5) の両方の $q$ について差を積分する。恒等式 $(m_{x+h}-m_x)g_x=(m_{x+h}g_{x+h}-m_xg_x)-m_{x+h}(g_{x+h}-g_x)$ より

$$
\int_0^1\|(m_{x+h}-m_x)g_x\eta\|\,dx\le C\sqrt h\,\|\eta\| .\tag{6}
$$

ここで $C$ は二つの核の $L^1$ ノルムの和である。

<!-- page -->

### 4.3 稠密な線形部分空間での一様評価

$0<\delta\le1$ に対し、各ベクトル上の強積分で $Q_\delta=\delta^{-1}\int_0^\delta W_x^*\,dx$ と置く。補題 2 から $Q_\delta\to I$ が強く成り立つ。$W_x$ は $0,h$ を $x,x+h$ に移すので

$$
(m_h-D)g_0W_x^*=W_x^*(m_{x+h}-m_x)g_x .
$$

この式を平均して (6) を使うと $\|(m_h-D)g_0Q_\delta\|\le C\sqrt h/\delta$。また、$D^jm_sD^{-j}=m_{\lambda^j s}$ より

$$
T_{s,j+1}-T_{s,j}=T_{s,j}(m_{\lambda^j s}-D)D^* .
$$

従って $0\le s\le R$、$\lambda^jR\le1$ なら

$$
\|(T_{s,j+1}-T_{s,j})Dg_0Q_\delta\eta\|
\le C\delta^{-1}\sqrt R\,\lambda^{j/2}\|\eta\| .\tag{7}
$$

右辺は $j$ について総和可能である。$g$ は正の実軸上で消えず、$\Delta_0$ の核は零なので $g_0$ の値域は稠密である。従って $Dg_0Q_\delta\eta$ 全体の線形包は稠密になる。$\|T_{s,j}\|=1$ から各ベクトル上の一様収束が従う。各近似は強連続である。$\square$

### 4.4 実装の違いを残したまま半群則を示す

**補題 4**　$T_{s+t}=T_sT_t,\ T_0=I,\ DT_sD^*=T_{\lambda s}$。また標準実部分空間 $H=\overline{(\mathcal N_0)_{\rm sa}\Omega}$ について $T_sH\subseteq H$ が成り立つ。

**証明**　次のユニタリは補題 2、3 により $T_s$ に強収束する。

$$
V_{s,j}=T_{s,j}W_{\lambda^j s} .\tag{8}
$$

$m_s=W_sDW_s^*$ は $y\ge s$ を $s+\lambda(y-s)$ に移す。従って $x\ge0$ で $V_{s,j}$ の各因子は

$$
x\ \xrightarrow{W_{\lambda^j s}}\ x+\lambda^js\quad
\xrightarrow{D^{-j}}\ \lambda^{-j}x+s\quad
\xrightarrow{m_s^j}\ x+s
$$

と作用する。よって $V_{s,j}H\subseteq H$、$V_{s,j}m_x=m_{s+x}V_{s,j}$ が成り立つ。強極限を取れば $T_sH\subseteq H$、$T_sm_x=m_{s+x}T_s$。後者は整数冪にも成り立つので

$$
T_{s+t,j}-T_sT_{t,j}=m_{s+t}^jm_s^{-j}(T_{s,j}-T_s).
$$

右辺は強く零に収束する。残りは $T_{0,j}=I$ と $DT_{s,j}D^*=T_{\lambda s,j}$ から従う。この段階で $V_{s,j}^*$ の強収束は使っていない。$\square$

<!-- page -->

## 5. 一倍率の共変性による半群の剛性

閉実部分空間 $H\subseteq\mathcal H$ が標準であるとは、$H\cap iH=\{0\}$ かつ $H+iH$ が稠密であることをいう。$S(\xi+i\eta)=\xi-i\eta$（$\xi,\eta\in H$）とし、$S=J\Delta^{1/2}$ をその極分解とする。補題 4 の $H$ ではこれが $\mathcal N_0$ の Tomita 作用素である。

**補題 5**　$T_s$（$s\ge0$）を強連続等長半群、$T_0=I$ とする。$T_sH\subseteq H$ であり、固定した $\tau>0$ と $\lambda=e^{-2\pi\tau}$ に対して

$$
\Delta^{i\tau}T_s\Delta^{-i\tau}=T_{\lambda s}\qquad(s\ge0)
$$

と仮定する。このとき非負自己共役作用素 $B$ が存在して $T_s=e^{isB}$ となる。負の時刻にもこの式で延長すると

$$
\Delta^{ix}T_s\Delta^{-ix}=T_{e^{-2\pi x}s}\qquad(x,s\in\mathbb R).\tag{9}
$$

### 5.1 モジュラー帯への正則延長

**証明**　[N1] の帯延長をここでの規約で示す。$T_sH\subseteq H$ より $T_s$ は $\operatorname{Dom}S=H+iH$ を保ち、そこで $ST_s=T_sS$。従って

$$
\Delta^{1/2}T_s\xi=JT_sJ\Delta^{1/2}\xi
\quad(\xi\in\operatorname{Dom}\Delta^{1/2}).
$$

実軸上の $F_s(x)=\Delta^{ix}T_s\Delta^{-ix}$ を帯 $-1/2<\operatorname{Im}z<0$ に延長する。$\log\Delta$ の有界スペクトル台をもつ $u,v$ に対し、行列要素を

$$
\langle u,F_s(z)v\rangle
=\langle\Delta^{-i\bar z}u,T_s\Delta^{-iz}v\rangle
$$

で定める。これは閉帯で有界、内部で正則である。下端 $z=x-i/2$ では上の定義域の式から $\Delta^{ix}JT_sJ\Delta^{-ix}$ の行列要素になる。両端での評価と三線定理から、稠密性により弱正則な縮小作用素 $F_s(z)$ が得られる。局所有界性から作用素ノルムでも正則である。

閉帯の各境界点に任意の方向から近づくと、稠密性と一様な縮小性により弱収束し、境界値が等長なので強収束する。従って積も境界まで強連続である。二つの正則延長が実軸上で一致すれば、差の各行列要素は実軸まで連続であり、Schwarz の鏡映原理と一致の定理により恒等的に零となる。

<!-- page -->

### 5.2 右半平面の二点を使う

実軸上の恒等式を一意性により延長すると、$s,t\ge0,\ x\in\mathbb R$ で

$$
\begin{aligned}
F_{s+t}(z)&=F_s(z)F_t(z),\qquad F_s(z+\tau)=F_{\lambda s}(z),\\
F_s(z+x)&=\Delta^{ix}F_s(z)\Delta^{-ix}.
\end{aligned}\tag{10}
$$

内点 $z$ を固定する。$s\downarrow0$ で先の稠密な集合上の行列要素は恒等作用素のものに収束する。縮小性から全空間で弱収束し、極限 $I$ が等長なので強収束する。半群則から $F_s(z)$ は強連続縮小半群である。

$z_0=-i/4$ とし、$w=\exp[-2\pi(z-z_0)]$ で帯を右半平面に写す。$z_0,z_0+\tau$ の像はそれぞれ $1,\lambda$ である。中心の半群 $F_s(z_0)$ の生成子を $-B$ とする。$B$ は稠密に定義された閉作用素で、縮小性により降着的である。半群のレゾルベント公式

$$
(I+B)^{-1}=\int_0^\infty e^{-s}F_s(z_0)\,ds
$$

により $I+B$ は全射である。$\xi\in\operatorname{Dom}B$ を固定して $h>0$ で

$$
p_h(w)=\frac1h\langle\xi,(I-F_h(z))\xi\rangle,\qquad
c=\langle\xi,B\xi\rangle
$$

と置くと $\operatorname{Re}p_h\ge0$ で、(10) より $p_h(1)\to c,\ p_h(\lambda)\to\lambda c$ である。右半平面の Schwarz–Pick 不等式を $p_h+\epsilon$ に適用し $\epsilon\downarrow0$ とすると

$$
|p_h(1)-p_h(\lambda)|
\le\frac{1-\lambda}{1+\lambda}
|p_h(1)+\overline{p_h(\lambda)}|.\tag{11}
$$

$h\downarrow0$ で $(1+\lambda)|c|\le |c+\lambda\bar c|\le(1+\lambda)|c|$。両端が一致するので $4\lambda(\operatorname{Im}c)^2=0$ である。従って $c\ge0$。零の場合もこの計算に含まれる。

**自己共役性**　偏極により $B$ は非負対称である。$\eta\in\operatorname{Dom}B^*$ に対し $(I+B)\xi=(I+B^*)\eta$ と解けば、$\eta-\xi\in\ker(I+B^*)=\operatorname{Ran}(I+B)^\perp=\{0\}$。従って $B=B^*$ である。

<!-- page -->

### 5.3 Harnack 不等式と形式領域の一致

ここからは **全ての** $\xi\in\mathcal H$ で先の $p_h$ を使う。$u_h=\operatorname{Re}p_h$ は非負調和関数である。正の実数 $a\le b$ について

$$
\frac{u_h(b)}b\le\frac{u_h(a)}a .
$$

実際、二点 $a,b$ の Schwarz–Pick 不等式を二乗すると、両辺に共通する虚部の差の二乗の係数は左辺の方が大きい。これを除けば $|u_h(a)-u_h(b)|\le(b-a)(u_h(a)+u_h(b))/(a+b)$ となり、上の Harnack 評価が従う。

任意の $x\in\mathbb R$ に対し $w=e^{-2\pi x}$ とする。$\lambda^{k+1}\le w\le\lambda^k$ となる整数 $k$ を選べば

$$
\frac{u_h(\lambda^k)}{\lambda^k}
\ \le\ \frac{u_h(w)}w\quad
\le\ \frac{u_h(\lambda^{k+1})}{\lambda^{k+1}} .\tag{12}
$$

式 (10) は $s$ を $\lambda^{-1}s$ に取り直して逆にも反復できる。従って全整数 $k$ で $F_h(z_0+k\tau)=e^{-h\lambda^k B}$。また $B_x=\Delta^{ix}B\Delta^{-ix}$ とすると $F_h(z_0+x)=e^{-hB_x}$ である。

非負自己共役作用素 $C$ のスペクトル測度を $E_C$ と書き、拡張値二次形式を $q_C(\xi)=\int_0^\infty t\,d\langle\xi,E_C(t)\xi\rangle$ とする。$(1-e^{-ht})/h\uparrow t$ なので、(12) の両端は $h\downarrow0$ でともに $q_B(\xi)$ に収束する。中央の極限は $q_{B_x}(\xi)/w$ である。よって

$$
q_{B_x}(\xi)=e^{-2\pi x}q_B(\xi)\qquad(\xi\in\mathcal H).
$$

両辺の有限な領域が一致するため $\operatorname{Dom}B_x^{1/2}=\operatorname{Dom}B^{1/2}$。閉形式と非負自己共役作用素の一対一対応から $B_x=e^{-2\pi x}B$ となる。

### 5.4 帯の境界へ戻る

中心線上の一致と正則性により帯全体で $F_s(z)=e^{-swB}$。右辺は $\operatorname{Re}w>0$ でスペクトル定理により有界かつ正則である。$z\to x\in\mathbb R$ では $w\to-i e^{-2\pi x}$。優収束と境界での強連続性によって

$$
\Delta^{ix}T_s\Delta^{-ix}=e^{is e^{-2\pi x}B}.
$$

$x=0$ で $T_s=e^{isB}$ が得られ、逆元を取れば (9) が全時刻で成り立つ。$\square$

<!-- page -->

## 6. 一つの射線から全ての切断へ

### 6.1 環の等号を回復する

**定理 1 の証明の続き**　補題 4 の $H$ は $S_0$ の固定実部分空間である。実際、固定ベクトルを Tomita 作用素の定義グラフで近似し、近似元とその随伴を平均すれば自己共役元による近似になる。従って $\Delta=\Delta_0$ として補題 5 が適用できる。

$T_s$ がユニタリであることが分かったので、式 (8) の $V_{s,j}$ について

$$
\|(V_{s,j}^*-T_s^*)\xi\|=\|\xi-V_{s,j}T_s^*\xi\|\longrightarrow0 .
$$

$X\in\mathcal N_0$ なら $V_{s,j}XV_{s,j}^*\in\mathcal N_s$ の強極限は $T_sXT_s^*\in\mathcal N_s$。逆に $Y\in\mathcal N_s$ なら $V_{s,j}^*YV_{s,j}\in\mathcal N_0$ の強極限は $T_s^*YT_s\in\mathcal N_0$。従って両方向の包含と (9) から

$$
\operatorname{Ad}T_s(\mathcal N_0)=\mathcal N_s,\qquad
\operatorname{Ad}M_0(r)(\mathcal N_s)=\mathcal N_{rs}
\quad(s\ge0,\ r>0).
$$

第 2 式では $M_0(r)$ が $\mathcal N_0$ を保つことを使った。これで $\mathrm H_0$ も従う。

### 6.2 基準を移して比較可能な対を扱う

$E$ の添字に戻す。$A=a-c$、$a,c\in E_+$ と書けば、$Z_A=W_a^*L_c$ は任意の $X\ge A$ を $X-A$ に移す。実際、$X+c\ge a$ なので $W_a^*$ が使える。$Z_A$ は $A$ を $0$ に移すから、上の射線上の結果を引き戻すと $A\le B$ で (GM) が従う。

$f\ge0$ に沿って得られた群を $U_{A,f}(s)=Z_A^*T_sZ_A$ と書く。$s\ge0$ で $A$ を $A+sf$ に運び、$M_A(r)$ で共役すると時刻は $rs$ になる。$s=1$ の端点でモジュラー作用素の共変性を使うと

$$
\begin{aligned}
M_{A+f}(r)&=U_{A,f}(1)M_A(r)U_{A,f}(-1),\\
M_{A+f}(r)M_A(r)^*&=U_{A,f}(1-r).
\end{aligned}\tag{13}
$$

$1-r$ は負の全時刻を含むので、逆元を取れば群は一意に決まる。従って $A$ の分解に依存しない。両端の環を同時に移す真空固定ユニタリは、対応する群も同じ共役で移す。

<!-- page -->

### 6.3 同じ基準より上にある全ての切断を運ぶ

$C=A-f$ と置く。$U_{C,f}(1)$ は $C$ を $A$ に移し、もう一度作用させると群則により時刻 $2$ で $C$ を $C+2f=A+f$ に移す。従って組 $(C,A)$ は $(A,A+f)$ に移る。このユニタリは自身の群と可換なので、(13) によって $U_{C,f}=U_{A,f}$ である。

$B\ge A$、$0\le s<1$、$r=1-s$ とすると、(13) より $U_{A,f}(s)=M_A(r)M_C(r)^*$。比較可能な対で既に示した (GM) を二度使える。

$$
B\ \longmapsto\ C+\frac{B-C}{r}\quad
\longmapsto\ A+r\left(C+\frac{B-C}{r}-A\right)=B+sf .
$$

中間のラベルは $B$ 以上である。任意の $s\ge0$ を $1$ 未満の非負な時刻の有限和に分ければ、各段階で始点は $A$ 以上にとどまる。従って全ての正時刻で同じ輸送則が成り立つ。

### 6.4 強可換性と基準からの独立性

$f,g\ge0,\ s,t\ge0$ とし $V=U_{A,f}(s),\ W=U_{A,g}(t)$ と置く。$VW$ と $WV$ はどちらも $A$ を $A+sf+tg$ に運ぶ。従って $(WV)^*VW$ は $(\mathcal A_A,\Omega)$ を保ち $M_A(r)$ と可換である。共役は時刻を $rs,rt$ に置き換えるので、$r\downarrow0$ とすると強連続性からこの積は $I$。逆元を使えば全時刻で両群は可換になる。

$U_{A,g}(1)$ は $(A,A+f)$ を $(A+g,A+g+f)$ に運ぶ。(13) と可換性から $U_{A+g,f}=U_{A,f}$ である。$A'-A=p-q$、$p,q\ge0$ なら $A+p=A'+q$ が共通上界になるため、全ての基準で同一の群 $U_f$ を得る。任意の切断を始点に取れるから、逆元で負時刻の輸送も従う。

### 6.5 比較不能な対

可換な積 $U_f(s)U_g(s)$ は $U_{f+g}(s)$ と時刻 $1$ の端点および拡大則を共有する。(13) により両群は等しい。同様に $U_{\alpha f}(s)=U_f(\alpha s)$（$\alpha\ge0$）。$h=p-q$ に対し $U(h)=U_p(1)U_q(-1)$ と置く。$p-q=p'-q'$ なら $p+q'=p'+q$ だから分解に依存しない。これで加法的な表現が得られ、$U(sh)=U_p(s)U_q(-s)$ である。

任意の $A,B$ で $\mathcal A_B=\operatorname{Ad}U(B-A)(\mathcal A_A)$ を $M_A(r)$ で共役すれば、像は $\mathcal A_{A+r(B-A)}$ となる。これが (GM) である。(13) の計算は今や符号付き $h$ にも使え、(1) の $r=2$ が $U(-h)$ を一意に定める。$\square$

<!-- page -->

## 7. エネルギー評価とヌル並進

ここでは $E=\mathscr F$ または $E=C_b(\mathbb R^n;\mathbb R)$（有界連続関数）とし、$P=G_{\mathbf1}$ と書く。以後、スペクトル射影を $E_P$ で表す。

**系 6**　定理 1 の同値な条件の下で、形式の意味で $|G_f|\le\|f\|_\infty P$ であり、

$$
\|(U(f)-I)\xi\|\le\|f\|_\infty\|P\xi\|\qquad(\xi\in\operatorname{Dom}P).
$$

従って $U$ は一様ノルムについて強連続である。さらに全ての $K_A,G_f$ に共通の不変コア $\mathcal D$ があり、次式が成り立つ。交換関係は $\mathcal D$ 上で読む。

$$
\begin{aligned}
 K_A&=\overline{(K_0-G_A)|_{\mathcal D}},\\
 [K_0,G_f]&=-iG_f,\quad [G_f,G_g]=0,\quad [K_A,K_B]=iG_{B-A}.
\end{aligned}\tag{14}
$$

**証明**　$\|f\|_\infty\mathbf1\pm f\ge0$ の生成子は非負である。$P,G_f$ は群が可換なので強可換であり、同時スペクトル変数 $p,\gamma$ で $\|f\|_\infty p\pm\gamma\ge0$ がほとんど至る所で成り立つ。$|\gamma|\le\|f\|_\infty p$ と $|e^{i\gamma}-1|\le|\gamma|$ から二つの評価を得る。$\operatorname{Dom}P$ の稠密性とユニタリ性で強連続性が従う。

$$
\mathcal D=\bigcup_{m\ge1}\left(E_P([0,m])\mathcal H
\cap\bigcap_{j\ge1}\operatorname{Dom}K_0^j\right)
$$

とする。$D(v)=e^{ivK_0}$ は $P$ を $e^vP$ に共役し、帯 $[0,m]$ のベクトルを帯 $[0,e^{-v}m]$ に移す。有限帯のベクトルを $D(v)$ に沿って滑らかなコンパクト台の近似単位で平均すれば、有限帯にとどまり $K_0$ について滑らかになる。従って $\mathcal D$ は稠密である。$D(v)$ で不変であり、原点近くで共通の有限帯の中で微分すれば $K_0$ でも不変である。

各有限帯で $G_f$ は有界である。$D(v)U(f)=U(e^vf)D(v)$ と $D(v)G_f=e^vG_fD(v)$ の右辺を $\xi\in\mathcal D$ に作用させると、任意のコンパクトな $v$ 区間で一つの大きな有限帯を使って何度でも微分できる。従って $U(f),G_f$ は $\mathcal D$ を保つ。$K_A=U(A)K_0U(-A)$ により $K_A$ とその群も同様である。

生成子の定義域に含まれる稠密な群不変部分空間はコアである。実際、$(K\pm iI)\mathcal D$ に直交するベクトルと $e^{ivK}\xi$ の内積は $y'=\pm y$ の有界解なので零となる。最後に $M_A(e^v)=U((1-e^v)A)D(v)$ と上の共役式を $v=0$ で微分すれば (14) を得る。$\square$

<!-- page -->

### 7.1 有界連続な切断と Rashkov の仮説 H5

Rashkov [R, 仮説 H5, PDF 14 頁] は、任意の有界連続な $f\ge0$ に対し、正の生成子をもつヌル並進を要請する。$E=C_b$ 全体で定理 1 の仮定と $\mathrm M_\lambda$ が成り立ち、対象の切断環が $\mathcal A_\gamma=\mathcal A(L_\gamma)$、定数方向の生成子が物理的ヌル運動量 $P=P_u$ と同定できるとする。$V_f(s)=U(sf)$ とすれば系 6 により

$$
G_f\Omega=0,\qquad 0\le G_f\le\|f\|_\infty P_u,\qquad
\operatorname{Ad}V_f(s)(\mathcal A_\gamma)=\mathcal A_{\gamma+sf}\quad(s\ge0).
$$

従ってこの範囲で H5 を得る。$P=P_u$ の同定には、物理的並進群が真空を固定し、生成子が非負で、正時刻に $\mathcal A_0$ をその中に移し、時刻 $1$ に $\mathcal A_{\mathbf1}$ へ全射的に移すことが十分である。[B] の共変性と (13) の一意性を使えばよい。

$\mathscr F$ の一様閉包は $C_0(\mathbb R^n;\mathbb R)+\mathbb R\mathbf1$ であり、例えば $\sin y_1$ を含まない。従って $\mathscr F$ 上の結果だけで H5 の全範囲には届かない。相互作用理論での中点条件の成立は別途検証を要し、[R, Open problem 3] は未解決のままである。

## 8. 中点条件の適用範囲

**系 7（一様に正の入力による判定）**　$\mathscr F$ または $C_b$ では、$\mathrm M_\lambda$ を $\inf g>0,\ \inf B>0$ の場合に限って課しても (GM) が従う。

**証明**　$P_+=\{0\}\cup\{f:\inf f>0\}$ は大きな定数を足し引きすることで空間全体を生成する。まず任意の変位 $a$ と有限個のラベル $X$ に対して、定数 $h$ を十分大きく取り、$h,h'=h-a/(1-\lambda)$ および全ての $Y_X=(X+(1-\lambda)h)/\lambda$ を一様に正にする。すると $m_{-h}$ は $Y_X$ を $X$ に、$m_{-h'}$ は $Y_X$ を $X+a$ に移す。従って一つのユニタリ $m_{-h'}m_{-h}^*$ が全ての $X$ を同時に $X+a$ に移す。

$\inf(B-A)>0$ のとき、$A,B,C=A+\lambda(B-A)$ を $a=-(A+B)/2$ だけ同時に移す。両端は $-(B-A)/2$ と $(B-A)/2$ になる。仮定を適用し、同じユニタリで引き戻せば $\operatorname{Ad}m_A(\mathcal A_B)=\mathcal A_C$。特に $A=-g$、$g,B\in P_+$ の場合、両方が零の自明な場合を除いて $B+g$ は一様に正である。従って小さい錐 $P_+$ の順序で定理 1 を適用できる。$\square$

<!-- page -->

### 8.1 一つの中心では足りない

反例の土台に、真の半側モジュラー包含 $N\subsetneq M$ を使う。そのような例は非自明な正エネルギー標準対 [K, §2] をボース第二量子化して得られる [MTW, §2.3]。共通の巡回分離ベクトルと正準並進 $V$ を取り [AZ, 定理 2.1]、

$$
N_x=\operatorname{Ad}V(x)(M),\qquad x\in\mathbb R
$$

と定める。$N_0=M,\ N_1=N$ である。半側性と拡大則からこの族は減少し、中心 $x$ のモジュラー群は $N_y$ を $N_{x+r(y-x)}$ に運ぶ。二つの異なるラベルで環が一致すると、平行移動で $N_0=N_b$（$b>0$）、さらに倍率 $1/b$ で $M=N$ となり矛盾する。従ってこの族は単射である。

固定した $\lambda$ に対し $\omega=2\pi/|\log\lambda|$、$0<\epsilon<(1+\omega^2)^{-1/2}$ とし、

$$
q(0)=0,\qquad q(x)=x\big(1+\epsilon\sin(\omega\log|x|)\big)\quad(x\ne0)
$$

と置く。原点で連続、原点以外で $q'(x)\ge1-\epsilon\sqrt{1+\omega^2}>0$ だから $\mathcal A_x=N_{q(x)}$ は減少族である。$q(\lambda x)=\lambda q(x)$ より中心 $0$ での一倍率の条件は全入力で成立する。一方、$r=e^{\pi/(2\omega)}$ なら $q(r)\ne rq(1)$ なので、入力 $1$ で (GM) は破れる。

### 8.2 各方向で全倍率が分かっても足りない

異なる横位置 $y_1,y_2,y_3$ に対し、$S(A)$ を $A(y_1),A(y_2),A(y_3)$ の中央値とし、$\mathcal A_A=N_{S(A)}$ と置く。中央値は単調であり、順序を反転しても中央は中央なので、全ての $t\in\mathbb R$ で $S(tA)=tS(A)$。従って原点を通る同一直線上の任意の二切断について、全倍率のアフィン作用が成立する。

非負の $B,g$ で、三点での値がそれぞれ $(1,1,0)$、$(0,1,0)$ のものを取る。互いに台の交わらない滑らかなバンプ関数で実現できる。$S(B)=1,\ S(-g)=0$ なので、実際の中点操作の像は $N_{1/2}$ である。しかし $(B-g)/2$ の三点での値は $(1/2,0,0)$ だから、要求される環は $N_0$ である。単射性により両者は異なる。

### 結論

中点条件は、異なる中心と異なる方向を一時刻で結び付ける。この関係から半側性、全倍率のアフィン作用、切断間で共通の正準並進を導いた。具体的な場の理論で残る課題は、変形した中心でこの環の等式を示すことである。系 7 により、その検証は一様に離れた切断に絞れる。

<!-- page -->

## 参考文献

本文で参照した式・定理の番号は、各論文のリンク先の版に従う。

**[AZ]** H. Araki and L. Zsidó. [Extension of the structure theorem of Borchers and its application to half-sided modular inclusions](https://arxiv.org/pdf/math/0412061#page=7). Rev. Math. Phys. 17 (2005), 491–543. arXiv:math/0412061.

**[B]** H.-J. Borchers. [The CPT-theorem in two-dimensional theories of local observables](https://doi.org/10.1007/BF02099011). Commun. Math. Phys. 143 (1992), 315–332.

**[BGL]** R. Brunetti, D. Guido and R. Longo. [Group Cohomology, Modular Theory and Space-time Symmetries](https://arxiv.org/pdf/funct-an/9401002#page=14). Rev. Math. Phys. 7 (1995), 57–71. arXiv:funct-an/9401002.

**[CTT]** H. Casini, E. Testé and G. Torroba. [Modular Hamiltonians on the null plane and the Markov property of the vacuum state](https://arxiv.org/pdf/1703.10656#page=24). J. Phys. A 50 (2017), 364001. arXiv:1703.10656.

**[Da]** D. R. Davidson. [Endomorphism Semigroups and Lightlike Translations](https://arxiv.org/pdf/funct-an/9505002#page=6). Lett. Math. Phys. 38 (1996), 77–90. arXiv:funct-an/9505002.

**[K]** I. Koot. [Relative Positions of Half-sided Modular Inclusions](https://arxiv.org/pdf/2503.18036#page=6). Lett. Math. Phys. 115 (2025), 118. arXiv:2503.18036.

**[L]** R. Longo. [Half-sided modular inclusions revisited](https://arxiv.org/pdf/2612.15727#page=2). Preprint (2026). arXiv:2612.15727.

**[Ma]** I. Margaritis. [Modular Reconstruction Criteria and Obstructions in Algebraic Quantum Field Theory](https://doi.org/10.5281/zenodo.23039456). Zenodo preprint (2026).

**[MTW]** V. Morinelli, Y. Tanimoto and B. Wegener. [Modular operator for null plane algebras in free fields](https://arxiv.org/pdf/2107.00039#page=20). Commun. Math. Phys. 395 (2022), 331–363. arXiv:2107.00039.

**[N1]** K.-H. Neeb. [Finite dimensional semigroups of unitary endomorphisms of standard subspaces](https://arxiv.org/pdf/1902.02266#page=7). Preprint (2019). arXiv:1902.02266.

**[N2]** K.-H. Neeb. [Semigroups in 3-graded Lie groups and endomorphisms of standard subspaces](https://arxiv.org/pdf/1912.13367#page=17). Kyoto J. Math. 62 (2022), 577–613. arXiv:1912.13367.

**[R]** R. C. Rashkov. [Higher-Dimensional Entropic Theorems from Modular Theory: Null Cuts, the Light Cone, and the Fixed-Point Values of the $F$- and $a$-Functions](https://arxiv.org/pdf/2612.28557#page=14). Preprint (2026). arXiv:2612.28557.

**[W]** H.-W. Wiesbrock. [Half-sided modular inclusions of von-Neumann-algebras](https://doi.org/10.1007/BF02098019). Commun. Math. Phys. 157 (1993), 83–92. Erratum, 184 (1997), 683–685.
