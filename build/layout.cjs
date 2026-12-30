// Turn a Pandoc HTML fragment into the self-contained edition and print layout.
// Input and output are in the caller's temporary build directory.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const katex = require("./katex/katex.min.js");
const read = name => fs.readFileSync(name, "utf8").replace(/\r\n?/g, "\n");
const vendor = name => path.join(__dirname, "katex", name);
const headings = [
  "中心定理", "並進と半側性", "先行研究と新規性", "輸送の構成",
  "レゾルベントの連続性", "モジュラー積の強収束", "等長半群", "モジュラー帯",
  "Schwarz–Pick 不等式", "形式領域と境界値", "基準切断の変更", "比較不能な切断",
  "共通不変コア", "ヌル並進と判定条件", "二つの反例", "参考文献"
];

function check(condition, message) {
  if (!condition) throw new Error(message);
}
check(katex.version === "0.16.22", "KaTeX version mismatch");
let src = read("source.html");
const author = src.match(/<p class="author">([^<"]+)<\/p>/);
check(author, "Missing author byline");
check(!src.includes("$") && !src.includes("<ol"), "Unexpected Markdown parsing");

let equations = 0;
function typeset(_, kind, body) {
  const eq = body.slice(2, -2).trim()
    .replace(/&#39;|&apos;/g, "'").replace(/&amp;/g, "&")
    .replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"');
  const displayMode = kind === "display";
  const html = katex.renderToString(eq, {
    displayMode, throwOnError: true, strict: false, output: "htmlAndMathml"
  });
  equations++;
  return displayMode ? '<div class="eq">' + html + '</div>' : html;
}
src = src.replace(/<span class="math (display|inline)">([\s\S]*?)<\/span>/g, typeset)
  .replace(/<p>(<div class="eq">.*?<\/div>)<\/p>/g, "$1");
check((src.match(/class="tag"/g) || []).length === 14, "Expected 14 equation numbers");

const pages = src.split(/<!--\s*page\s*-->/);
const toc = [];
check(pages.length === headings.length, "Unexpected number of page markers");
const article = pages.map((fragment, i) => {
  fragment = fragment.replace(/<h2[^>]*>(.*?)<\/h2>/g, (_, title) => {
    const id = "s" + (toc.length + 1);
    toc.push('<a href="#' + id + '">' + title + '</a>');
    return '<h2 id="' + id + '">' + title + '</h2>';
  });
  if (i === pages.length - 1) {
    fragment = fragment.replace(/<strong>\[([A-Za-z0-9]+)\]<\/strong>/g,
      '<strong id="ref-$1">[$1]</strong>');
  } else {
    fragment = fragment.replace(/\[(AZ|B|BGL|CTT|Da|K|L|Ma|MTW|N1|N2|R|W)(, [^\]]+)?\]/g,
      '<a class="cite" href="#ref-$1">[$1$2]</a>');
  }
  fragment = fragment.replace(/<strong>(定理 1|補題 [2-5]|系 [6-7])([^<]*)<\/strong>/g,
    '<strong class="theorem">$1$2</strong>');
  const folio = String(i + 1).padStart(2, "0") + '　/　' + pages.length;
  return '<section class="p' + (i + 1) + '"><header><b>GENERATOR III　 /　 PREPRINT</b><span>' +
    headings[i] + '</span></header><main>' + fragment +
    '</main><footer><span>リンドラー地平面　 /　 中点条件からの復元</span><b>' +
    folio + '</b></footer></section>';
}).join("\n");
check((article.match(/id="ref-/g) || []).length === 13, "Expected 13 references");

const css = read(vendor("katex.min.css"))
  .replace(/src:url\((fonts\/[^)]+\.woff2)\)[^}]+/g, (_, file) =>
    'src:url(data:font/woff2;base64,' + fs.readFileSync(vendor(file)).toString("base64") +
    ') format("woff2")') + "\n" + read(path.join(__dirname, "paper.css"));
check(!css.includes("url(fonts/") && css.includes("data:font"), "Font embedding failed");
const nav = '<nav><b>GENERATOR III</b><details><summary>目次</summary><div>' +
  toc.join("") + '</div></details></nav>';
// The print layout waits for fonts and shrinks each page only when needed.
const auto='<script>document.querySelector("nav").addEventListener("click",e=>{if(e.target.closest("a"))document.querySelector("details").open=false});window.addEventListener("load",async()=>{await document.fonts.ready;for(const s of document.querySelectorAll("section")){let m=s.querySelector("main"),f=s.querySelector("footer");if(f.offsetHeight===0)continue;let size=Number.parseFloat(getComputedStyle(m).fontSize);const bad=()=>m.getBoundingClientRect().bottom>f.getBoundingClientRect().top-17||m.scrollWidth>m.clientWidth+1;while(bad()&&size>12.25){size-=0.08;m.style.fontSize=size+"px";}}});</script>';
const out = '<!doctype html><html lang="ja"><head><meta charset="utf-8">' +
  '<meta name="author" content="' + author[1].trim() + '">' +
  '<meta name="viewport" content="width=device-width, initial-scale=1">' +
  '<title>Generator III　中点条件からの幾何学的モジュラー作用の復元</title><style>' +
  css + '</style></head><body>' + nav + article + auto + '</body></html>';
const license = "\n<!-- KaTeX\n" + read(vendor("LICENSE")) + "\n-->\n";
// Fix CRLF for the distributed HTML even on Unix hosts.
const offline = out.replace("</head>", () => license + "</head>").replace(/\n/g, "\r\n");
fs.writeFileSync("Generator-III-ja.html", offline);
fs.writeFileSync("print.html", out.replace("<body>", '<body class="printing">'));
console.log(equations, "math fragments,", pages.length, "pages,", toc.length, "sections");
