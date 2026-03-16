# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictInt
from typing import Any, List
from openapi_server.models.workspace import Workspace


class BaseWorkspacesApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseWorkspacesApi.subclasses = BaseWorkspacesApi.subclasses + (cls,)
    async def api_v1_workspaces_get(
        self,
    ) -> List[Workspace]:
        ...


    async def api_v1_workspaces_workspace_id_get(
        self,
        workspaceId: StrictInt,
    ) -> Workspace:
        ...
