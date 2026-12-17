from pyops_lab.health import check_disk_usage


def test_disk_usage_ok():
    result = check_disk_usage(40)
    assert result == "OK"


def test_disk_usage_warning():
    result = check_disk_usage(80)
    assert result == "WARNING"


def test_disk_usage_critical():
    result = check_disk_usage(95)
    assert result == "CRITICAL"