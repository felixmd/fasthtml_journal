from fasthtml.common import *

class JournalEntry:
    id: int
    datetime: str
    title: str
    contents: str

def get_db():
    db = database('data/journal.db')
    return db.create(JournalEntry, transform=True)
