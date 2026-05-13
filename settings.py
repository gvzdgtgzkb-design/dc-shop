import os

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

OWNER_IDS = [
    int(x.strip())
    for x in os.environ.get("OWNER_IDS", "1257944622689419326,1449840006267932803,1480575642905874455,1482648964695326882,1480881160740540419").split(",")
    if x.strip()
]
