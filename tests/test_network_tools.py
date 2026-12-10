from unittest.mock import patch

from network_tools import check_host


def test_invalid_hostname():
    assert check_host("invalid host") == "Invalid hostname"


def test_empty_hostname():
    assert check_host("") == "Invalid hostname"


@patch("network_tools.subprocess.run")
def test_valid_hostname(mock_run):
    mock_run.return_value.stdout = "Ping successful"
    mock_run.return_value.stderr = ""
    assert check_host("localhost") == "Ping successful"
    assert mock_run.call_args.kwargs["shell"] is False


@patch("network_tools.subprocess.run")
def test_failed_ping(mock_run):
    mock_run.return_value.stdout = ""
    mock_run.return_value.stderr = "Host unreachable"
    assert check_host("localhost") == "Host unreachable"
