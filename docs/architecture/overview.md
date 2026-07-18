# Ember Architecture

## Philosophy

Ember is a modular, offline-first AI assistant designed to run on edge
hardware such as the Raspberry Pi 5.

The project emphasizes:

- Offline operation
- Privacy
- Extensibility
- Hardware abstraction
- Maintainability

---

## Core Principles

Everything is a Service.

Everything communicates through Events.

Everything is replaceable.

The AI runtime never talks directly to hardware.

Hardware never talks directly to the LLM.

Memory is independent of the language model.

Plugins provide capabilities rather than business logic.
