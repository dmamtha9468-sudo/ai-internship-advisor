from env.environment import InternshipEnv
from env.models import Action


def choose_best_job(jobs, skills):
    """
    Simple AI logic:
    picks best job based on skills
    """

    for i, job in enumerate(jobs):
        if "AI" in job and "ml" in skills:
            return i
        elif "Web" in job and "html" in skills:
            return i
        elif "Data" in job and "python" in skills:
            return i

    return 0  # fallback


def run_agent():
    env = InternshipEnv()

    obs = env.reset()
    print("Available Jobs:", obs.available_jobs)
    print("User Skills:", obs.user_skills)

    # AI chooses best job
    job_index = choose_best_job(obs.available_jobs, obs.user_skills)

    action = Action(action_type="apply", job_index=job_index)

    obs, reward, done, _ = env.step(action)

    print("\nAI Applied to:", obs.available_jobs[job_index])
    print("Reward Score:", reward.score)
    print("Feedback:", reward.feedback)


if __name__ == "__main__":
    run_agent()