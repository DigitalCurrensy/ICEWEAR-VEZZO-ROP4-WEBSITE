"""Fail closed on traction receipts until schema-house names this product.

Read-only pin of DciEventEnvelope v2.1:
repo DigitalCurrensy/schema-house
path docs/contracts/DciEventEnvelope.v2.1.schema.json
commit 1c9297325887cc9323528aff7cc9653964f78203
blob b7d6541726f00d71bfc2911024a447309be728d4

The same product enum was read on schema-house pull request 28 at 60f97cc859ca.
This module does not post anywhere. No ingest URL was verified.
"""

from __future__ import annotations

SCHEMA_COMMIT = "1c9297325887cc9323528aff7cc9653964f78203"
SCHEMA_BLOB = "b7d6541726f00d71bfc2911024a447309be728d4"
SCHEMA_PR_28 = "60f97cc859ca"

PRODUCT_ENUM = frozenset(
    {
        "hook",
        "clip",
        "got",
        "artist_geo",
        "sideline",
        "agent",
        "music",
        "sports",
        "checkout",
        "lake",
        "prompt_library",
        "concept_ledger",
        "workflow",
    }
)

THIS_PRODUCT = "icewear"

TRACTION_EVENTS = (
    "game_launch",
    "game_embed_blocked",
    "hero_listen_click",
    "dsp_click",
    "dsp_section_view",
    "gallery_open",
    "video_play",
    "video_complete",
    "video_carousel_select",
)

EXPORT_CLASSES = frozenset({"internal_only", "aggregate_ok", "external_ok"})


class EnvelopeRefused(RuntimeError):
    """The v2.1 contract refuses this receipt."""


def assert_product_in_enum(product: str) -> None:
    if product not in PRODUCT_ENUM:
        raise EnvelopeRefused(
            f"product {product!r} is not in DciEventEnvelope v2.1 at {SCHEMA_COMMIT}"
        )


def traction_return_blocked() -> None:
    """Icewear is not an envelope product. Do not emit a receipt."""

    assert_product_in_enum(THIS_PRODUCT)


def require_int_cents(value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise EnvelopeRefused("cents must be an integer")
    return value


def require_minor_export(subject_is_minor: bool, export_class: str) -> str:
    if export_class not in EXPORT_CLASSES:
        raise EnvelopeRefused(f"export_class {export_class!r} is not in the v2.1 enum")
    if subject_is_minor and export_class != "internal_only":
        raise EnvelopeRefused("subject_is_minor true requires export_class internal_only")
    return export_class
