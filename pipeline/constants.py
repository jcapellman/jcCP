from enum import Enum

class StepStatus(str, Enum):
	NOT_STARTED = 'not_started'
	RUNNING = 'running'
	SUCCESS = 'success'
	FAILED = 'failed'
