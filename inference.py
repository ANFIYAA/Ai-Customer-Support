import os
from openai import OpenAI
from env.environment import CustomerSupportEnv
from env.models import Action

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://api-inference.huggingface.co/v1"
)
MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "HuggingFaceH4/zephyr-7b-beta"
)
HF_TOKEN = os.getenv("HF_TOKEN")

if HF_TOKEN is None:
    raise ValueError("HF_TOKEN environment variable is required")

client = OpenAI(
    base_url=API_BASE_URL,
    api_key=HF_TOKEN
)

def run_task(task_name="customer_support"):
    env = CustomerSupportEnv()
    obs = env.reset()

    print(f"[START] task={task_name} env=customer_support model={MODEL_NAME}")

    rewards = []
    success = False
    step_count = 0

    try:
        for step_count in range(1, 6):
            prompt = f"Customer query: {obs.customer_query}"

            try:
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[{"role": "user", "content": prompt}]
                )
                action_text = response.choices[0].message.content
            except Exception as e:
                action_text = "Sorry, we will resolve your issue."
                print(f"[STEP] step={step_count} action=null reward=0.00 done=true error={str(e)}")
                break

            action = Action(response=action_text)
            obs, reward, done, info = env.step(action)
            rewards.append(f"{reward:.2f}")

            print(f"[STEP] step={step_count} action={action_text[:30]} reward={reward:.2f} done={str(done).lower()} error=null")

            if done:
                success = reward > 0.5
                break

    finally:
        env.close()
        print(f"[END] success={str(success).lower()} steps={step_count} rewards={','.join(rewards)}")


if __name__ == "__main__":
    run_task()