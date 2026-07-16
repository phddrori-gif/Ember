"""
Ember entry point

Run with:

python -m  assistant
"""

from assistant.core.assistant import Assistant

def main():

	assistant = Assistant()

	assistant.start()

if __name__ == "__main__":
	main()
