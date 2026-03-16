# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictInt
from typing import Any
from openapi_server.models.booking import Booking
from openapi_server.models.create_booking_request import CreateBookingRequest


class BaseBookingsApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseBookingsApi.subclasses = BaseBookingsApi.subclasses + (cls,)
    async def api_v1_bookings_post(
        self,
        create_booking_request: CreateBookingRequest,
    ) -> Booking:
        ...


    async def api_v1_bookings_booking_id_get(
        self,
        bookingId: StrictInt,
    ) -> Booking:
        ...
