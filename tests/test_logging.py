from ember.logging import get_logger


def test_logger():

    logger = get_logger(
        "test"
    )

    assert logger.name == "ember.test"
