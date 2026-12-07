from hatchet_sdk import Context
from pydantic import BaseModel

from hatchet_client import hatchet


class SimpleInput(BaseModel):
    message: str


# Declare the task to run
@hatchet.task(name="first-workflow", input_validator=SimpleInput)
def my_task(input: SimpleInput, ctx: Context) -> dict[str, int]:
    print("executed task with message:", input.message)

    return {"meaning_of_life": 42}
