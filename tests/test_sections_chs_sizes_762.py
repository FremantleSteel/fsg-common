"""tools#762 (8 Dec 2026): eight circular hollow sizes added to the section library.

The kg/m figures are published ones. Neighbours with no row stay unresolved."""
from __future__ import annotations

import math

import pytest

from fsg_common import sections

ADDED = [
    ("165.1CHS3", "CHS 165.1x3.0", 165.1, 3.0, 12.0),
    ("323.9CHS14.2", "323.9 CHS 14.2", 323.9, 14.2, 108.0),
    ("609.6CHS15.9", "CHS 609.6x15.9", 609.6, 15.9, 232.94),
    ("609.6CHS16", "609.6 CHS 16.0", 609.6, 16.0, 234.0),
    ("762CHS15.9", "762x15.9 CHS", 762.0, 15.9, 292.54),
    ("813CHS15.9", "813 CHS 15.9", 813.0, 15.9, 312.54),
    ("863.6CHS15.9", "863.6 CHS 15.9", 863.6, 15.9, 332.53),
    ("965CHS25.4", "965 CHS 25.4", 965.0, 25.4, 588.53),
]


@pytest.mark.parametrize("section_id, written, od, wall, mass", ADDED)
def test_an_added_size_resolves_with_its_published_mass(section_id, written, od, wall, mass):
    for text in (section_id, written):
        hit, _how = sections.resolve(text)
        assert hit is not None, text
        assert (hit.section_id, hit.mass_kg_per_m) == (section_id, mass), text
    # a typing slip in a figure would leave the plain tube formula behind
    assert mass == pytest.approx(math.pi * (od - wall) * wall * 7.85e-3, rel=0.01)


@pytest.mark.parametrize("written", ["609.6 CHS 14", "CHS 609.6x14.0", "965 CHS 20"])
def test_a_neighbour_with_no_row_stays_unresolved(written):
    hit, how = sections.resolve(written)
    assert (hit, how) == (None, "unresolved")
