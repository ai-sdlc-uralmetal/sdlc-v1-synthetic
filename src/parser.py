"""V1-SYN-01 baseline work-request parser with one seeded defect."""

from dataclasses import dataclass
import re


class ValidationError(ValueError):
    """The public error for an invalid work request."""


@dataclass(frozen=True)
class WorkRequest:
    task: str
    priority: int
    estimate: int


def _decimal(value):
    if re.fullmatch(r"[0-9]+", value) is None:
        raise ValidationError("invalid decimal")
    try:
        return int(value.lstrip("0") or "0")
    except ValueError as error:
        raise ValidationError("invalid decimal") from error


def parse(text):
    if not isinstance(text, str):
        raise ValidationError("work request must be a string")
    fields = {}
    for line in text.splitlines():
        name, separator, value = line.partition(":")
        name, value = name.strip(), value.strip()
        if not separator or name not in {"Task", "Priority", "Estimate"} or name in fields:
            raise ValidationError("invalid field")
        fields[name] = value
    if set(fields) != {"Task", "Priority", "Estimate"} or not fields["Task"]:
        raise ValidationError("missing field or empty task")
    priority = _decimal(fields["Priority"])
    estimate = _decimal(fields["Estimate"])
    if not (1 <= priority <= 5 and 1 <= estimate <= 1440):
        raise ValidationError("value out of range")
    return WorkRequest(fields["Task"], priority, estimate)
