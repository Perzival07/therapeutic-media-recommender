from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Literal
from datetime import datetime


class BrowsingHistoryItem(BaseModel):
    """Single browsing history entry"""
    url: str
    title: Optional[str] = None
    timestamp: datetime
    visit_duration: Optional[int] = None  # seconds
    content: Optional[str] = None


class SentimentResult(BaseModel):
    """Sentiment analysis result"""
    label: Literal["POSITIVE", "NEGATIVE", "NEUTRAL"]
    score: float


class EmotionResult(BaseModel):
    """Emotion classification result"""
    emotion: Literal["joy", "sadness", "anger", "fear", "surprise", "disgust", "neutral"]
    score: float


class BrowsingPattern(BaseModel):
    """Detected browsing patterns"""
    late_night_sessions: List[Dict] = Field(default_factory=list)
    negative_spirals: List[Dict] = Field(default_factory=list)
    topic_obsession: List[str] = Field(default_factory=list)
    mood_triggers: List[Dict] = Field(default_factory=list)


class MentalStateAnalysis(BaseModel):
    """Mental state assessment from LLM"""
    primary_emotion: Literal["anxious", "depressed", "stressed", "neutral", "content"]
    intensity: int = Field(ge=1, le=10)
    stability: Literal["stable", "fluctuating", "deteriorating"]
    risk_factors: List[str] = Field(default_factory=list)
    positive_indicators: List[str] = Field(default_factory=list)


class MusicRecommendation(BaseModel):
    """Music recommendation details"""
    mood_type: str
    genres: List[str]
    tempo_range: tuple[int, int]
    valence_range: tuple[float, float]
    energy_range: tuple[float, float]


class TherapeuticRecommendation(BaseModel):
    """Complete therapeutic recommendation"""
    mental_state: MentalStateAnalysis
    music: MusicRecommendation
    urgency: Literal["low", "medium", "high"]
    reasoning: str


class AnalysisResponse(BaseModel):
    """API response for analysis"""
    success: bool
    message: str
    data: Optional[TherapeuticRecommendation] = None
    patterns: Optional[BrowsingPattern] = None


class UploadResponse(BaseModel):
    """Response for file upload"""
    success: bool
    message: str
    file_id: Optional[str] = None
    entries_count: Optional[int] = None
