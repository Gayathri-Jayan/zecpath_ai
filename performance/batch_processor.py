def batch_resume_processing(resumes, parser):

    results = []

    for resume in resumes:
        results.append(parser(resume))

    return results