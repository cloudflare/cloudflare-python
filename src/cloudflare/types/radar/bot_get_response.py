# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["BotGetResponse", "Bot"]


class Bot(BaseModel):
    access_level: Optional[str] = FieldInfo(alias="accessLevel", default=None)
    """
    Who can operate the bot: DIRECT bots reach origins under their own identity,
    while INTERMEDIARY bots forward requests on behalf of another agent or a person.
    """

    categories: List[str]
    """The categories of the bot."""

    category: str
    """The category of the bot. Deprecated: use `categories`."""

    content_use: Optional[str] = FieldInfo(alias="contentUse", default=None)
    """How the bot uses the content it fetches (e.g., immediate, reference or full)."""

    description: str
    """A summary for the bot (e.g., purpose)."""

    documentation_url: Optional[str] = FieldInfo(alias="documentationUrl", default=None)
    """The link to the bot documentation."""

    kind: str
    """The kind of the bot."""

    name: str
    """The name of the bot."""

    operator: str
    """The organization that owns and operates the bot."""

    operator_url: str = FieldInfo(alias="operatorUrl")
    """The link to the bot documentation. Deprecated: use `documentationUrl`."""

    operator_website_url: Optional[str] = FieldInfo(alias="operatorWebsiteUrl", default=None)
    """The link to the operator's website."""

    slug: str
    """A kebab-case identifier derived from the bot name."""

    user_agent_patterns: List[str] = FieldInfo(alias="userAgentPatterns")

    user_agents: List[str] = FieldInfo(alias="userAgents")

    signature_agent_url: Optional[str] = FieldInfo(alias="signatureAgentUrl", default=None)
    """
    The URL of the agent's [Web Bot Auth](https://blog.cloudflare.com/web-bot-auth/)
    resource. Null for bots not verified via request signature.
    """


class BotGetResponse(BaseModel):
    bot: Bot
