# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictInt
from typing import Any


class BaseCheckInApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseCheckInApi.subclasses = BaseCheckInApi.subclasses + (cls,)
    async def api_v1_bookings_booking_id_check_in_post(
        self,
        bookingId: StrictInt,
    ) -> None:
        ...
