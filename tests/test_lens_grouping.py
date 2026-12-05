"""Tests for lens-grouping robustness: JSON mode, string IDs, retry to N runs."""

import json

from pub_dialogue.access import AccessStage
from pub_dialogue.address import AddressStage

GOOD = json.dumps({"framing_lenses": [
    {"name": "A", "description": "d", "suggested_clusters": ["0", 1]},
    {"name": "B", "description": "d", "suggested_clusters": [2, 3]},
]})


class FlakyClient:
    """Returns broken JSON on the calls listed in ``fail_on``."""

    def __init__(self, fail_on=()):
        self.calls = 0
        self.fail_on = set(fail_on)
        self.kwargs = []

    def complete(self, messages, **kwargs):
        self.calls += 1
        self.kwargs.append(kwargs)
        if self.calls in self.fail_on:
            return '{"framing_lenses": [ truncated'
        return GOOD


def _run(client, n_runs=5):
    stage = AddressStage(access=AccessStage())
    exemplars = {i: {"size": 5} for i in range(4)}
    return stage.generate_lens_grouping_multi(exemplars, {}, 4, "concern", client, n_runs=n_runs)


def test_failed_runs_are_retried_until_n_succeed():
    client = FlakyClient(fail_on={2, 4})
    _head, info = _run(client)
    assert info["n_runs"] == 5
    assert client.calls == 7


def test_json_mode_requested_and_ids_coerced_to_int():
    client = FlakyClient()
    head, _ = _run(client, n_runs=1)
    assert client.kwargs[0]["response_format"] == {"type": "json_object"}
    assert head["framing_lenses"][0]["suggested_clusters"] == [0, 1]


def test_gives_up_after_twice_n_attempts():
    client = FlakyClient(fail_on=set(range(2, 100)))
    _head, info = _run(client, n_runs=3)
    assert client.calls == 6
    assert info["n_runs"] == 1


def test_assign_framing_lenses_loads_canonical(tmp_path, monkeypatch):
    """CIP-0013: committed canonical JSON wins over LLM / empty outputs."""
    import pub_dialogue.address as address_mod

    canonical = {
        "Lens A": {"description": "d", "cluster_ids": [0, 1]},
        "Lens B": {"description": "d", "cluster_ids": [2, 3]},
    }
    path = tmp_path / "lens_mapping_canonical_concern.json"
    path.write_text(json.dumps(canonical), encoding="utf-8")
    monkeypatch.setattr(
        address_mod, "canonical_lens_mapping_path", lambda kind: path
    )

    client = FlakyClient()
    stage = AddressStage(access=AccessStage())
    out = tmp_path / "outputs"
    out.mkdir()
    result = stage.assign_framing_lenses(
        {i: {"size": 1} for i in range(4)},
        {},
        4,
        "concern",
        out,
        client=client,
        n_lens_runs=1,
    )
    assert result == canonical
    assert client.calls == 0
    assert (out / "framing_lens_mappings.json").exists()


def test_extraction_char_cap_and_tech_stems():
    from pub_dialogue import address as address_mod

    assert address_mod.EXTRACTION_TEXT_CHAR_CAP >= 8000
    words = " ".join(address_mod.DEFAULT_TECH_WORDS)
    assert "nanotechnology" in words
    assert "do not pad to a quota" in address_mod.EXTRACTION_PROMPT
