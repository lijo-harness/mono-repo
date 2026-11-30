from monorepo_common import normalize_name


def test_normalize_name():
    assert normalize_name("  John   Doe  ") == "John Doe"
