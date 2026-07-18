"""
ember.ai.session
================

Conversation session management.

A Session represents the active interaction between a user and Ember.
It stores the dialogue history and, in future phases, will also track
retrieved memories, tool invocations, and model-specific context.

The session is intentionally lightweight. Long-term knowledge belongs
to the MemoryService rather than the session itself.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class Message:
    """
    Represents a single message exchanged during a conversation.

    Attributes
    ----------
    role:
        The sender of the message. Typical values are
        'system', 'user', 'assistant', or 'tool'.

    content:
        The textual content associated with the message.
    """

    role: str
    content: str


@dataclass(slots=True)
class Session:
    """
    Tracks the current conversation with Ember.

    This object only stores short-term dialogue history.
    Long-term information is managed separately by the
    MemoryService.
    """

    messages: list[Message] = field(default_factory=list)

    def add(
        self,
        role: str,
        content: str,
    ) -> None:
        """
        Append a new message to the conversation history.
        """

        self.messages.append(
            Message(
                role=role,
                content=content,
            )
        )

    def clear(self) -> None:
        """
        Remove all conversation history.
        """

        self.messages.clear()

    def history(self) -> list[Message]:
        """
        Return a copy of the current conversation.

        Returning a copy prevents callers from accidentally
        modifying the session state.
        """

        return list(self.messages)
