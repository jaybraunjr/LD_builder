from ld_builder import make_lipid_droplets


def test_count_and_bounds():
    droplets = make_lipid_droplets(10, bounds=(2, 3, 4), seed=1)
    assert len(droplets) == 10
    for droplet in droplets:
        assert 0 <= droplet.x <= 2
        assert 0 <= droplet.y <= 3
        assert 0 <= droplet.z <= 4


def test_reproducible_seed():
    first = make_lipid_droplets(3, seed=5)
    second = make_lipid_droplets(3, seed=5)
    assert first == second


def test_invalid_params():
    try:
        make_lipid_droplets(-1)
    except ValueError as exc:
        assert "count" in str(exc)
    else:
        raise AssertionError("Expected ValueError for negative count")
