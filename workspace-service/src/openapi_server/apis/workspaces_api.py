# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.workspaces_api_base import BaseWorkspacesApi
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
from typing import Any, List
from openapi_server.models.workspace import Workspace


router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.get(
    "/api/v1/workspaces",
    responses={
        200: {"model": List[Workspace], "description": "Workspace list"},
    },
    tags=["Workspaces"],
    summary="Get list of workspaces",
    response_model_by_alias=True,
)
async def api_v1_workspaces_get(
) -> List[Workspace]:
    if not BaseWorkspacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseWorkspacesApi.subclasses[0]().api_v1_workspaces_get()


@router.get(
    "/api/v1/workspaces/{workspaceId}",
    responses={
        200: {"model": Workspace, "description": "Workspace found"},
        404: {"description": "Workspace not found"},
    },
    tags=["Workspaces"],
    summary="Get workspace by id",
    response_model_by_alias=True,
)
async def api_v1_workspaces_workspace_id_get(
    workspaceId: StrictInt = Path(..., description=""),
) -> Workspace:
    if not BaseWorkspacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseWorkspacesApi.subclasses[0]().api_v1_workspaces_workspace_id_get(workspaceId)
