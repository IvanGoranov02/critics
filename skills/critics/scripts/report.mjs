#!/usr/bin/env node
/*
Turns the result of a review into one self-contained HTML page.

  node report.mjs result.json report.html

result.json (everything except product, critics and findings is optional):
{
  "lang": "en",
  "product": "Luma Yoga, booking page",
  "decision": "Would you book here?",
  "date": "2026-12-25",
  "note": "One sentence that sums it up.",
  "critics": [{ "name": "Mila", "who": "Books on the bus, one hand free",
                "price": "€20/month + setup", "alternative": "Keep paper diary",
                "verdict": "no", "before": "no", "patience": 6, "left": 0,
                "leftAt": "Payment step: the price grew by 2 EUR",
                "change": "Show the full price on the first screen" }],
  "findings": [{ "title": "The price grows on the last step", "weight": "harm",
                 "where": "Payment, phone", "why": "...", "proof": "...", "fix": "...",
                 "by": ["Mila", "Viktor"], "status": "open", "shot": "shots/price.png" }],
  "rounds": [{ "name": "Round 1", "harm": 3, "block": 2, "fix": 6, "polish": 4 }],
  "coverage": {"small":"Emulated, booking blocked on review"},
  "checks": ["Home · broken link 2 HTTP 404"],
  "design": [{"criterion":"Primary action visible","status":"met","evidence":"Home, 430×932, action visible"}],
  "keep": ["..."], "unchecked": ["..."],
  "sources": [{ "title": "...", "url": "https://..." }],
  "labels": { "yes": "да" }
}
weight: harm | block | fix | polish     status: open | partly | fixed | rejected
verdict: yes | no     left: points of patience that remain, 0 means they walked away
labels: replaces any of the words below, for reports in another language
*/
import { readFileSync, writeFileSync, existsSync, realpathSync } from "node:fs";
import { dirname, extname, resolve, sep } from "node:path";

const [input, output = "report.html"] = process.argv.slice(2);
const fail = (message) => { console.error(message); process.exit(1); };
if (!input) fail("Usage: node report.mjs result.json [report.html]");

let d;
try { d = JSON.parse(readFileSync(input, "utf8")); } catch (e) { fail(`Cannot read ${input}: ${e.message}`); }

const WEIGHTS = ["harm", "block", "fix", "polish"];
const STATUSES = ["open", "partly", "fixed", "rejected"];
const problems = [];
if (!d.product) problems.push("product is missing");
if (!Array.isArray(d.critics) || !d.critics.length) problems.push("critics is empty");
if (!Array.isArray(d.findings)) problems.push("findings is missing");
for (const c of d.critics ?? []) {
  if (!c.name) problems.push("a critic has no name");
  if (!["yes", "no"].includes(c.verdict)) problems.push(`${c.name}: verdict must be yes or no`);
}
for (const f of d.findings ?? []) {
  if (!WEIGHTS.includes(f.weight)) problems.push(`"${f.title}": weight must be one of ${WEIGHTS.join(", ")}`);
  if (f.status && !STATUSES.includes(f.status)) problems.push(`"${f.title}": status must be one of ${STATUSES.join(", ")}`);
}
if (d.design !== undefined && (!Array.isArray(d.design) || d.design.length > 6 ||
    d.design.some((item) => !item || typeof item.criterion !== "string" || !item.criterion.trim()
      || !["met", "deviation", "unchecked"].includes(item.status)
      || typeof item.evidence !== "string" || !item.evidence.trim()))) {
  problems.push("design must contain at most six criterion/status/evidence observations");
}
if (problems.length) fail(problems.join("\n"));

const L = {
  coverage: "Coverage", unknown: "Unchecked",
  checks: "Automated observations", design: "Design contract observations",
  designMet: "Met", designDeviation: "Deviation", designUnchecked: "Unchecked", price: "Cost", alternative: "Alternative",
  title: "What the critics said", yes: "yes", no: "no", before: "before", walked: "Walked away",
  stayed: "Stayed", patience: "patience left", change: "Would change it", findings: "Findings",
  harm: "Untrue or harmful", block: "Blocks the decision", fix: "Should fix", polish: "Polish",
  open: "open", partly: "partly fixed", fixed: "fixed", rejected: "not accepted",
  where: "Where", why: "Why it matters", proof: "What happened", todo: "Fix", by: "Named by",
  rounds: "Findings round by round", keep: "Already good, keep it", unchecked: "Nobody checked",
  sources: "What the critics are based on",
  caveat: "The critics are invented people played by an AI. They find faults. They do not prove what real customers will do.",
  ...d.labels,
};
const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const MIME = { ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp" };
const picture = (path) => {
  if (!path) return "";
  const file = resolve(dirname(input), path), type = MIME[extname(file).toLowerCase()];
  if (!type || !existsSync(file) || !realpathSync(file).startsWith(realpathSync(dirname(input)) + sep)) { console.error(`Picture left out: ${path}`); return ""; }
  return `<img alt="" src="data:${type};base64,${readFileSync(file).toString("base64")}">`;
};
const link = (s) => /^https?:\/\//i.test(s.url ?? "") ? `<a href="${esc(s.url)}">${esc(s.title || s.url)}</a>` : esc(s.title);
const list = (title, items) => items?.length ? `<section><h2>${esc(title)}</h2><ul>${items.map((i) => `<li>${i}</li>`).join("")}</ul></section>` : "";

const matrix = {small:"320×568", large:"430×932", desktop:"1440×900", keyboard:"Keyboard", text200:"200% text"};
const coverage = Object.entries(matrix).map(([key, label]) =>
  esc(L[key] || label) + " · " + esc(d.coverage?.[key] || L.unknown));
const critic = (c) => {
  const total = Number(c.patience) || 0, left = Math.min(total, Math.max(0, Number(c.left) || 0));
  const dots = total ? `<p class="dots" role="img" aria-label="${left} / ${total} ${esc(L.patience)}">${Array.from({ length: total }, (_, i) => `<i class="${i < left ? "on" : ""}"></i>`).join("")}</p>` : "";
  const end = c.leftAt ? `<p><b>${esc(L.walked)}.</b> ${esc(c.leftAt)}</p>` : total && left ? `<p><b>${esc(L.stayed)}.</b> ${left} / ${total} ${esc(L.patience)}</p>` : "";
  return `<article class="critic"><header><h3>${esc(c.name)}</h3><strong class="${c.verdict}">${esc(L[c.verdict])}</strong></header>
<p class="who">${esc(c.who)}${c.before ? ` (${esc(L.before)}: ${esc(L[c.before] ?? c.before)})` : ""}</p>${dots}${end}${c.price || c.alternative ? `<dl>${row(L.price, c.price)}${row(L.alternative, c.alternative)}</dl>` : ""}${c.change ? `<p><b>${esc(L.change)}.</b> ${esc(c.change)}</p>` : ""}</article>`;
};
const row = (name, value) => value ? `<dt>${esc(name)}</dt><dd>${esc(value)}</dd>` : "";
const finding = (f) => `<details${["harm", "block"].includes(f.weight) && (f.status ?? "open") !== "fixed" ? " open" : ""}><summary><span>${esc(f.title)}</span><em>${esc(L[f.status ?? "open"])}</em></summary>
<div class="body"><dl>${row(L.where, f.where)}${row(L.why, f.why)}${row(L.proof, f.proof)}${row(L.todo, f.fix)}${row(L.by, f.by?.join(", "))}</dl>${picture(f.shot)}</div></details>`;
const groups = WEIGHTS.map((w) => [w, d.findings.filter((f) => f.weight === w)]).filter(([, l]) => l.length)
  .map(([w, l]) => `<h3 class="w">${esc(L[w])} <small>${l.length}</small></h3>${l.map(finding).join("")}`).join("");
const table = d.rounds?.length ? `<section><h2>${esc(L.rounds)}</h2><div class="scroll"><table><thead><tr><td></td>${WEIGHTS.map((w) => `<th scope="col">${esc(L[w])}</th>`).join("")}</tr></thead><tbody>${d.rounds.map((r) => `<tr><th scope="row">${esc(r.name)}</th>${WEIGHTS.map((w) => `<td>${esc(r[w] ?? 0)}</td>`).join("")}</tr>`).join("")}</tbody></table></div></section>` : "";

const html = `<!DOCTYPE html>
<html lang="${esc(d.lang || "en")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(L.title)}: ${esc(d.product)}</title><style>
:root{color-scheme:light dark;--bg:#f4f6f3;--fg:#17211c;--soft:#58655e;--line:#cfd8d2;--card:#fff;--yes:#0b6b45;--no:#b3261e}
@media(prefers-color-scheme:dark){:root{--bg:#121815;--fg:#e8eeea;--soft:#a0ada6;--line:#34403a;--card:#1a221e;--yes:#6fd3a5;--no:#ff9d93}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.55 system-ui,sans-serif}
main{max-width:60rem;margin:auto;padding:clamp(1.25rem,5vw,4rem) clamp(1rem,4vw,2rem);overflow-wrap:break-word}
h1{font-size:clamp(2rem,6vw,3.25rem);line-height:1.08;letter-spacing:-.02em;margin:0 0 .75rem;text-wrap:balance}
h2{font-size:1.5rem;margin:3rem 0 1rem}h3{margin:0;font-size:1.2rem}p{margin:.5rem 0 0}.lead{font-size:1.2rem;max-width:42rem}.who,.meta,small{color:var(--soft)}
.critics{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:1rem;margin-top:2.5rem}
.critic{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:1.1rem 1.25rem}.critic header{display:flex;justify-content:space-between;align-items:baseline;gap:1rem}
.critic strong{font-size:1.5rem;line-height:1}.yes{color:var(--yes)}.no{color:var(--no)}
.dots{display:flex;flex-wrap:wrap;gap:5px;margin:.8rem 0}.dots i{width:11px;height:11px;border-radius:50%;border:1.5px solid var(--soft)}.dots i.on{background:var(--fg);border-color:var(--fg)}
.w{margin:2rem 0 .5rem}details{border-top:1px solid var(--line)}details:last-of-type{border-bottom:1px solid var(--line)}
summary{cursor:pointer;padding:.85rem 0;display:flex;justify-content:space-between;gap:1rem;font-weight:600}summary::-webkit-details-marker{display:none}summary em{font-style:normal;font-weight:400;color:var(--soft);white-space:nowrap}
summary:focus-visible,a:focus-visible{outline:3px solid var(--yes);outline-offset:3px}.body{padding:0 0 1.25rem}dl{display:grid;grid-template-columns:9rem 1fr;gap:.35rem 1rem;margin:0}dt{color:var(--soft)}dd{margin:0}
img{max-width:100%;max-height:34rem;margin-top:1rem;border:1px solid var(--line);border-radius:8px}ul{padding-left:1.2rem;margin:0}li+li{margin-top:.35rem}a{color:inherit}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:.55rem 1rem .55rem 0;border-bottom:1px solid var(--line)}thead th{color:var(--soft);font-weight:400}
.caveat{margin-top:3rem;color:var(--soft)}@media(max-width:36rem){dl{display:block}dd{margin-bottom:.6rem}}@media print{details>*{display:block}}
</style></head><body><main>
<h1>${esc(d.product)}</h1><p class="lead">${esc(d.note || L.title)}</p><p class="meta">${[d.decision, d.date].filter(Boolean).map(esc).join(" · ")}</p>
<div class="critics">${d.critics.map(critic).join("")}</div>
<section><h2>${esc(L.findings)}</h2>${groups || "<p>0</p>"}</section>
${list(L.coverage, coverage)}
${list(L.checks, d.checks?.map(esc))}
${list(L.design, d.design?.map((item) => `<b>${esc(item.criterion)}</b> · ${esc({met:L.designMet,deviation:L.designDeviation,unchecked:L.designUnchecked}[item.status])} — ${esc(item.evidence)}`))}
${table}${list(L.keep, d.keep?.map(esc))}${list(L.unchecked, d.unchecked?.map(esc))}${list(L.sources, d.sources?.map(link))}
<p class="caveat">${esc(L.caveat)}</p><footer>Critics by iGoranov · <a href="https://igoranov.com" rel="noreferrer">igoranov.com</a></footer></main></body></html>`;
writeFileSync(output, html);
console.log(`Written ${output} (${Math.round(html.length / 1024)} KB)`);
