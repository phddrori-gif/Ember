from typing import Type, TypeVar


T = TypeVar("T")


class ServiceContainer:
    """
    Type-based dependency injection container.
    """

    def __init__(self):
        self._services: dict[type, object] = {}


    def add(
        self,
        service: object
    ):
        """
        Register a service using its concrete type.
        """

        self._services[type(service)] = service



    def add_as(
        self,
        interface: type,
        service: object
    ):
        """
        Register a service under an interface.
        """

        self._services[interface] = service



    def get(
        self,
        service_type: Type[T]
    ) -> T | None:
        """
        Retrieve a service by type.
        """

        return self._services.get(service_type)



    def require(
        self,
        service_type: Type[T]
    ) -> T:
        """
        Retrieve a required service.

        Raises if missing.
        """

        service = self.get(service_type)

        if service is None:
            raise RuntimeError(
                f"Missing service: {service_type.__name__}"
            )

        return service



    def has(
        self,
        service_type: type
    ) -> bool:

        return service_type in self._services



    def all(self):
        return list(
            self._services.values()
        )
