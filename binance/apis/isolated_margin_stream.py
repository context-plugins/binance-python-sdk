from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.close_a_listen_key_user_stream3_error import (
    CloseAListenKeyUserStream3ErrorBody,
    close_a_listen_key_user_stream3_error_mapper,
)
from ..errors.ping_keep_alive_a_listen_key_user_stream_error import (
    PingKeepAliveAListenKeyUserStreamErrorBody,
    ping_keep_alive_a_listen_key_user_stream_error_mapper,
)
from ..models.sapi_v1_user_data_stream_isolated_response import SapiV1UserDataStreamIsolatedResponse
from ..server.server import Server


class IsolatedMarginStream:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IsolatedMarginStreamWithRawResponse(client, server, auth)

    def close_a_listen_key_user_stream_3(
        self, *, listen_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Close out a user data stream.

        Weight: 1

        Args:
            listen_key: User websocket listen key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.close_a_listen_key_user_stream_3(
                listen_key=listen_key, request_options=request_options
            ),
        )

    def generate_a_listen_key_user_stream(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> SapiV1UserDataStreamIsolatedResponse:
        """Start a new user data stream. The stream will close after 60 minutes unless a keepalive is sent. If the
        account has an active ``listenKey``, that ``listenKey`` will be returned and its validity will be extended for
        60 minutes.

        Weight: 1

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Isolated margin listen key

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.generate_a_listen_key_user_stream(request_options=request_options))

    def ping_keep_alive_a_listen_key_user_stream(
        self, *, listen_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Keepalive a user data stream to prevent a time out. User data streams will close after 60 minutes. It's
        recommended to send a ping about every 30 minutes.

        Weight: 1

        Args:
            listen_key: User websocket listen key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.ping_keep_alive_a_listen_key_user_stream(
                listen_key=listen_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IsolatedMarginStreamWithRawResponse:
        return self._with_raw_response


class AsyncIsolatedMarginStream:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIsolatedMarginStreamWithRawResponse(client, server, auth)

    async def close_a_listen_key_user_stream_3(
        self, *, listen_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Close out a user data stream.

        Weight: 1

        Args:
            listen_key: User websocket listen key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.close_a_listen_key_user_stream_3(
                listen_key=listen_key, request_options=request_options
            ),
        )

    async def generate_a_listen_key_user_stream(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SapiV1UserDataStreamIsolatedResponse:
        """Start a new user data stream. The stream will close after 60 minutes unless a keepalive is sent. If the
        account has an active ``listenKey``, that ``listenKey`` will be returned and its validity will be extended for
        60 minutes.

        Weight: 1

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Isolated margin listen key

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.generate_a_listen_key_user_stream(request_options=request_options))

    async def ping_keep_alive_a_listen_key_user_stream(
        self, *, listen_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Keepalive a user data stream to prevent a time out. User data streams will close after 60 minutes. It's
        recommended to send a ping about every 30 minutes.

        Weight: 1

        Args:
            listen_key: User websocket listen key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.ping_keep_alive_a_listen_key_user_stream(
                listen_key=listen_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIsolatedMarginStreamWithRawResponse:
        return self._with_raw_response


class IsolatedMarginStreamWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def close_a_listen_key_user_stream_3(
        self, *, listen_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CloseAListenKeyUserStream3ErrorBody]:
        """Close out a user data stream.

        Weight: 1

        Args:
            listen_key: User websocket listen key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/sapi/v1/userDataStream/isolated"),
            query_params=[param[str | None]("listenKey", listen_key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=close_a_listen_key_user_stream3_error_mapper,
            request_options=request_options,
        )

    def generate_a_listen_key_user_stream(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SapiV1UserDataStreamIsolatedResponse, RawError]:
        """Start a new user data stream. The stream will close after 60 minutes unless a keepalive is sent. If the
        account has an active ``listenKey``, that ``listenKey`` will be returned and its validity will be extended for
        60 minutes.

        Weight: 1

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sapi/v1/userDataStream/isolated"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[SapiV1UserDataStreamIsolatedResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def ping_keep_alive_a_listen_key_user_stream(
        self, *, listen_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], PingKeepAliveAListenKeyUserStreamErrorBody]:
        """Keepalive a user data stream to prevent a time out. User data streams will close after 60 minutes. It's
        recommended to send a ping about every 30 minutes.

        Weight: 1

        Args:
            listen_key: User websocket listen key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/sapi/v1/userDataStream/isolated"),
            query_params=[param[str | None]("listenKey", listen_key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=ping_keep_alive_a_listen_key_user_stream_error_mapper,
            request_options=request_options,
        )


class AsyncIsolatedMarginStreamWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def close_a_listen_key_user_stream_3(
        self, *, listen_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CloseAListenKeyUserStream3ErrorBody]:
        """Close out a user data stream.

        Weight: 1

        Args:
            listen_key: User websocket listen key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/sapi/v1/userDataStream/isolated"),
            query_params=[param[str | None]("listenKey", listen_key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=close_a_listen_key_user_stream3_error_mapper,
            request_options=request_options,
        )

    async def generate_a_listen_key_user_stream(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SapiV1UserDataStreamIsolatedResponse, RawError]:
        """Start a new user data stream. The stream will close after 60 minutes unless a keepalive is sent. If the
        account has an active ``listenKey``, that ``listenKey`` will be returned and its validity will be extended for
        60 minutes.

        Weight: 1

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sapi/v1/userDataStream/isolated"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[SapiV1UserDataStreamIsolatedResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def ping_keep_alive_a_listen_key_user_stream(
        self, *, listen_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], PingKeepAliveAListenKeyUserStreamErrorBody]:
        """Keepalive a user data stream to prevent a time out. User data streams will close after 60 minutes. It's
        recommended to send a ping about every 30 minutes.

        Weight: 1

        Args:
            listen_key: User websocket listen key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/sapi/v1/userDataStream/isolated"),
            query_params=[param[str | None]("listenKey", listen_key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=ping_keep_alive_a_listen_key_user_stream_error_mapper,
            request_options=request_options,
        )
