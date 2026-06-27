from typing import List, Optional
from pydantic import BaseModel, Field, conint

class BookMaster(BaseModel):
    id: str
    series: str
    edition: Optional[str] = None
    number: Optional[str] = None
    title: str
    subtitle: Optional[str] = None
    author: Optional[str] = None
    translator_or_editor: Optional[str] = None
    publication_year: Optional[str] = None
    original_publication_year: Optional[str] = None
    catalog_genre: Optional[str] = None
    description: Optional[str] = None
    source_url: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class BookClassified(BaseModel):
    id: str
    title: str
    author: Optional[str] = None
    series: Optional[str] = None
    edition: Optional[str] = None
    publication_year: Optional[str] = None
    primary_field: Optional[str] = None
    secondary_field: Optional[str] = None
    cross_field: Optional[str] = None
    field_reason: Optional[str] = None
    historical_phase: Optional[str] = None
    topic_start_year: Optional[str] = None
    topic_end_year: Optional[str] = None
    era_reason: Optional[str] = None
    paradigm_cluster: Optional[str] = None
    confidence_1_5: Optional[conint(ge=1, le=5)] = None
    notes: Optional[str] = None

class BookInterpretation(BaseModel):
    id: str
    title: str
    core_question: Optional[str] = None
    historical_background: Optional[str] = None
    author_core_concern: Optional[str] = None
    why_needed: Optional[str] = None
    paradigm_before: Optional[str] = None
    paradigm_shift: Optional[str] = None
    paradigm_after: Optional[str] = None
    influence_keywords: Optional[str] = None
    influenced_by: Optional[str] = None
    influenced: Optional[str] = None
    reading_role: Optional[str] = None
    reading_priority: Optional[str] = None
    priority_reason: Optional[str] = None
    difficulty_1_5: Optional[conint(ge=1, le=5)] = None
    recommended_before: Optional[str] = None
    recommended_after: Optional[str] = None
    confidence_1_5: Optional[conint(ge=1, le=5)] = None
    notes: Optional[str] = None

class ParadigmEdge(BaseModel):
    edge_id: str
    source_id: str
    target_id: str
    relation_type: str
    relation_label: Optional[str] = None
    relation_reason: Optional[str] = None
    field: Optional[str] = None
    historical_phase: Optional[str] = None
    weight_1_5: Optional[conint(ge=1, le=5)] = None
    confidence_1_5: Optional[conint(ge=1, le=5)] = None
    notes: Optional[str] = None
