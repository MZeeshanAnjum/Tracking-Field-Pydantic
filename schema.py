from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from enum import Enum

class FieldStatus(str, Enum):
    PENDING = "pending"           # Not yet asked
    FOUND = "found"               # Data found and populated
    NOT_IN_DOCUMENT = "not_found" # Asked but not in document
    SKIPPED = "skipped"           # Intentionally skipped

class TrackedField(BaseModel):
    value: Optional[str | List[str]] = None
    status: FieldStatus = FieldStatus.PENDING
    attempts: int = 0  # How many times we asked

class DailyWorkflowGuideline(BaseModel):
    start_of_day: TrackedField = Field(default_factory=lambda: TrackedField())  # How the agent begins its day
    task_sequence: TrackedField = Field(default_factory=lambda: TrackedField())  # Suggested order of operations
    what_to_monitor: TrackedField = Field(default_factory=lambda: TrackedField())  # Key metrics or areas to watch


class KPISection(BaseModel):
    daily: TrackedField = Field(default_factory=lambda: TrackedField())
    weekly: TrackedField = Field(default_factory=lambda: TrackedField())
    monthly: TrackedField = Field(default_factory=lambda: TrackedField())

class AgentDNA(BaseModel):
    agent_name: TrackedField = Field(default_factory=lambda: TrackedField())
    role: TrackedField = Field(default_factory=lambda: TrackedField())
    description: TrackedField = Field(default_factory=lambda: TrackedField())
    primary_objective: TrackedField = Field(default_factory=lambda: TrackedField())
    
    skills: TrackedField = Field(default_factory=lambda: TrackedField())
    tools: TrackedField = Field(default_factory=lambda: TrackedField())
    core_responsibilities: TrackedField = Field(default_factory=lambda: TrackedField())
    daily_workflow: DailyWorkflowGuideline = Field(default_factory=DailyWorkflowGuideline)

    key_performance_indicators: KPISection = Field(default_factory=KPISection)
    
    data_inputs: TrackedField = Field(default_factory=lambda: TrackedField())
    data_outputs: TrackedField = Field(default_factory=lambda: TrackedField())
    
    style_and_tone: TrackedField = Field(default_factory=lambda: TrackedField())
    limitations: TrackedField = Field(default_factory=lambda: TrackedField())

class AgentDNASchemaResponse(BaseModel):
    DNA: AgentDNA
    question: str
    field_being_asked: str  # Track which field this question is for
    breakpoint: bool = False
