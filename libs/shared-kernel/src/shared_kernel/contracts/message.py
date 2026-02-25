from dataclasses import dataclass


@dataclass(slots=True)
class IntegrationEvent:
    event_name: str
    payload: dict
