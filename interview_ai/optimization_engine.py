def optimize_interview(answer):

    answer = answer.strip()

    answer = " ".join(answer.split())

    answer = answer.replace(" um ", " ")

    answer = answer.replace(" uh ", " ")

    return answer