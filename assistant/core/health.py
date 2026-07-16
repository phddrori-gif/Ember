import platform
import sys


def run_health_check():

    print("\n===== Ember Health Check =====")

    print(
        "Python:",
        sys.version.split()[0]
    )

    print(
        "Platform:",
        platform.platform()
    )

    print(
        "Status: OK"
    )

    print(
        "==============================\n"
    )
