import httpx

from orders.http import TransientStatusError, is_transient


def test_network_errors_and_transient_statuses_are_retried():
    response = httpx.Response(503)
    assert is_transient(TransientStatusError(response))
    assert is_transient(httpx.ConnectError("refused"))


def test_other_errors_are_not_retried():
    assert not is_transient(ValueError("bad input"))
