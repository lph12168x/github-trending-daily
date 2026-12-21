// GitHub 语言官方色表（与 HTML 报告 gen_today_v26.LANG_COLORS 同源，小程序端精简）
const LANG_COLORS = {
  Python: '#3572A5', TypeScript: '#3178C6', JavaScript: '#F1E05A', HTML: '#E34C26',
  CSS: '#563D7C', Rust: '#DEA584', Go: '#00ADD8', C: '#555555', 'C++': '#F34B7D',
  'C#': '#178600', Java: '#B07219', Swift: '#F05138', Kotlin: '#A97BFF',
  Dart: '#00B4AB', Ruby: '#701516', PHP: '#4F5D95', Shell: '#89E051',
  Lua: '#000080', Vue: '#41B883', 'Jupyter Notebook': '#DA5B0B', TeX: '#3D6117',
  Zig: '#EC915C', Markdown: '#083FA1', QML: '#44A51C', PLSQL: '#DAD8D8',
  Makefile: '#427819', Dockerfile: '#384D54', PowerShell: '#012456', CMake: '#DA3434',
  Nix: '#7E7EFF', Haskell: '#5E5086', Scala: '#C22D40', Elixir: '#6E4A7E',
  Clojure: '#DB5855', 'Objective-C': '#438EFF', Assembly: '#6E4C13', R: '#198CE7',
  MATLAB: '#E16737', Julia: '#A270BA', Perl: '#0298C3', Fortran: '#4D41B1',
  Vim Script: '#199F4B', 'Emacs Lisp': '#C065DB', HCL: '#844FBA', Verilog: '#B2B7F8',
  OCaml: '#3BE133', Erlang: '#B83998', 'F#': '#B845FC', Groovy: '#4298B8',
}

function langColor(lang) {
  if (!lang) return '#8B949E'
  return LANG_COLORS[lang] || '#8B949E'
}

function formatNumber(n) {
  if (n === null || n === undefined) return '—'
  return Number(n).toLocaleString('en-US')
}

function formatDateCN(dateStr) {
  if (!dateStr) return ''
  const parts = dateStr.split('-')
  if (parts.length !== 3) return dateStr
  return `${parts[0]}年${parseInt(parts[1], 10)}月${parseInt(parts[2], 10)}日`
}

module.exports = { LANG_COLORS, langColor, formatNumber, formatDateCN }
