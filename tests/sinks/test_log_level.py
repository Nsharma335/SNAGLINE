# Copyright 2026 SNAGLINE contributors
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Regression tests for ``level`` validation in ConsoleSink and LoggingSink (#1105)."""

from __future__ import annotations

import logging

import pytest

from snagline.sinks.console import ConsoleSink
from snagline.sinks.logging_sink import LoggingSink


@pytest.mark.parametrize("sink_cls", [ConsoleSink, LoggingSink])
@pytest.mark.parametrize("bad_level", ["WARNING", True, False, -1, 1.5, None])
def test_sinks_reject_invalid_log_level(sink_cls, bad_level: object) -> None:
    with pytest.raises(ValueError, match="level must be a non-negative integer"):
        sink_cls(level=bad_level)


@pytest.mark.parametrize("sink_cls", [ConsoleSink, LoggingSink])
@pytest.mark.parametrize(
    "good_level",
    [logging.NOTSET, logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR],
)
def test_sinks_accept_valid_log_level(sink_cls, good_level: int) -> None:
    sink = sink_cls(level=good_level)
    assert sink._level == good_level
