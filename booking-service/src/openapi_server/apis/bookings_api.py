# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.bookings_api_base import BaseBookingsApi
import openapi_server.impl

from fastapi import (  # noqa: F401
    APIRouter,
    Body,
    Cookie,
    Depends,
    Form,
    Header,
    HTTPException,
    Path,
    Query,
    Response,
    Security,
    status,
)

from openapi_server.models.extra_models import TokenModel  # noqa: F401
from pydantic import StrictInt
from typing import Any
from openapi_server.models.booking import Booking
from openapi_server.models.create_booking_request import CreateBookingRequest


router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/api/v1/bookings",
    responses={
        201: {"model": Booking, "description": "Booking created"},
    },
    tags=["Bookings"],
    summary="Create workspace booking",
    response_model_by_alias=True,
)
async def api_v1_bookings_post(
    create_booking_request: CreateBookingRequest = Body(None, description=""),
) -> Booking:
    if not BaseBookingsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseBookingsApi.subclasses[0]().api_v1_bookings_post(create_booking_request)


@router.get(
    "/api/v1/bookings/{bookingId}",
    responses={
        200: {"model": Booking, "description": "Booking found"},
        404: {"description": "Booking not found"},
    },
    tags=["Bookings"],
    summary="Get booking by id",
    response_model_by_alias=True,
)
async def api_v1_bookings_booking_id_get(
    bookingId: StrictInt = Path(..., description=""),
) -> Booking:
    if not BaseBookingsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseBookingsApi.subclasses[0]().api_v1_bookings_booking_id_get(bookingId)
