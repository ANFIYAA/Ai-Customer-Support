from .models import Observation, Action
from .tasks import TASKS
from .grader import grade_easy, grade_medium, grade_hard

class CustomerSupportEnv:

    def __init__(self):
        self.current_task = 0
        self.done = False
        self.steps = 0

    def reset(self):
        self.current_task = 0
        self.done = False
        self.steps = 0
        return Observation(
            ticket_id=1,
            customer_query=TASKS[self.current_task]["query"]
        )

    def step(self, action: Action):
        self.steps += 1
        task = TASKS[self.current_task]

        if task["grader"] == "easy":
            reward = grade_easy(action.response)
        elif task["grader"] == "medium":
            reward = grade_medium(action.response)
        else:
            reward = grade_hard(action.response)

        self.done = True

        return (
            Observation(
                ticket_id=self.current_task,
                customer_query=task["query"]
            ),
            reward,
            self.done,
            {"task": task["name"]}
        )

    def state(self):
        return {"task_index": self.current_task}

    def close(self):
        pass