"""
AI Training Data Sources API
Find the perfect dataset for your AI/ML project with license compliance
"""

import os
from datetime import datetime
from typing import List, Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

from src.models.dataset import (
    Dataset,
    DatasetSearchQuery,
    DatasetSearchResponse,
    DataDomain,
    TaskType,
    LicenseType,
    LicenseCheckRequest,
    LicenseCheckResponse,
    HealthCheck
)
from src.utils.data_manager import DataManager
from src.utils.license_checker import check_license_compatibility

load_dotenv()

data_manager = DataManager()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown"""
    print("🎯 AI Training Data Sources API starting...")
    await data_manager.initialize()
    print(f"✅ Loaded {await data_manager.count()} datasets")
    yield
    print("👋 Shutting down...")
    await data_manager.close()


app = FastAPI(
    title="AI Training Data Sources API",
    description="Find the perfect training dataset with license compliance checking. Perfect for AI/ML teams.",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Root & Health
@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "AI Training Data Sources API",
        "version": "1.0.0",
        "tagline": "Find datasets with license compliance",
        "documentation": "/docs",
        "github": "https://github.com/francesca-tabor-ai/AI-Training-Data-Sources-API"
    }


@app.get("/health", response_model=HealthCheck, tags=["Health"])
async def health():
    total = await data_manager.count()
    return HealthCheck(
        status="healthy",
        timestamp=datetime.utcnow(),
        total_datasets=total
    )


# Dataset Endpoints
@app.get("/api/v1/datasets/search", response_model=DatasetSearchResponse, tags=["Datasets"])
async def search_datasets(
    q: Optional[str] = Query(None, description="Search term"),
    domain: Optional[DataDomain] = None,
    task_type: Optional[TaskType] = None,
    license_type: Optional[LicenseType] = None,
    commercial_use: Optional[bool] = None,
    min_size: Optional[float] = Query(None, ge=0, description="Minimum size in GB"),
    max_size: Optional[float] = Query(None, ge=0, description="Maximum size in GB"),
    min_quality_score: Optional[int] = Query(None, ge=0, le=100),
    min_downloads: Optional[int] = Query(None, ge=0),
    is_public: Optional[bool] = True,
    free_only: bool = False,
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    """
    Search for datasets with comprehensive filters
    
    **Example:**
    `/api/v1/datasets/search?domain=Computer Vision&task_type=Classification&commercial_use=true&free_only=true`
    """
    filters = {
        "q": q,
        "domain": domain,
        "task_type": task_type,
        "license_type": license_type,
        "commercial_use": commercial_use,
        "min_size": min_size,
        "max_size": max_size,
        "min_quality_score": min_quality_score,
        "min_downloads": min_downloads,
        "is_public": is_public,
        "free_only": free_only
    }
    
    filters = {k: v for k, v in filters.items() if v is not None}
    
    results = await data_manager.search(filters, limit=limit, offset=offset)
    total = await data_manager.count_filtered(filters)
    
    return DatasetSearchResponse(
        total=total,
        limit=limit,
        offset=offset,
        results=results
    )


@app.get("/api/v1/datasets/{dataset_id}", response_model=Dataset, tags=["Datasets"])
async def get_dataset(dataset_id: str):
    """Get detailed dataset information"""
    dataset = await data_manager.get_by_id(dataset_id)
    
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dataset '{dataset_id}' not found"
        )
    
    return dataset


@app.get("/api/v1/datasets/domain/{domain}", response_model=List[Dataset], tags=["Datasets"])
async def get_datasets_by_domain(
    domain: DataDomain,
    limit: int = Query(20, ge=1, le=100)
):
    """Get datasets by AI domain (Computer Vision, NLP, etc.)"""
    results = await data_manager.filter_by_domain(domain, limit=limit)
    return results


@app.get("/api/v1/datasets/task/{task_type}", response_model=List[Dataset], tags=["Datasets"])
async def get_datasets_by_task(
    task_type: TaskType,
    limit: int = Query(20, ge=1, le=100)
):
    """Get datasets by ML task type (Classification, Regression, etc.)"""
    results = await data_manager.filter_by_task(task_type, limit=limit)
    return results


@app.get("/api/v1/datasets/trending", response_model=List[Dataset], tags=["Datasets"])
async def get_trending_datasets(
    domain: Optional[DataDomain] = None,
    days: int = Query(30, ge=1, le=365),
    limit: int = Query(10, ge=1, le=50)
):
    """Get trending datasets (high downloads, recent updates)"""
    results = await data_manager.get_trending(domain=domain, days=days, limit=limit)
    return results


# License Checking
@app.post("/api/v1/datasets/{dataset_id}/license/check", response_model=LicenseCheckResponse, tags=["License"])
async def check_dataset_license(
    dataset_id: str,
    use_case: str = Query(..., description="commercial, research, education, or personal"),
    modification_needed: bool = Query(False),
    redistribution_needed: bool = Query(False)
):
    """
    Check if dataset license is compatible with your use case
    
    **This is your UNIQUE FEATURE** - license compliance checking!
    """
    dataset = await data_manager.get_by_id(dataset_id)
    
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    
    result = check_license_compatibility(
        dataset=dataset,
        use_case=use_case,
        modification_needed=modification_needed,
        redistribution_needed=redistribution_needed
    )
    
    return result


@app.get("/api/v1/datasets/license/{license_type}", response_model=List[Dataset], tags=["License"])
async def get_datasets_by_license(
    license_type: LicenseType,
    limit: int = Query(20, ge=1, le=100)
):
    """Get datasets by license type"""
    results = await data_manager.filter_by_license(license_type, limit=limit)
    return results


@app.get("/api/v1/datasets/commercial-friendly", response_model=List[Dataset], tags=["License"])
async def get_commercial_friendly_datasets(
    domain: Optional[DataDomain] = None,
    limit: int = Query(20, ge=1, le=100)
):
    """Get datasets that allow commercial use"""
    results = await data_manager.get_commercial_friendly(domain=domain, limit=limit)
    return results


# Recommendations
@app.post("/api/v1/datasets/recommend", tags=["Advanced"])
async def recommend_datasets(
    task: str = Query(..., description="ML task you're working on"),
    domain: Optional[DataDomain] = None,
    size_range: Optional[str] = Query(None, description="e.g., '1GB-10GB'"),
    commercial_use: bool = False,
    limit: int = Query(5, ge=1, le=20)
):
    """
    Get dataset recommendations based on your requirements
    
    **Example:**
    `POST /api/v1/datasets/recommend?task=sentiment analysis&domain=NLP&commercial_use=true`
    """
    results = await data_manager.recommend(
        task=task,
        domain=domain,
        size_range=size_range,
        commercial_use=commercial_use,
        limit=limit
    )
    
    return {
        "task": task,
        "recommendations": results,
        "total": len(results)
    }


# Comparison
@app.post("/api/v1/datasets/compare", tags=["Advanced"])
async def compare_datasets(dataset_ids: List[str]):
    """Compare multiple datasets side-by-side"""
    if len(dataset_ids) < 2:
        raise HTTPException(status_code=400, detail="Need at least 2 datasets")
    
    if len(dataset_ids) > 10:
        raise HTTPException(status_code=400, detail="Maximum 10 datasets")
    
    datasets = []
    for did in dataset_ids:
        dataset = await data_manager.get_by_id(did)
        if dataset:
            datasets.append(dataset)
    
    if not datasets:
        raise HTTPException(status_code=404, detail="No datasets found")
    
    return {
        "total_compared": len(datasets),
        "datasets": datasets
    }


# Statistics
@app.get("/api/v1/stats/overview", tags=["Statistics"])
async def get_stats():
    """Get API statistics"""
    total = await data_manager.count()
    by_domain = await data_manager.get_domain_distribution()
    by_license = await data_manager.get_license_distribution()
    
    return {
        "total_datasets": total,
        "by_domain": by_domain,
        "by_license": by_license,
        "last_updated": datetime.utcnow()
    }


# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code,
            "timestamp": datetime.utcnow().isoformat()
        }
    )


if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", 8000))
    
    print(f"🚀 Starting AI Training Data API on http://{host}:{port}")
    print(f"📚 Documentation: http://{host}:{port}/docs")
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )
