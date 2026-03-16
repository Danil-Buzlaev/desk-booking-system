# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.check_in_api_base import BaseCheckInApi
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


router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/api/v1/bookings/{bookingId}/check-in",
    responses={
        200: {"description": "Check-in successful"},
    },
    tags=["Check-in"],
    summary="Check in to workspace",
    response_model_by_alias=True,
)
async def api_v1_bookings_booking_id_check_in_post(
    bookingId: StrictInt = Path(..., description=""),
) -> None:
    if not BaseCheckInApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseCheckInApi.subclasses[0]().api_v1_bookings_booking_id_check_in_post(bookingId)
