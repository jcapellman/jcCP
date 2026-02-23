import subprocess
from pipeline.Steps.Base import PipelineStep

class CLIToolStep(PipelineStep):
    def run(self, data):
        command = self.config.get('command')
        if not command:
            return None, StepStatus.FAILED
        try:
            process = subprocess.Popen(command, shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            stdout, stderr = process.communicate(input=str(data) if data is not None else None)
            if process.returncode != 0:
                return None, StepStatus.FAILED
            return stdout.strip(), StepStatus.SUCCESS
        except Exception:
            return None, StepStatus.FAILED
