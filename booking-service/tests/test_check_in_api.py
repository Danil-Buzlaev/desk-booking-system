# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import StrictInt  # noqa: F401
from typing import Any  # noqa: F401


def test_api_v1_bookings_booking_id_check_in_post(client: TestClient):
    """Test case for api_v1_bookings_booking_id_check_in_post

    Check in to workspace
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/api/v1/bookings/{bookingId}/check-in".format(bookingId=56),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

