
from enum import Enum

class StepStatus(str, Enum):
	SUCCESS = 'success'
	FAILED = 'failed'

class PipelineStep:
	def __init__(self, config: dict = None):
		self.config = config or {}
		self._name = self.config.get('name', self.__class__.__name__)

	@property
	def Name(self):
		return self._name

	def run(self, data):
		try:
			output = self.execute(data)
			return output, StepStatus.SUCCESS
		except Exception as e:
			return None, StepStatus.FAILED

	def execute(self, data):
		return data

class OutputStep(PipelineStep):
	def execute(self, data):
		print(self.config.get('message', 'Pipeline complete. Output:'))
		print(data)
		return data
