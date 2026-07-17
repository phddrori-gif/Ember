from ember.events import EventBus



def test_event_bus():

    bus = EventBus()

    received = []


    def handler(event):

        received.append(
            event.data
        )


    bus.subscribe(
        "test.event",
        handler
    )


    bus.publish(
        "test.event",
        "hello"
    )


    assert received == [
        "hello"
    ]



def test_listener_count():

    bus = EventBus()


    bus.subscribe(
        "camera.frame",
        lambda event: None
    )


    assert bus.listener_count(
        "camera.frame"
    ) == 1
