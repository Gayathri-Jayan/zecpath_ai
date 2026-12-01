"""
Time Based Bonus
"""

def time_bonus(time_taken, allotted_time):

    percentage = time_taken / allotted_time

    if percentage <= 0.50:
        return 10

    elif percentage <= 0.80:
        return 5

    return 0

def time_score(time_taken, limit):

    ratio = time_taken / limit

    if ratio <= 0.5:
        return 1.0
    elif ratio <= 1.0:
        return 0.7
    return 0.4