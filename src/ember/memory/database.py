import sqlite3
from pathlib import Path


class Database:

    """
    SQLite database wrapper.
    """


    def __init__(
        self,
        path="data/ember.db"
    ):

        self.path = Path(path)

        self.path.parent.mkdir(
            exist_ok=True
        )


        self.connection = sqlite3.connect(
            self.path
        )


    def execute(
        self,
        query,
        parameters=()
    ):

        cursor = self.connection.cursor()

        cursor.execute(
            query,
            parameters
        )

        self.connection.commit()

        return cursor



    def close(self):

        self.connection.close()
