# Reproducing Generator III / 再現手順

## 1. Check the release / 配布ファイルの検証

For v1.0.3, download `rindler-generator-iii-v1.0.3.zip` and its companion `.zip.sha256` file from the [release](https://github.com/Riku-Tono/rindler-generator-iii/releases/tag/v1.0.3). Compare the archive digest with the companion file, then extract the ZIP. Use the folder containing `reproduce.py` as the working directory. The files in `paper/` can be read immediately.

リリースの再現用 ZIP と同名の末尾に `.sha256` が付いたファイルをダウンロードし、ハッシュ値を照合してから展開する。展開後は `reproduce.py` があるディレクトリで作業する。閲覧だけなら `paper/` 内の PDF と日本語 HTML をそのまま開ける。

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\rindler-generator-iii-v1.0.3.zip
```

```sh
python verify.py
```

Python 3.10+ is sufficient for this step. It validates the SHA-256 manifest, the 14 numbered equations and 13 reference keys, and runs exact rational checks on the scalar label transformations in Eqs. (3), (8) and (13). The median example in §8 gives an actual label of 1/2 and a prescribed label of 0. These checks cover finite examples. The analytic arguments about operators, convergence and positivity are in §§3–6 of the manuscript.

この検証は Python 3.10 以上の標準ライブラリで動く。ファイルごとの SHA-256、式番号の数、文献記号を確認し、式 (3)、(8)、(13) のラベル変換と §8 の中央値の反例を有理数で追試する。中央値の例では実際の像が 1/2、要求される像が 0 となる。作用素の強収束や正性などの証明は本文 §§3–6 にある。

## 2. Build / 組版

Both title pages credit **Riku Tono**. To include the author in the Japanese PDF properties as well, install PyMuPDF before building. Without it the visible author line is unchanged.

日英ともに表題下に **Riku Tono** と記載される。日本語 PDF の文書情報にも著者名を入れるには、組版前に PyMuPDF をインストールする。

```sh
python -m pip install PyMuPDF
```

| Output / 出力 | Tools / 使用ツール | Command / コマンド |
| --- | --- | --- |
| English PDF | [Tectonic](https://tectonic-typesetting.github.io/) | `python reproduce.py --target en` |
| 日本語 HTML | [Pandoc](https://pandoc.org/) + [Node.js](https://nodejs.org/) | `python reproduce.py --target html` |
| 日本語 HTML + PDF | Pandoc + Node.js + Chrome, Edge or Chromium + Japanese fonts | `python reproduce.py --target ja` |
| Both editions / 両版 | All of the above | `python reproduce.py` |

```sh
python reproduce.py --check
python reproduce.py
```

On systems that use `python3` or `py -3`, substitute that command for `python`. Executable paths can be set with the environment variables `TECTONIC`, `PANDOC`, `NODE` and `CHROME`. Tectonic may download TeX packages on the first build. With a populated cache, `python reproduce.py --offline` asks Tectonic to use only cached files. The KaTeX 0.16.22 runtime, CSS, fonts and license are bundled in [build/katex](build/katex/). No npm installation is needed.

実行環境に合わせて `python3` または `py -3` も使える。ツールの自動検出に失敗した場合は、上記の環境変数で実行ファイルのパスを指定する。初回は Tectonic の組版データ取得に通信が必要になる場合がある。キャッシュ作成後は `--offline` を指定できる。日本語版には KaTeX を同梱している。日本語フォントがない環境では、明朝体・ゴシック体のフォントを用意する。

- The English PDF uses `Generator-III.tex` and `Generator-III-references.tex`. The BibTeX file is supplied for reuse.
- The Japanese PDF is printed from the Markdown source using the HTML layout in `build/`. The included HTML is self-contained.
- The script writes into `dist/` and leaves the reference files in `paper/` untouched. If Poppler's `pdfinfo` is available, it checks the page counts automatically.

出力は `dist/` に作成し、配布版の `paper/` は変更しない。英語 PDF は 10 頁、日本語 PDF は 16 頁が基準。Poppler の `pdfinfo` があればページ数を自動確認する。

## 3. Optional comparison / 再生成物の比較

After building both editions, install [PyMuPDF](https://pymupdf.readthedocs.io/) in the same Python environment for this optional check.

```sh
python verify.py --compare
```

This compares the HTML byte for byte and the two PDFs page by page at 144 dpi. PDF metadata, including creation timestamps, can change on each run. Fonts, browser versions and TeX packages may change the layout on other systems. The reference build used Windows, Python 3.13, Tectonic 0.17, Pandoc 3.9.0.2, Node.js 24.24.0 and Chrome 159. The Japanese layout selects Cambria, Yu Mincho, Noto Sans JP and Yu Gothic where available.

この任意の検証には PyMuPDF が必要。HTML はバイト単位、PDF は各ページを 144 dpi で描画した画像で比較する。PDF の作成日時などは毎回変わるため、PDF ファイル自体のハッシュ一致は求めない。フォント、ブラウザーや TeX パッケージの版が異なる環境では、同じ原稿でもレンダリングに差が出ることがある。

## 4. Licenses / ライセンス

[LICENSE.md](LICENSE.md) lists the terms for each type of file. The ZIP includes the full texts of [CC BY 4.0](LICENSES/CC-BY-4.0.txt) for the papers and [MIT](LICENSES/MIT.txt) for the original code. Running `python verify.py` also checks the integrity of these three files.

ZIP には、論文に適用する CC BY 4.0 と著者作成のコードに適用する MIT の全文、および適用範囲を示す `LICENSE.md` を同梱しています。`python verify.py` でこの 3 ファイルも検証できます。
