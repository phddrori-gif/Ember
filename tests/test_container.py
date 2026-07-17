from ember.core.container import ServiceContainer



def test_container():

    container = ServiceContainer()


    container.register(
        "example",
        123
    )


    assert container.get(
        "example"
    ) == 123


    assert container.exists(
        "example"
    )
