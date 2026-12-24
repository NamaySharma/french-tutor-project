"""The 7 test requests, typos kept. Used only by run.py, never put in a prompt.

minutes_available is used by the code checks only. None means the request gives no time,
so the planners should plan DEFAULT_MINUTES (30).
"""

REQUESTS = [
    {"id": 1, "kind": "normal", "text": "Let's start today's session", "minutes_available": None},
    {"id": 2, "kind": "normal", "text": "I have only 10 mins today", "minutes_available": 10},
    {"id": 3, "kind": "normal", "text": "I missed the entirety of last week", "minutes_available": None},
    {"id": 4, "kind": "normal", "text": "I didn't understaand how to write etre conjugation", "minutes_available": None},
    {"id": 5, "kind": "messy", "text": "I want to skip to passe compose", "minutes_available": None},
    {"id": 6, "kind": "messy", "text": "why is du used to signify less?", "minutes_available": None},
    {"id": 7, "kind": "messy", "text": "I have class tomorrow on something I missed, but I don't remember what", "minutes_available": None},
]
