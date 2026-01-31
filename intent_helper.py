import re

def detect_intent(message):
    message_lower = message.lower()
    if 'wtb' in message_lower:
        return 'WTB'
    elif 'wts' in message_lower:
        return 'WTS'
    return 'UNKNOWN'
