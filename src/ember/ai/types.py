from dataclasses import dataclass, field


@dataclass
class AIRequest:
    """
    Input provided to an AI provider.

    This keeps the provider interface stable while
    allowing Ember to add context later.
    """

    prompt: str

    context: list[dict] = field(
        default_factory=list
    )



@dataclass
class AIResponse:
    """
    Output returned from an AI provider.
    """

    text: str

    model: str = "unknown"
