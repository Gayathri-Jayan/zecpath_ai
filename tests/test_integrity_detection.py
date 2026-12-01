from interview_ai.integrity_ai.integrity_framework import evaluate_integrity

events = {

    "tab_switching": 4,

    "screen_focus_loss": 1,

    "external_voice": 0,

    "looking_away": 6

}

print(evaluate_integrity(events))