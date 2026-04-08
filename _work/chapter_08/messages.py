text_messages = ["yoooo", "btw", "lol", "haha"]


def send_messages(li):
    sent_messages = []
    while li:
        message = li.pop()
        print(message)
        sent_messages.append(message)
    return sent_messages


sm = send_messages(text_messages)
print(f"Text Messages: {text_messages}")
print(f"Sent Messages: {sm}")
