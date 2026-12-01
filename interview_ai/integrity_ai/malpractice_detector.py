from interview_ai.integrity_ai.integrity_signals import INTEGRITY_SIGNALS


def detect_malpractice(events):

    flags = []

    for signal, config in INTEGRITY_SIGNALS.items():

        value = events.get(signal, 0)

        if value >= config["threshold"]:

            flags.append(signal)

    return flags