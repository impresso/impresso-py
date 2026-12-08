from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.content_item import ContentItem
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    include_embeddings: Union[Unset, bool] = UNSET,
    include_user_access_rights: Union[Unset, bool] = False,
) -> Dict[str, Any]:
    params: Dict[str, Any] = {}

    params["include_embeddings"] = include_embeddings

    params["include_user_access_rights"] = include_user_access_rights

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": f"/content-items/{id}",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[ContentItem, Error]]:
    if response.status_code == HTTPStatus.OK:
        response_200 = ContentItem.from_dict(response.json())

        return response_200
    if response.status_code == HTTPStatus.UNAUTHORIZED:
        response_401 = Error.from_dict(response.json())

        return response_401
    if response.status_code == HTTPStatus.FORBIDDEN:
        response_403 = Error.from_dict(response.json())

        return response_403
    if response.status_code == HTTPStatus.NOT_FOUND:
        response_404 = Error.from_dict(response.json())

        return response_404
    if response.status_code == HTTPStatus.IM_A_TEAPOT:
        response_418 = Error.from_dict(response.json())

        return response_418
    if response.status_code == HTTPStatus.UNPROCESSABLE_CONTENT:
        response_422 = Error.from_dict(response.json())

        return response_422
    if response.status_code == HTTPStatus.TOO_MANY_REQUESTS:
        response_429 = Error.from_dict(response.json())

        return response_429
    if response.status_code == HTTPStatus.INTERNAL_SERVER_ERROR:
        response_500 = Error.from_dict(response.json())

        return response_500
    if response.status_code == HTTPStatus.SERVICE_UNAVAILABLE:
        response_503 = Error.from_dict(response.json())

        return response_503
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[ContentItem, Error]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    include_embeddings: Union[Unset, bool] = UNSET,
    include_user_access_rights: Union[Unset, bool] = False,
) -> Response[Union[ContentItem, Error]]:
    """Get a content item by its ID

    Args:
        id (str):
        include_embeddings (Union[Unset, bool]):
        include_user_access_rights (Union[Unset, bool]):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ContentItem, Error]]
    """

    kwargs = _get_kwargs(
        id=id,
        include_embeddings=include_embeddings,
        include_user_access_rights=include_user_access_rights,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    include_embeddings: Union[Unset, bool] = UNSET,
    include_user_access_rights: Union[Unset, bool] = False,
) -> Optional[Union[ContentItem, Error]]:
    """Get a content item by its ID

    Args:
        id (str):
        include_embeddings (Union[Unset, bool]):
        include_user_access_rights (Union[Unset, bool]):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ContentItem, Error]
    """

    return sync_detailed(
        id=id,
        client=client,
        include_embeddings=include_embeddings,
        include_user_access_rights=include_user_access_rights,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    include_embeddings: Union[Unset, bool] = UNSET,
    include_user_access_rights: Union[Unset, bool] = False,
) -> Response[Union[ContentItem, Error]]:
    """Get a content item by its ID

    Args:
        id (str):
        include_embeddings (Union[Unset, bool]):
        include_user_access_rights (Union[Unset, bool]):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ContentItem, Error]]
    """

    kwargs = _get_kwargs(
        id=id,
        include_embeddings=include_embeddings,
        include_user_access_rights=include_user_access_rights,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    include_embeddings: Union[Unset, bool] = UNSET,
    include_user_access_rights: Union[Unset, bool] = False,
) -> Optional[Union[ContentItem, Error]]:
    """Get a content item by its ID

    Args:
        id (str):
        include_embeddings (Union[Unset, bool]):
        include_user_access_rights (Union[Unset, bool]):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ContentItem, Error]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            include_embeddings=include_embeddings,
            include_user_access_rights=include_user_access_rights,
        )
    ).parsed
