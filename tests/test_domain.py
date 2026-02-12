from shared.domain.logic import compute_work


def test_compute_work_deterministic():
    checksum1, digest1 = compute_work("abc", 100)
    checksum2, digest2 = compute_work("abc", 100)
    assert checksum1 == checksum2
    assert digest1 == digest2
