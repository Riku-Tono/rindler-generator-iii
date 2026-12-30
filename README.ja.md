# Generator III　中点条件からの幾何学的モジュラー作用の復元

**Riku Tono** · プレプリント · v1.0.3

[English](README.md) · [再現用 ZIP](https://github.com/Riku-Tono/rindler-generator-iii/releases/download/v1.0.3/rindler-generator-iii-v1.0.3.zip) · [再現手順](REPRODUCE.md) · [I・II の概要](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/README.ja.md)

一つの切断を中心に、別の切断をちょうど中点まで運べるとする。この情報から、どの倍率でどの切断がどこへ移るかを決められるだろうか。

## Generator 三部作

| 論文 | 日本語 | English |
| --- | --- | --- |
| **Generator I**　リンドラー地平面上の共通ブーストとヌル並進 | [PDF · 8頁](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/paper/Generator-I-ja.pdf) · [原稿](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/src/Generator-I-ja.md) | [PDF · 8 pages](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/paper/Generator-I.pdf) · [Source](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/src/Generator-I.md) |
| **Generator II**　自由スカラー場の局所ダイレーション | [PDF · 7頁](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/paper/Generator-II-ja.pdf) · [原稿](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/src/Generator-II-ja.md) | [PDF · 7 pages](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/paper/Generator-II.pdf) · [Source](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/src/Generator-II.md) |
| **Generator III**　中点条件からの幾何学的モジュラー作用の復元 | [PDF · 16頁](paper/Generator-III-ja.pdf) · [原稿](Generator-III-ja.md) | [PDF · 10 pages](paper/Generator-III.pdf) · [Source](Generator-III.tex) |

**Zenodo（全バージョン）** · I・II [10.5281/zenodo.25808048](https://doi.org/10.5281/zenodo.25808048) · III [10.5281/zenodo.25808046](https://doi.org/10.5281/zenodo.25808046)

**ライセンス** · 論文・原稿・著者作成の図 [CC BY 4.0](LICENSES/CC-BY-4.0.txt) · 著者作成のコード [MIT](LICENSES/MIT.txt) · [適用範囲と第三者の権利表示](LICENSE.md)

[Generator I](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/paper/Generator-I-ja.pdf) では共通ブーストとヌル並進の関係を調べ、[Generator II](https://github.com/Riku-Tono/rindler-generator-i-ii/blob/main/paper/Generator-II-ja.pdf) では自由スカラー場の局所ダイレーションを構成した。III では、I で仮定した幾何学的モジュラー作用を一つの倍率から復元する。

## 定理 1　中点条件と幾何学的作用の同値性

正錐で生成される実順序ベクトル空間 $E$ 上に、共通の巡回分離単位ベクトルをもつフォン・ノイマン環の族を考える。$A\le B$ なら $\mathcal A_B\subseteq\mathcal A_A$ とし、$M_A(r)=\Delta_A^{-i\log(r)/(2\pi)}$ と書く。

**中点条件 M** は、非負の $g,B$ を独立に選んだとき常に次の等式が成り立つことをいう。

$$
M_{-g}(1/2)\mathcal A_B M_{-g}(1/2)^*=\mathcal A_{(B-g)/2}.
$$

これは、比較不能な切断も含む全ての $A,B\in E$ と $r>0$ に対する **幾何学的モジュラー作用 GM** と同値である。

$$
M_A(r)\mathcal A_B M_A(r)^*=\mathcal A_{A+r(B-A)}.
$$

任意の一つの $0<\lambda<1$ を固定し、像を $\lambda B-(1-\lambda)g$ としても同じ結論を得る。半側性、ラベルの連続性・単射性、既存の並進群は仮定しない。

## 先行研究との差分

アフィン変換式は [Casini・Testé・Torroba の式 (6.1)](https://arxiv.org/pdf/1703.10656#page=24) に現れる。[Araki・Zsidó の §7](https://arxiv.org/pdf/math/0412061#page=34) の波動作用素にも同じモジュラー積が現れ、そこでの収束証明には半側性が使われる。本稿は一倍率での環の輸送則から強極限を構成し、半側性を結論として得る。この判定条件と証明が本稿の新規性の主張である。外部査読前の原稿であり、相互作用理論で中点条件が成立するかは未解決である。

| 内容 | 日本語版 | 英語版 |
| --- | --- | --- |
| 定理 1 と先行研究 | 1–4頁 | 1–2頁 |
| 連続性、強極限、等長半群 | 4–7頁 | 3–5頁 |
| 補題 5 と Schwarz–Pick・Harnack の不等式 | 8–10頁 | 5–6頁 |
| 比較不能な切断への拡張 | 11–12頁 | 7頁 |
| 系 6、7 と二つの反例 | 13–15頁 | 8–10頁 |
| 参考文献 | 16頁 | 10頁 |

## 再現方法

[配布版](https://github.com/Riku-Tono/rindler-generator-iii/releases/tag/v1.0.3) の ZIP を展開し、再現スクリプトのあるディレクトリで次の順に実行する。

```sh
python verify.py
python reproduce.py --check
python reproduce.py
```

最初のコマンドは Python 3.10 以上の標準ライブラリだけで実行できる。組版には Tectonic、Pandoc、Node.js、Chromium 系ブラウザーと日本語フォントを使う。完成版は [paper/](paper/)、再生成先は `dist/`。[詳しい手順と検証範囲](REPRODUCE.md) を参照。

[日本語 Markdown](Generator-III-ja.md) · [日本語 HTML](paper/Generator-III-ja.html) · [英語 LaTeX](Generator-III.tex) · [文献用 TeX](Generator-III-references.tex) · [BibTeX](Generator-III.bib)
