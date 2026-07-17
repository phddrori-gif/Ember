from typing import Any


class ServiceContainer:
    """
    Stores and provides shared application services.

    Services are created once and injected
    into components that need them.
    """


    def __init__(self):

        self._services: dict[str, Any] = {}



    def register(
        self,
        name: str,
        service: Any
    ):

        if name in self._services:

            raise ValueError(
                f"Service '{name}' already exists"
            )


        self._services[name] = service



    def get(
        self,
        name: str
    ) -> Any:

        if name not in self._services:

            raise KeyError(
                f"Service '{name}' not found"
            )


        return self._services[name]



    def exists(
        self,
        name: str
    ) -> bool:

        return name in self._services



    def list_services(self):

        return list(
            self._services.keys()
        )
