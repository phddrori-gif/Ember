from datetime import datetime


class MemoryService:

    """
    Persistent memory interface.
    """


    def __init__(
        self,
        database
    ):

        self.database = database

        self.initialize()



    def initialize(self):

        self.database.execute(
            """
            CREATE TABLE IF NOT EXISTS memories (

                id INTEGER PRIMARY KEY,

                content TEXT NOT NULL,

                created TEXT NOT NULL

            )
            """
        )



    def remember(
        self,
        content: str
    ):

        self.database.execute(
            """
            INSERT INTO memories
            (content, created)

            VALUES (?, ?)
            """,

            (
                content,
                datetime.now().isoformat()
            )
        )



    def recall(
        self,
        limit=10
    ):

        cursor = self.database.execute(
            """
            SELECT content, created

            FROM memories

            ORDER BY id DESC

            LIMIT ?
            """,

            (limit,)
        )


        return cursor.fetchall()
