"""
Data models for AI Training Data Sources API
"""

from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, HttpUrl, Field, field_validator
from enum import Enum


class DataDomain(str, Enum):
    """AI/ML domains"""
    COMPUTER_VISION = "Computer Vision"
    NLP = "Natural Language Processing"
    AUDIO_SPEECH = "Audio & Speech"
    TIME_SERIES = "Time Series"
    TABULAR = "Tabular Data"
    GRAPH = "Graph Data"
    MULTIMODAL = "Multimodal"
    REINFORCEMENT_LEARNING = "Reinforcement Learning"
    ROBOTICS = "Robotics"
    MEDICAL = "Medical & Healthcare"
    FINANCE = "Finance & Trading"
    CLIMATE = "Climate & Environmental"
    OTHER = "Other"


class TaskType(str, Enum):
    """ML task types"""
    CLASSIFICATION = "Classification"
    REGRESSION = "Regression"
    OBJECT_DETECTION = "Object Detection"
    SEGMENTATION = "Segmentation"
    NAMED_ENTITY_RECOGNITION = "Named Entity Recognition"
    SENTIMENT_ANALYSIS = "Sentiment Analysis"
    TRANSLATION = "Translation"
    QUESTION_ANSWERING = "Question Answering"
    TEXT_GENERATION = "Text Generation"
    IMAGE_GENERATION = "Image Generation"
    SPEECH_RECOGNITION = "Speech Recognition"
    RECOMMENDATION = "Recommendation"
    ANOMALY_DETECTION = "Anomaly Detection"
    FORECASTING = "Forecasting"
    OTHER = "Other"


class DataFormat(str, Enum):
    """Data file formats"""
    CSV = "CSV"
    JSON = "JSON"
    PARQUET = "Parquet"
    ARROW = "Arrow"
    HDF5 = "HDF5"
    PICKLE = "Pickle"
    NUMPY = "NumPy"
    JPEG = "JPEG"
    PNG = "PNG"
    WAV = "WAV"
    MP3 = "MP3"
    VIDEO = "Video"
    TEXT = "Text"
    XML = "XML"
    SQL = "SQL"
    OTHER = "Other"


class LicenseType(str, Enum):
    """Dataset licenses"""
    MIT = "MIT"
    APACHE_2 = "Apache 2.0"
    GPL = "GPL"
    BSD = "BSD"
    CC0 = "CC0"
    CC_BY = "CC BY"
    CC_BY_SA = "CC BY-SA"
    CC_BY_NC = "CC BY-NC"
    CC_BY_NC_SA = "CC BY-NC-SA"
    PROPRIETARY = "Proprietary"
    CUSTOM = "Custom"
    PUBLIC_DOMAIN = "Public Domain"
    UNKNOWN = "Unknown"


class License(BaseModel):
    """Dataset license details"""
    type: LicenseType
    name: str
    commercial_use: bool = False
    attribution_required: bool = True
    share_alike: bool = False
    modifications_allowed: bool = True
    url: Optional[HttpUrl] = None
    restrictions: List[str] = Field(default_factory=list)


class DatasetSize(BaseModel):
    """Dataset size information"""
    value: float
    unit: str = "GB"  # GB, MB, KB, TB
    num_samples: Optional[int] = None
    num_features: Optional[int] = None
    num_classes: Optional[int] = None


class DatasetStatistics(BaseModel):
    """Dataset statistics"""
    num_samples: Optional[int] = None
    num_features: Optional[int] = None
    num_classes: Optional[int] = None
    train_test_split: Optional[str] = None  # e.g., "70/30"
    missing_values: Optional[float] = None  # Percentage
    class_balance: Optional[Dict[str, int]] = None


class DataSource(BaseModel):
    """Source where dataset can be found"""
    name: str  # "Kaggle", "HuggingFace", "GitHub", etc.
    url: HttpUrl
    download_url: Optional[HttpUrl] = None
    last_checked: datetime = Field(default_factory=datetime.utcnow)


class RelatedPaper(BaseModel):
    """Academic paper related to dataset"""
    title: str
    authors: List[str] = Field(default_factory=list)
    url: Optional[HttpUrl] = None
    arxiv_id: Optional[str] = None
    year: Optional[int] = None
    citations: Optional[int] = None


class Dataset(BaseModel):
    """Complete dataset model"""
    # Core identifiers
    id: str = Field(..., description="Unique dataset ID")
    name: str = Field(..., min_length=1, max_length=500)
    slug: Optional[str] = None
    
    # Description
    description: str = Field(..., max_length=10000)
    summary: Optional[str] = Field(None, max_length=500)
    
    # Classification
    domain: DataDomain
    task_types: List[TaskType] = Field(default_factory=list)
    formats: List[DataFormat] = Field(default_factory=list)
    
    # Size & Statistics
    size: DatasetSize
    statistics: Optional[DatasetStatistics] = None
    
    # Licensing
    license: License
    
    # Quality & Metrics
    quality_score: int = Field(50, ge=0, le=100, description="Data quality score")
    downloads: int = Field(0, ge=0)
    stars: Optional[int] = Field(None, ge=0)  # GitHub stars or similar
    citations: Optional[int] = Field(None, ge=0)  # Academic citations
    
    # Access
    sources: List[DataSource] = Field(default_factory=list)
    requires_registration: bool = False
    is_public: bool = True
    cost: Optional[float] = Field(None, ge=0)  # If paid dataset
    
    # Research
    papers: List[RelatedPaper] = Field(default_factory=list)
    benchmarks: List[str] = Field(default_factory=list)  # Benchmark names
    
    # URLs
    github_url: Optional[HttpUrl] = None
    paper_url: Optional[HttpUrl] = None
    documentation_url: Optional[HttpUrl] = None
    
    # Organization
    organization: Optional[str] = None  # Creator/maintainer
    maintainer: Optional[str] = None
    
    # Temporal
    created_date: Optional[datetime] = None
    last_updated: Optional[datetime] = None
    version: Optional[str] = None
    
    # Tags & Keywords
    tags: List[str] = Field(default_factory=list)
    keywords: List[str] = Field(default_factory=list)
    
    # Related
    related_datasets: List[str] = Field(default_factory=list)  # Dataset IDs
    
    # Metadata
    first_seen: datetime = Field(default_factory=datetime.utcnow)
    last_scraped: datetime = Field(default_factory=datetime.utcnow)
    data_quality_score: int = Field(50, ge=0, le=100)
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "dataset_12345",
                "name": "ImageNet Large Scale Visual Recognition Challenge",
                "description": "Dataset for image classification with 1.2M images",
                "domain": "Computer Vision",
                "task_types": ["Classification", "Object Detection"],
                "formats": ["JPEG", "XML"],
                "size": {
                    "value": 150,
                    "unit": "GB",
                    "num_samples": 1281167,
                    "num_classes": 1000
                },
                "license": {
                    "type": "Custom",
                    "name": "ImageNet License",
                    "commercial_use": False,
                    "attribution_required": True
                },
                "quality_score": 95,
                "downloads": 50000,
                "citations": 15000
            }
        }


class DatasetSearchQuery(BaseModel):
    """Search query parameters"""
    q: Optional[str] = None
    domain: Optional[DataDomain] = None
    task_type: Optional[TaskType] = None
    format: Optional[DataFormat] = None
    license_type: Optional[LicenseType] = None
    commercial_use: Optional[bool] = None
    min_size: Optional[float] = Field(None, ge=0)  # GB
    max_size: Optional[float] = Field(None, ge=0)  # GB
    min_quality_score: Optional[int] = Field(None, ge=0, le=100)
    min_downloads: Optional[int] = Field(None, ge=0)
    is_public: Optional[bool] = True
    free_only: bool = False
    limit: int = Field(10, ge=1, le=100)
    offset: int = Field(0, ge=0)


class DatasetSearchResponse(BaseModel):
    """Search response"""
    total: int
    limit: int
    offset: int
    results: List[Dataset]


class LicenseCheckRequest(BaseModel):
    """Request to check license compatibility"""
    dataset_id: str
    use_case: str  # "commercial", "research", "education", "personal"
    modification_needed: bool = False
    redistribution_needed: bool = False


class LicenseCheckResponse(BaseModel):
    """License compatibility response"""
    dataset_id: str
    dataset_name: str
    license_type: str
    compatible: bool
    warnings: List[str] = Field(default_factory=list)
    requirements: List[str] = Field(default_factory=list)
    explanation: str


class HealthCheck(BaseModel):
    """API health check"""
    status: str = "healthy"
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    version: str = "1.0.0"
    total_datasets: int = 0
