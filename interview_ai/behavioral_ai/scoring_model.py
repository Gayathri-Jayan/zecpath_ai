def calculate_behavior_score(

    focus,

    distraction,

    nervousness

):

    score = (

        focus * 0.5 +

        distraction * 0.3 +

        nervousness * 0.2

    )

    return round(score,2)