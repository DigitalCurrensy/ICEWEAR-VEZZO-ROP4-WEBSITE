#!/usr/bin/env bash
# Copy the public AIO.GEO files into the Vercel output and insert JSON-LD
# when the fetched page does not already carry it. Link guards in build.sh
# run before this script.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PUBLIC="${1:-${ROOT}/public}"

mkdir -p "${PUBLIC}"
cp "${ROOT}/robots.txt" "${PUBLIC}/robots.txt"
cp "${ROOT}/sitemap.xml" "${PUBLIC}/sitemap.xml"
cp "${ROOT}/llms.txt" "${PUBLIC}/llms.txt"
cp "${ROOT}/geo/album.jsonld" "${PUBLIC}/album.jsonld"

html="${PUBLIC}/index.html"
if [[ ! -f "${html}" ]]; then
  exit 0
fi
if grep -q 'application/ld+json' "${html}"; then
  exit 0
fi
if ! grep -q '</head>' "${html}"; then
  echo "assemble_public: index.html has no head element" >&2
  exit 1
fi

tmp="$(mktemp)"
awk -v ldfile="${ROOT}/geo/album.jsonld" '
  BEGIN {
    while ((getline line < ldfile) > 0) {
      ld = ld line "\n"
    }
    close(ldfile)
  }
  {
    if (!done && index($0, "</head>") > 0) {
      print "<script type=\"application/ld+json\">"
      printf "%s", ld
      print "</script>"
      done = 1
    }
    print
  }
' "${html}" > "${tmp}"
mv "${tmp}" "${html}"
