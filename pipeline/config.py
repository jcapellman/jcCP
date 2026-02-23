
from pydantic import BaseModel, Field
from pipeline.pipeline import Pipeline

class StepConfig(BaseModel):
    type: str
    config: dict[str, object] = Field(default_factory=dict)

class PipelineConfig(BaseModel):
    steps: list[StepConfig]
    verbose: bool = False

def load_pipeline(config_dict: dict) -> Pipeline:
    """Create a Pipeline instance from a validated config dict."""
    validated_config = PipelineConfig(**config_dict)
    return Pipeline(validated_config.dict())
