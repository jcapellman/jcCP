from pydantic import BaseModel
from pipeline.Steps.Base import PipelineStep

class PromptConfig(BaseModel):
    prompt: str = 'Enter input: '

class PromptStep(PipelineStep):
    def __init__(self, config=None):
        self.config = PromptConfig(**(config or {}))
        super().__init__(self.config.dict())

    def run(self, data):
        try:
            user_input = input(self.config.prompt)
            return user_input, StepStatus.SUCCESS
        except Exception:
            return None, StepStatus.FAILED
