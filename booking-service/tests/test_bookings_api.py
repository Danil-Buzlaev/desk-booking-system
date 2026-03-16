# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import StrictInt  # noqa: F401
from typing import Any  # noqa: F401
from openapi_server.models.booking import Booking  # noqa: F401
from openapi_server.models.create_booking_request import CreateBookingRequest  # noqa: F401


def test_api_v1_bookings_post(client: TestClient):
    """Test case for api_v1_bookings_post

    Create workspace booking
    """
    create_booking_request = {"date":"2000-01-23","time_slot":"timeSlot","user_id":6,"workspace_id":0}

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/api/v1/bookings",
    #    headers=headers,
    #    json=create_booking_request,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_api_v1_bookings_booking_id_get(client: TestClient):
    """Test case for api_v1_bookings_booking_id_get

    Get booking by id
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/api/v1/bookings/{bookingId}".format(bookingId=56),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

