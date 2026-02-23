import json
import importlib
import os
import time

from pipeline.Steps.Base import PipelineStep, StepStatus
from pipeline.config import PipelineConfig, StepConfig

class Pipeline:
    def __init__(self, config_file_path: str, input_file_path: str):
        if not os.path.isfile(config_file_path):
            raise FileNotFoundError(f"Pipeline config file not found: {config_file_path}")

        with open(config_file_path, 'r') as f:
            self._config = PipelineConfig.parse_obj(json.load(f))

        if not os.path.isfile(input_file_path):
            raise FileNotFoundError(f"Input data file not found: {input_file_path}")

        with open(input_file_path, 'r') as f:
            self._input_data = f.read()

    def log(self, message: str, always_show: bool = False):
        if self._config.verbose or always_show:
            print(message)

    def run(self):
        data = self._input_data
        pipeline_start = time.time()

        for step in self._config.steps:
            step_start = time.time()
            data, status = step.run(data)
            step_end = time.time()
            duration = step_end - step_start

            msg = f"Step {step.Name} {'succeeded' if status == StepStatus.SUCCESS else 'failed'}."
            self.log(msg, always_show=(status == StepStatus.FAILED))
            self.log(f"Step duration: {duration:.3f} seconds")

            if status == StepStatus.FAILED:
                pipeline_end = time.time()
                self.log(f"Total pipeline duration: {pipeline_end - pipeline_start:.3f} seconds")
                return None

        pipeline_end = time.time()
        self.log(f"Total pipeline duration: {pipeline_end - pipeline_start:.3f} seconds")
        return data
