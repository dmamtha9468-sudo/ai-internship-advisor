def grade(job, skills):
    if "AI" in job and "ml" in skills:
        return 1.0
    elif "Python" in job and "python" in skills:
        return 0.8
    else:
        return 0.3