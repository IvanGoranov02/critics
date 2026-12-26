#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
for mode in plugin copy codex; do
  export HOME="$tmp/$mode/home"
  export CLAUDE_CONFIG_DIR="$HOME/.claude" CODEX_HOME="$HOME/.codex"
  mkdir -p "$HOME/.claude" "$CODEX_HOME" "$tmp/$mode/project"
  cd "$tmp/$mode/project"
  git init -q
  case $mode in
    plugin)
      claude --version
      claude plugin validate "$root"
      claude plugin marketplace add "$root"
      claude plugin install critics@critics
      claude plugin list
      installed=$(find "$HOME/.claude/plugins/cache" -name SKILL.md -path '*/skills/critics/*' -print -quit)
      test -n "$installed"
      dir=$(dirname "$installed");;
    copy)
      mkdir -p "$HOME/.claude/skills"
      cp -R "$root/skills/critics" "$HOME/.claude/skills/"
      dir="$HOME/.claude/skills/critics"
      claude plugin validate "$HOME/.claude";;
    codex)
      codex --version
      cp -R "$root/skills" .
      cat "$root/adapters/AGENTS.md" >> AGENTS.md
      codex debug prompt-input 'Run Critics' > "$tmp/context.json"
      grep -q 'skills/critics/METHOD.md' "$tmp/context.json"
      dir=skills/critics;;
  esac
  diff -r -x __pycache__ "$root/skills/critics" "$dir"
  node "$dir/scripts/report.mjs" "$root/examples/yoga/result.json" report.html
  grep -q 'data:image/png' report.html
  echo "PASS $mode"
done
mkdir "$tmp/plain"
cp "$root/adapters/prompt.md" "$tmp/plain/"
cd "$tmp/plain"
for marker in '## METHOD.md' '## scripts/checks.js' '## references/limits.json' '## references/brief.md' '## references/minds.md' '## references/cast.md' '## references/research.md' '## references/ledger.md' '## references/safety.md' '## references/calibration.md' '## references/codegraph.md'; do
  grep -Fq "$marker" prompt.md
done
echo 'PASS plain prompt (offline content only)'
