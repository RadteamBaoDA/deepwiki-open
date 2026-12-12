from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field, field_validator

from api.schemas.base import RepoRequestBase


class RepoPrepareRequest(RepoRequestBase):
    """Request body for POST /repo/prepare (index warming). No chat messages."""


class WikiTaskRequest(RepoRequestBase):
    """Request body for POST /wiki/tasks, submitting a wiki-generation task."""

    owner: str
    repo: str
    comprehensive: bool = Field(True, description="Comprehensive vs concise wiki")
    engine: Literal["v1", "v2"] = Field("v1", description="Generation engine")
    wiki_type: Literal["comprehensive", "concise", "functional"] | None = Field(
        None, description="Wiki type; overrides comprehensive when set"
    )

    @property
    def repo_key(self) -> str:
        return f"{self.type}_{self.owner}_{self.repo}"

    @property
    def depth(self) -> str:
        if self.wiki_type in ("comprehensive", "concise"):
            return self.wiki_type
        return "comprehensive" if self.comprehensive else "concise"


class TaskStatus(str, Enum):
    PENDING = "pending"
    INDEXING = "indexing"
    UNDERSTANDING = "understanding"
    DETERMINING_STRUCTURE = "determining_structure"
    GENERATING = "generating"
    COMPLETED = "completed"
    FAILED = "failed"

    def is_terminal(self):
        return self in (TaskStatus.COMPLETED, TaskStatus.FAILED)


class WikiTaskSubmitResult(BaseModel):
    task_id: str
    status: TaskStatus | str
    created: bool = False
    joined: bool = False
    from_cache: bool = False

    @field_validator(
        "status",
        mode="before",
    )
    @classmethod
    def _status_validate(cls, value):
        if isinstance(value, str):
            return TaskStatus(value.lower())
        return value


class RepoInfo(BaseModel):
    owner: str
    repo: str
    type: str
    token: str | None = None
    localPath: str | None = None
    repoUrl: str | None = None
