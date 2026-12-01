SERVERS = [
    "AI_Server_1",
    "AI_Server_2",
    "AI_Server_3"
]

current = 0

def next_server():

    global current

    server = SERVERS[current]

    current = (current + 1) % len(SERVERS)

    return server