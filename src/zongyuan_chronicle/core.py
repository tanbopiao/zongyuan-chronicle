"""宗源编年史核心算子：时序记事册。铭文：编年有序，事件不湮。"""
from __future__ import annotations
from typing import Any, Dict, List

_ANNALS: List[Dict[str, Any]] = []


def chronicle(title: str, detail: str, at: int) -> Dict[str, Any]:
    """记事：事件按时序入册，追加不改。"""
    entry = {"title": title, "detail": detail, "at": int(at), "seq": len(_ANNALS) + 1}
    _ANNALS.append(entry)
    return {"ok": True, "seq": entry["seq"]}


def timeline(since: int = 0, until: int = 0, limit: int = 0) -> List[Dict[str, Any]]:
    """取事：按起止期取事，时间序返回；查不到如实说空。"""
    hits = [dict(e) for e in _ANNALS if e["at"] >= since and (until == 0 or e["at"] <= until)]
    return hits[-limit:] if limit else hits


def annal() -> Dict[str, Any]:
    """编年摘要：按序归并，首尾事件与总量。"""
    if not _ANNALS:
        return {"total": 0, "first": None, "last": None}
    return {"total": len(_ANNALS), "first": _ANNALS[0]["title"], "last": _ANNALS[-1]["title"]}


DISPATCH = {"chronicle": chronicle, "timeline": timeline, "annal": annal}
TOOLS_META = {
    "chronicle": {"desc": "事件按序入册（追加不改）", "schema": {"type": "object", "properties": {"title": {"type": "string"}, "detail": {"type": "string"}, "at": {"type": "integer"}}, "required": ["title", "detail", "at"]}},
    "timeline": {"desc": "按起止期取事（时间序）", "schema": {"type": "object", "properties": {"since": {"type": "integer"}, "until": {"type": "integer"}, "limit": {"type": "integer"}}}},
    "annal": {"desc": "编年摘要（首尾与总量）", "schema": {"type": "object", "properties": {}}},
}
