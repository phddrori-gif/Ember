from ember.commands import CommandRegistry



def test_command_registry():

    registry = CommandRegistry()


    class TestCommand:

        name = "test"


    registry.register(
        TestCommand()
    )


    assert registry.get(
        "test"
    ) is not None
