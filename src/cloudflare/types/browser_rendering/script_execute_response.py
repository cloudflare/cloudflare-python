# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import TypeAlias

__all__ = ["ScriptExecuteResponse"]

ScriptExecuteResponse: TypeAlias = Union[
    Optional[str],
    Optional[float],
    Optional[bool],
    Optional[Dict[str, object]],
    Optional[List[Union[Optional[str], Optional[float], Optional[bool], Optional[Dict[str, object]]]]],
]
