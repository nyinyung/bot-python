from chatbot import get_reply

print("send message and send 'exit' for stop")
while True:
    msg_input = input("you: ").strip()
    if msg_input.lower() == "exit":
        break
    if not msg_input:
        continue
    reply_msg = get_reply(msg_input)
    print("bot:", reply_msg)