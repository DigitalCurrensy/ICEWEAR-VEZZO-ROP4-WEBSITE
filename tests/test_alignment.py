"""Alignment locks for the campaign site. No network."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ledger.return_path import (  # noqa: E402
    PRODUCT_ENUM,
    TRACTION_EVENTS,
    EnvelopeRefused,
    assert_product_in_enum,
    require_int_cents,
    require_minor_export,
    traction_return_blocked,
)

EM = "\u2014"
EN = "\u2013"
NEW_FILES = (
    "AGENTS.md",
    "dci.manifest.json",
    "robots.txt",
    "sitemap.xml",
    "llms.txt",
    "geo/album.jsonld",
    "scripts/assemble_public.sh",
    "scripts/check.sh",
    "scripts/doctor.sh",
    "ledger/__init__.py",
    "ledger/return_path.py",
    "docs/s10b/2026-11-30.md",
    "docs/aio-geo/README.md",
    "docs/aio-geo/before-live-2026-11-30.json",
    "tests/test_alignment.py",
    "build.sh",
)
HOUSES = (
    "schema-house",
    "api-house",
    "data-house",
    "model-house",
    "media-house",
    "infra-house",
    "eval-house",
    "compliance-house",
    "gtm-house",
    "ui-house",
    "ux-house",
)


def _normalize(path: str) -> str:
    clean = path.replace("\\", "/").strip()
    return clean if clean.endswith("/") else clean + "/"


class LawAndManifestTests(unittest.TestCase):
    def test_law_block_names_this_repo(self) -> None:
        text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("<!-- DCI-LAW:BEGIN 2026-11-30 -->", text)
        self.assertIn("<!-- DCI-LAW:END -->", text)
        self.assertIn("DigitalCurrensy/ICEWEAR-VEZZO-ROP4-WEBSITE", text)
        self.assertIn("We do not sell LLM rankings.", text)

    def test_manifest_concept_and_not_used_pins(self) -> None:
        data = json.loads((ROOT / "dci.manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(data["concept_id"], 55)
        self.assertEqual(data["repo"], "DigitalCurrensy/ICEWEAR-VEZZO-ROP4-WEBSITE")
        self.assertEqual(data["vertical"], "campaign")
        self.assertFalse(data["pqc_tls_enabled"])
        self.assertTrue(data["rollback_command"].strip())
        self.assertEqual(set(data["houses"]), set(HOUSES))
        self.assertEqual(set(data["pinned_shas"]), set(HOUSES))
        for house in HOUSES:
            self.assertEqual(data["pinned_shas"][house], "not-used")
        self.assertTrue(data["note"].strip())
        self.assertTrue(data["ip_deposit"]["none_reason"].strip())
        self.assertNotIn("items", data["ip_deposit"])

    def test_lane_locks_do_not_overlap(self) -> None:
        locks = json.loads((ROOT / "dci.manifest.json").read_text(encoding="utf-8"))["lane_locks"]
        lanes = list(locks.items())
        for index, (lane_a, paths_a) in enumerate(lanes):
            for lane_b, paths_b in lanes[index + 1 :]:
                for path_a in paths_a:
                    prefix_a = _normalize(path_a)
                    for path_b in paths_b:
                        prefix_b = _normalize(path_b)
                        self.assertFalse(
                            prefix_a.startswith(prefix_b) or prefix_b.startswith(prefix_a),
                            f"{lane_a}:{path_a} overlaps {lane_b}:{path_b}",
                        )


class PublicSurfaceTests(unittest.TestCase):
    def test_robots_sitemap_and_llms(self) -> None:
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("User-agent: *", robots)
        self.assertIn("Allow: /", robots)
        self.assertIn("User-agent: GPTBot", robots)
        self.assertIn("Sitemap: https://richoffpints.com/sitemap.xml", robots)
        self.assertNotIn("Disallow: /", robots)
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://richoffpints.com/", sitemap)
        llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertIn("does not sell LLM rankings", llms)
        self.assertIn("Private personal records are not on this site.", llms)

    def test_jsonld_matches_page_facts(self) -> None:
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        data = json.loads((ROOT / "geo/album.jsonld").read_text(encoding="utf-8"))
        types = {node["@type"] for node in data["@graph"]}
        self.assertEqual(types, {"WebSite", "Organization", "MusicAlbum", "VideoGame"})
        album = next(node for node in data["@graph"] if node["@type"] == "MusicAlbum")
        self.assertIn(album["name"], page)
        self.assertIn(album["byArtist"]["name"], page)
        self.assertIn(album["image"], page)
        for url in album["byArtist"]["sameAs"]:
            self.assertIn(url, page)
        game = next(node for node in data["@graph"] if node["@type"] == "VideoGame")
        self.assertIn(game["url"], page)
        self.assertIn("Free to play", page)
        self.assertIn("No signup", page)
        self.assertNotIn("numTracks", json.dumps(data))
        self.assertNotIn("datePublished", json.dumps(data))

    def test_build_assembles_after_guards(self) -> None:
        build = (ROOT / "build.sh").read_text(encoding="utf-8")
        self.assertLess(build.rfind('test "$(count'), build.find("assemble_public.sh"))
        self.assertIn("OK: guards passed", build)
        self.assertNotIn(EM, build)
        self.assertNotIn(EN, build)

    def test_assemble_inserts_jsonld(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            public = Path(tmp)
            html = public / "index.html"
            html.write_text(
                "<!doctype html><html><head><title>ROP 4</title></head><body>keep</body></html>\n",
                encoding="utf-8",
            )
            subprocess.check_call(
                ["bash", str(ROOT / "scripts/assemble_public.sh"), str(public)],
                cwd=ROOT,
            )
            text = html.read_text(encoding="utf-8")
            self.assertIn("keep", text)
            self.assertEqual(text.count("application/ld+json"), 1)
            start = text.index('<script type="application/ld+json">') + len(
                '<script type="application/ld+json">'
            )
            end = text.index("</script>", start)
            parsed = json.loads(text[start:end])
            self.assertEqual(parsed["@context"], "https://schema.org")
            self.assertTrue((public / "robots.txt").is_file())
            self.assertTrue((public / "sitemap.xml").is_file())
            self.assertTrue((public / "llms.txt").is_file())
            self.assertTrue((public / "album.jsonld").is_file())


class SafetyTests(unittest.TestCase):
    def test_new_files_have_no_typographic_dashes(self) -> None:
        for rel in NEW_FILES:
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertNotIn(EM, text, rel)
            self.assertNotIn(EN, text, rel)

    def _scanned_files(self) -> list[Path]:
        skip = {ROOT / "tests" / "test_alignment.py"}
        found: list[Path] = []
        for path in ROOT.rglob("*"):
            if not path.is_file() or path in skip:
                continue
            if any(part in {".git", "public", "__pycache__"} for part in path.parts):
                continue
            if path.suffix.lower() not in {".py", ".html", ".sh", ".json", ".md", ".txt", ".example"}:
                continue
            found.append(path)
        return found

    def test_no_auth_vendor_in_code(self) -> None:
        banned = ("better-auth", "next-auth", "@clerk/", "auth0", "clerk-js")
        for path in self._scanned_files():
            if path.name == "AGENTS.md":
                continue
            lowered = path.read_text(encoding="utf-8").lower()
            for token in banned:
                self.assertNotIn(token, lowered, f"{path} contains {token}")

    def test_no_aubrei_record_and_no_live_stripe(self) -> None:
        private_name = "Au" + "brei"
        for path in self._scanned_files():
            text = path.read_text(encoding="utf-8")
            self.assertNotIn(private_name, text, str(path))
            self.assertNotIn(private_name.lower(), text, str(path))
            self.assertNotIn("STRIPE_LIVE_ENABLED", text, str(path))
            self.assertNotIn("sk_live_", text, str(path))


class ReturnPathTests(unittest.TestCase):
    def test_icewear_is_not_an_envelope_product(self) -> None:
        self.assertNotIn("icewear", PRODUCT_ENUM)
        self.assertIn("hook", PRODUCT_ENUM)
        self.assertIn("clip", PRODUCT_ENUM)
        with self.assertRaises(EnvelopeRefused):
            traction_return_blocked()
        assert_product_in_enum("music")

    def test_cents_and_minor_export(self) -> None:
        self.assertEqual(require_int_cents(0), 0)
        self.assertEqual(require_int_cents(1500), 1500)
        with self.assertRaises(EnvelopeRefused):
            require_int_cents(True)
        with self.assertRaises(EnvelopeRefused):
            require_int_cents(1.5)
        self.assertEqual(require_minor_export(True, "internal_only"), "internal_only")
        self.assertEqual(require_minor_export(False, "external_ok"), "external_ok")
        with self.assertRaises(EnvelopeRefused):
            require_minor_export(True, "external_ok")
        with self.assertRaises(EnvelopeRefused):
            require_minor_export(True, "aggregate_ok")

    def test_traction_names_are_on_the_page(self) -> None:
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        for name in TRACTION_EVENTS:
            self.assertIn(name, page)


if __name__ == "__main__":
    unittest.main()
