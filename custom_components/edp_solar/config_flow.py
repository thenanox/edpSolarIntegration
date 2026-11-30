"""Configuration flow for EDP Solar."""

from __future__ import annotations

from homeassistant import config_entries
import voluptuous as vol

from .const import DOMAIN
from .oauth import OAuthError, build_authorization_url, exchange_callback


class EdpSolarConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle configuration for EDP Solar."""

    VERSION = 2

    def __init__(self) -> None:
        self._oauth_state: str | None = None
        self._pkce_verifier: str | None = None

    async def async_step_user(self, user_input=None):
        """Choose the account region."""
        if user_input is not None:
            if user_input["country"] == "ES":
                return await self.async_step_spanish_oauth()
            return await self.async_step_portugal()

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required("country", default="PT"): vol.In(
                        {"PT": "Portugal", "ES": "España"}
                    ),
                }
            ),
        )

    async def async_step_portugal(self, user_input=None):
        """Configure the original direct-login flow."""
        if user_input is not None:
            return self.async_create_entry(
                title=user_input["username"],
                data={
                    "auth_method": "password",
                    "country": "PT",
                    "username": user_input["username"],
                    "password": user_input["password"],
                },
            )

        return self.async_show_form(
            step_id="portugal",
            data_schema=vol.Schema(
                {vol.Required("username"): str, vol.Required("password"): str}
            ),
        )

    async def async_step_spanish_oauth(self, user_input=None):
        """Complete the browser OAuth flow used by Spanish accounts."""
        errors = {}
        if self._oauth_state is None or self._pkce_verifier is None:
            self._oauth_state, self._pkce_verifier, authorization_url = build_authorization_url()
        else:
            _, _, authorization_url = build_authorization_url(
                state=self._oauth_state, verifier=self._pkce_verifier
            )

        if user_input is not None:
            try:
                result = await self.hass.async_add_executor_job(
                    exchange_callback,
                    user_input["callback_url"],
                    self._oauth_state,
                    self._pkce_verifier,
                )
            except OAuthError:
                errors["base"] = "oauth_failed"
            else:
                return self.async_create_entry(
                    title="EDP Solar España",
                    data={
                        "auth_method": "oauth",
                        "country": "ES",
                        "refresh_token": result.refresh_token,
                        "cognito_username": result.cognito_username,
                    },
                )

        return self.async_show_form(
            step_id="spanish_oauth",
            data_schema=vol.Schema({vol.Required("callback_url"): str}),
            errors=errors,
            description_placeholders={"authorization_url": authorization_url},
        )
