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
                "moment": "For a critic who stayed: the worst moment",
                "change": "Show the full price on the first screen" }],
  "findings": [{ "title": "The price grows on the last step", "weight": "harm",
                 "where": "Payment, phone", "why": "...", "proof": "...", "fix": "...",
                 "by": ["Mila", "Viktor"], "status": "open", "shot": "shots/price.png",
                 "level": "reproduced", "decision": "only with level intended: its reference" }],
  "rounds": [{ "name": "Round 1", "harm": 3, "block": 2, "fix": 6, "polish": 4 }],
  "coverage": {"small":"Emulated, booking blocked on review"},
  "checks": ["Home · broken link 2 HTTP 404"],
  "keep": ["..."], "unchecked": ["..."],
  "sources": [{ "title": "...", "url": "https://..." }],
  "usage": [{ "name": "Mila", "model": "...", "actions": 28, "screenshots": 4, "tokens": 120000 }],
  "labels": { "yes": "да" }
}
weight: harm | block | fix | polish     status: open | partly | fixed | rejected
level: reproduced | traced | once | code | intended
       (done twice / seen once with its cause found in the code / seen once / read in the code / against a recorded decision)
verdict: yes | no | unfinished (stopped by the limit, not by the product)
left: points of patience that remain, 0 means they walked away
A finding with level intended goes into its own group: first when its weight is harm or block, last otherwise.
price: leave it out for an internal system that nobody buys
lang: "bg" brings its own words. labels: replaces any of the words below, for other languages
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
const LEVELS = ["reproduced", "traced", "once", "code", "intended"];
const problems = [];
if (!d.product) problems.push("product is missing");
if (!Array.isArray(d.critics) || !d.critics.length) problems.push("critics is empty");
if (!Array.isArray(d.findings)) problems.push("findings is missing");
for (const c of d.critics ?? []) {
  if (!c.name) problems.push("a critic has no name");
  if (!["yes", "no", "unfinished"].includes(c.verdict)) problems.push(`${c.name}: verdict must be yes, no or unfinished`);
}
for (const f of d.findings ?? []) {
  if (!WEIGHTS.includes(f.weight)) problems.push(`"${f.title}": weight must be one of ${WEIGHTS.join(", ")}`);
  if (f.status && !STATUSES.includes(f.status)) problems.push(`"${f.title}": status must be one of ${STATUSES.join(", ")}`);
  if (f.level && !LEVELS.includes(f.level)) problems.push(`"${f.title}": level must be one of ${LEVELS.join(", ")}`);
}
if (problems.length) fail(problems.join("\n"));

const LANGS = {
  bg: {
    coverage: "Какво е проверено", unknown: "Не е проверено",
    checks: "Автоматични проверки", price: "Цена", alternative: "Вместо това",
    title: "Какво казаха критиците", yes: "да", no: "не", before: "преди", walked: "Напусна",
    stayed: "Остана", patience: "останало търпение", change: "Какво би го променило", findings: "Находки",
    harm: "Вредно", block: "Спира решението", fix: "Да се поправи", polish: "Дребно",
    open: "отворено", partly: "частично", fixed: "поправено", rejected: "отпада",
    where: "Къде", why: "Защо е важно", proof: "Какво видяхме", todo: "Поправка", by: "Кой го каза",
    rounds: "По кръгове", keep: "Добро, да не се губи", unchecked: "Никой не е проверил",
    sources: "Източници",
    caveat: "Критиците са измислени хора, които играе AI. Намират грешки. Не доказват какво ще направят истинските потребители.",
    keyboard: "Клавиатура", text200: "Текст 200 %",
    reproduced: "повторена", traced: "видяна веднъж, причина в кода", once: "видяна веднъж", code: "прочетена в кода", intended: "срещу решение",
    decision: "Решение", moment: "Най-лошият момент", usage: "Колко струва", steps: "действия", captures: "снимки", tokens: "токена",
    unfinished: "не стигна", against: "Срещу записано решение: решава собственикът",
  },
};
const L = {
  coverage: "Coverage", unknown: "Unchecked",
  checks: "Automated observations", price: "Cost", alternative: "Alternative",
  title: "What the critics said", yes: "yes", no: "no", before: "before", walked: "Walked away",
  stayed: "Stayed", patience: "patience left", change: "Would change it", findings: "Findings",
  harm: "Untrue or harmful", block: "Blocks the decision", fix: "Should fix", polish: "Polish",
  open: "open", partly: "partly fixed", fixed: "fixed", rejected: "not accepted",
  where: "Where", why: "Why it matters", proof: "What happened", todo: "Fix", by: "Named by",
  rounds: "Findings round by round", keep: "Already good, keep it", unchecked: "Nobody checked",
  sources: "What the critics are based on",
  caveat: "The critics are invented people played by an AI. They find faults. They do not prove what real customers will do.",
  small: "320×568", large: "430×932", desktop: "1440×900", keyboard: "Keyboard", text200: "200% text",
  reproduced: "reproduced", traced: "seen once, cause in the code", once: "seen once", code: "read in the code", intended: "against a decision",
  decision: "Decision", moment: "Worst moment", usage: "What it cost", steps: "steps", captures: "captures", tokens: "tokens",
  unfinished: "did not finish", against: "Against a recorded decision: the owner decides",
  ...LANGS[d.lang],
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

const coverage = ["small", "large", "desktop", "keyboard", "text200"].map((key) =>
  esc(L[key]) + " · " + esc(d.coverage?.[key] || L.unknown));
const critic = (c) => {
  const total = Number(c.patience) || 0, left = Math.min(total, Math.max(0, Number(c.left) || 0));
  const dots = total ? `<p class="dots" role="img" aria-label="${left} / ${total} ${esc(L.patience)}">${Array.from({ length: total }, (_, i) => `<i class="${i < left ? "on" : ""}"></i>`).join("")}</p>` : "";
  const known = c.left !== undefined && c.left !== null;
  const walked = total && known ? left === 0 : Boolean(c.leftAt);
  const moment = c.moment || (!walked && c.leftAt) || "";
  const end = walked ? `<p><b>${esc(L.walked)}.</b> ${esc(c.leftAt)}</p>`
    : (total && left ? `<p><b>${esc(L.stayed)}.</b> ${left} / ${total} ${esc(L.patience)}</p>` : "") + (moment ? `<p><b>${esc(L.moment)}.</b> ${esc(moment)}</p>` : "");
  return `<article class="critic"><header><h3>${esc(c.name)}</h3><strong class="${c.verdict}">${esc(L[c.verdict])}</strong></header>
<p class="who">${esc(c.who)}${c.before ? ` (${esc(L.before)}: ${esc(L[c.before] ?? c.before)})` : ""}</p>${dots}${end}${c.price || c.alternative ? `<dl>${row(L.price, c.price)}${row(L.alternative, c.alternative)}</dl>` : ""}${c.change ? `<p><b>${esc(L.change)}.</b> ${esc(c.change)}</p>` : ""}</article>`;
};
const row = (name, value) => value ? `<dt>${esc(name)}</dt><dd>${esc(value)}</dd>` : "";
const finding = (f) => `<details${["harm", "block"].includes(f.weight) && (f.status ?? "open") !== "fixed" ? " open" : ""}><summary><span>${esc(f.title)}</span><em>${f.level ? esc(L[f.level === "intended" ? f.weight : f.level]) + " · " : ""}${esc(L[f.status ?? "open"])}</em></summary>
<div class="body"><dl>${row(L.where, f.where)}${row(L.why, f.why)}${row(L.proof, f.proof)}${row(L.todo, f.fix)}${row(L.decision, f.decision)}${row(L.by, f.by?.join(", "))}</dl>${picture(f.shot)}</div></details>`;
const group = (title, l) => l.length ? `<h3 class="w">${esc(title)} <small>${l.length}</small></h3>${l.map(finding).join("")}` : "";
const serious = (f) => ["harm", "block"].includes(f.weight);
const against = d.findings.filter((f) => f.level === "intended").sort((a, b) => WEIGHTS.indexOf(a.weight) - WEIGHTS.indexOf(b.weight));
const groups = group(L.against, against.filter(serious))
  + WEIGHTS.map((w) => group(L[w], d.findings.filter((f) => f.weight === w && f.level !== "intended"))).join("")
  + group(L.against, against.filter((f) => !serious(f)));
const table = d.rounds?.length ? `<section><h2>${esc(L.rounds)}</h2><div class="scroll"><table><thead><tr><td></td>${WEIGHTS.map((w) => `<th scope="col">${esc(L[w])}</th>`).join("")}</tr></thead><tbody>${d.rounds.map((r) => `<tr><th scope="row">${esc(r.name)}</th>${WEIGHTS.map((w) => `<td>${esc(r[w] ?? 0)}</td>`).join("")}</tr>`).join("")}</tbody></table></div></section>` : "";

const spent = (u) => esc([u.name, u.model, u.actions != null && `${u.actions} ${L.steps}`, u.screenshots != null && `${u.screenshots} ${L.captures}`,
  u.tokens != null && `${Number(u.tokens).toLocaleString("en-US").replace(/,/g, " ")} ${L.tokens}`].filter(Boolean).join(" · "));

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
${table}${list(L.keep, d.keep?.map(esc))}${list(L.unchecked, d.unchecked?.map(esc))}${list(L.sources, d.sources?.map(link))}${list(L.usage, d.usage?.map(spent))}
<p class="caveat">${esc(L.caveat)}</p><footer>Critics by iGoranov · <a href="https://igoranov.com" rel="noreferrer">igoranov.com</a></footer></main></body></html>`;
writeFileSync(output, html);
console.log(`Written ${output} (${Math.round(html.length / 1024)} KB)`);
