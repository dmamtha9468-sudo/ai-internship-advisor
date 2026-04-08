from env.models import Observation, Action, Reward
from graders.grader import grade


class InternshipEnv:
    def __init__(self):
        self.jobs = ["AI Intern", "Web Dev Intern", "Data Analyst"]
        self.user_skills = ["python", "ml"]
        self.done = False

    def reset(self):
        self.done = False
        return Observation(
            available_jobs=self.jobs,
            user_skills=self.user_skills,
            message="Start applying for internships"
        )

    def step(self, action: Action):
        if self.done:
            return None, Reward(score=0, feedback="Already completed"), True, {}

        job = self.jobs[action.job_index]

        # 🔥 Use grader
        score = grade(job, self.user_skills)

        # feedback logic
        if score >= 0.8:
            feedback = "Great match"
        elif score >= 0.5:
            feedback = "Okay match"
        else:
            feedback = "Poor match"

        self.done = True

        return (
            Observation(
                available_jobs=self.jobs,
                user_skills=self.user_skills,
                message="Next step"
            ),
            Reward(score=score, feedback=feedback),
            True,
            {}
        )