from common.net import send_message, get_updates, answer_callback

def send(chat_id: int, text: str):
    return send_message(text, chat_id=chat_id)

def poll(offset=None, timeout=25):
    return get_updates(offset=offset, timeout=timeout)

def ack(cb_id: str, text: str = ""):
    return answer_callback(cb_id, text)
