# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import StrictInt  # noqa: F401
from typing import Any, List  # noqa: F401
from openapi_server.models.workspace import Workspace  # noqa: F401


def test_api_v1_workspaces_get(client: TestClient):
    """Test case for api_v1_workspaces_get

    Get list of workspaces
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/api/v1/workspaces",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_api_v1_workspaces_workspace_id_get(client: TestClient):
    """Test case for api_v1_workspaces_workspace_id_get

    Get workspace by id
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/api/v1/workspaces/{workspaceId}".format(workspaceId=56),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

