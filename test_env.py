from env.environment import InternshipEnv
from env.models import Action

# create environment
env = InternshipEnv()

# reset environment
obs = env.reset()
print("Observation:", obs)

# take action
action = Action(action_type="apply", job_index=2)

obs, reward, done, _ = env.step(action)

print("Reward:", reward)