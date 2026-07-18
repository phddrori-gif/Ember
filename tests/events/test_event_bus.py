from ember.events import EventBus, Event


class ExampleEvent(Event):
    pass



def test_event_bus():

    bus = EventBus()

    received = []


    def handler(event):

        received.append(event)



    bus.subscribe(
        ExampleEvent,
        handler
    )


    event = ExampleEvent()


    bus.publish(
        event
    )


    assert len(received) == 1
