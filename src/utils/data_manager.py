"""
Data Manager for AI Training Data Sources API
"""

import json
import os
from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from pathlib import Path

from src.models.dataset import Dataset, DataDomain, TaskType, LicenseType


class DataManager:
    """Manages dataset data using JSON storage"""
    
    def __init__(self, data_file: str = None):
        if data_file is None:
            data_file = os.getenv("JSON_DATA_PATH", "src/data/datasets.json")
        
        self.data_file = Path(data_file)
        self.datasets: Dict[str, Dataset] = {}
        self._ensure_data_dir()
    
    def _ensure_data_dir(self):
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        if not self.data_file.exists():
            with open(self.data_file, 'w') as f:
                json.dump([], f)
    
    async def initialize(self):
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            self.datasets = {}
            for item in data:
                try:
                    dataset = Dataset(**item)
                    self.datasets[dataset.id] = dataset
                except Exception as e:
                    print(f"Warning: {e}")
            
            print(f"✅ Loaded {len(self.datasets)} datasets")
        except:
            self.datasets = {}
    
    async def save(self):
        data = [ds.model_dump(mode='json') for ds in self.datasets.values()]
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2, default=str)
    
    async def close(self):
        await self.save()
    
    async def add(self, dataset: Dataset) -> Dataset:
        self.datasets[dataset.id] = dataset
        await self.save()
        return dataset
    
    async def update(self, dataset: Dataset) -> Dataset:
        dataset.last_scraped = datetime.utcnow()
        self.datasets[dataset.id] = dataset
        await self.save()
        return dataset
    
    async def get_by_id(self, dataset_id: str) -> Optional[Dataset]:
        return self.datasets.get(dataset_id)
    
    async def count(self) -> int:
        return len(self.datasets)
    
    async def search(self, filters: Dict[str, Any], limit: int = 10, offset: int = 0) -> List[Dataset]:
        results = list(self.datasets.values())
        
        if "q" in filters and filters["q"]:
            query = filters["q"].lower()
            results = [
                d for d in results
                if query in d.name.lower()
                or query in d.description.lower()
                or any(query in tag.lower() for tag in d.tags)
            ]
        
        if "domain" in filters:
            domain = filters["domain"]
            results = [d for d in results if d.domain == domain]
        
        if "task_type" in filters:
            task = filters["task_type"]
            results = [d for d in results if task in d.task_types]
        
        if "license_type" in filters:
            lic = filters["license_type"]
            results = [d for d in results if d.license.type == lic]
        
        if "commercial_use" in filters and filters["commercial_use"]:
            results = [d for d in results if d.license.commercial_use]
        
        if "min_size" in filters and filters["min_size"] is not None:
            min_s = filters["min_size"]
            results = [d for d in results if d.size.value >= min_s]
        
        if "max_size" in filters and filters["max_size"] is not None:
            max_s = filters["max_size"]
            results = [d for d in results if d.size.value <= max_s]
        
        if "min_quality_score" in filters and filters["min_quality_score"] is not None:
            min_q = filters["min_quality_score"]
            results = [d for d in results if d.quality_score >= min_q]
        
        if "min_downloads" in filters and filters["min_downloads"] is not None:
            min_d = filters["min_downloads"]
            results = [d for d in results if d.downloads >= min_d]
        
        if "is_public" in filters and filters["is_public"] is not None:
            results = [d for d in results if d.is_public == filters["is_public"]]
        
        if "free_only" in filters and filters["free_only"]:
            results = [d for d in results if d.cost is None or d.cost == 0]
        
        results.sort(key=lambda d: (d.quality_score, d.downloads), reverse=True)
        
        return results[offset:offset + limit]
    
    async def count_filtered(self, filters: Dict[str, Any]) -> int:
        results = await self.search(filters, limit=999999, offset=0)
        return len(results)
    
    async def filter_by_domain(self, domain: DataDomain, limit: int = 20) -> List[Dataset]:
        results = [d for d in self.datasets.values() if d.domain == domain]
        results.sort(key=lambda d: d.quality_score, reverse=True)
        return results[:limit]
    
    async def filter_by_task(self, task_type: TaskType, limit: int = 20) -> List[Dataset]:
        results = [d for d in self.datasets.values() if task_type in d.task_types]
        results.sort(key=lambda d: d.quality_score, reverse=True)
        return results[:limit]
    
    async def filter_by_license(self, license_type: LicenseType, limit: int = 20) -> List[Dataset]:
        results = [d for d in self.datasets.values() if d.license.type == license_type]
        results.sort(key=lambda d: d.downloads, reverse=True)
        return results[:limit]
    
    async def get_commercial_friendly(self, domain: Optional[DataDomain] = None, limit: int = 20) -> List[Dataset]:
        results = [d for d in self.datasets.values() if d.license.commercial_use]
        
        if domain:
            results = [d for d in results if d.domain == domain]
        
        results.sort(key=lambda d: d.quality_score, reverse=True)
        return results[:limit]
    
    async def get_trending(self, domain: Optional[DataDomain] = None, days: int = 30, limit: int = 10) -> List[Dataset]:
        cutoff = datetime.utcnow() - timedelta(days=days)
        results = [
            d for d in self.datasets.values()
            if d.last_updated and d.last_updated >= cutoff
        ]
        
        if domain:
            results = [d for d in results if d.domain == domain]
        
        results.sort(key=lambda d: (d.downloads, d.quality_score), reverse=True)
        return results[:limit]
    
    async def recommend(self, task: str, domain: Optional[DataDomain] = None, 
                       size_range: Optional[str] = None, commercial_use: bool = False,
                       limit: int = 5) -> List[Dataset]:
        results = list(self.datasets.values())
        
        # Filter by task (fuzzy matching)
        task_lower = task.lower()
        results = [
            d for d in results
            if any(task_lower in str(tt).lower() for tt in d.task_types)
            or task_lower in d.name.lower()
            or task_lower in d.description.lower()
        ]
        
        if domain:
            results = [d for d in results if d.domain == domain]
        
        if commercial_use:
            results = [d for d in results if d.license.commercial_use]
        
        if size_range:
            # Parse size range like "1GB-10GB"
            try:
                parts = size_range.replace('GB', '').split('-')
                if len(parts) == 2:
                    min_size = float(parts[0])
                    max_size = float(parts[1])
                    results = [d for d in results if min_size <= d.size.value <= max_size]
            except:
                pass
        
        results.sort(key=lambda d: (d.quality_score, d.downloads), reverse=True)
        return results[:limit]
    
    async def get_domain_distribution(self) -> Dict[str, int]:
        dist = {}
        for dataset in self.datasets.values():
            key = dataset.domain.value if hasattr(dataset.domain, 'value') else str(dataset.domain)
            dist[key] = dist.get(key, 0) + 1
        return dict(sorted(dist.items(), key=lambda x: x[1], reverse=True))
    
    async def get_license_distribution(self) -> Dict[str, int]:
        dist = {}
        for dataset in self.datasets.values():
            key = dataset.license.type.value if hasattr(dataset.license.type, 'value') else str(dataset.license.type)
            dist[key] = dist.get(key, 0) + 1
        return dict(sorted(dist.items(), key=lambda x: x[1], reverse=True))
