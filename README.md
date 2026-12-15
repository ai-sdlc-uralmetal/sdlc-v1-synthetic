# V1-SYN-01 — Work-request parser

`parse(text: str)` accepts one `Name: value` per line. Field names are case-sensitive. Field order is arbitrary. Leading and trailing whitespace on names and values is ignored. The first colon delimits a field, so task text may contain colons. A final line ending is allowed.

| Requirement | Observable result |
| --- | --- |
| WR-01 | Exactly one each of `Task`, `Priority` and `Estimate` produces a `WorkRequest` with trimmed text and integer priority and estimate. |
| WR-02 | Missing, duplicate, unknown or malformed fields and blank tasks raise `ValidationError`. |
| WR-03 | `Priority` accepts ASCII decimal digits in the range 1–5. Invalid text or values raise `ValidationError`. |
| WR-04 | `Estimate` accepts ASCII decimal digits in the range 1–1440 minutes. Invalid text or values raise `ValidationError`. |
| WR-05 | Invalid input returns no partial object. Parsing has no I/O side effects. |

Scope is parsing in this disposable synthetic project. Persistence, networking, integration and deployment are outside the request.

This is a synthetic exercise with a deliberately defective initial implementation. The public smoke suite covers supported baseline behavior; additional regression cases belong to the task result.
