#!/usr/bin/env bash
# Corre el verificador oficial uliya-skill-kit (solo lectura, sin red) sobre el Skill.
# Uso: scripts/check-skill.sh [directorio-del-skill]   (por defecto: extortion-case-hub)
set -u
root="$(cd "$(dirname "$0")/.." && pwd)"
target="${1:-$root/design-v2/extortion-case-hub}"
out="$(node "$root/tools/uliya-skill-kit/scripts/check-skill.mjs" "$target")"
code=$?
printf '%s\n' "$out"
if command -v node >/dev/null 2>&1; then
  printf '%s' "$out" | node -e '
    let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{const r=JSON.parse(s);
    console.error(`\nEstado: ${r.status} | errores: ${r.summary.errors} | avisos: ${r.summary.warnings} | info: ${r.summary.info}`);
    for(const d of r.diagnostics.filter(d=>d.severity!=="info"))console.error(`${d.severity.toUpperCase()} ${d.code} ${d.file||""}${d.line?":"+d.line:""} - ${d.message}`);
    }catch(e){}})'
fi
exit $code
