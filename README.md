# 🎯 AI Training Data Sources API

Comprehensive database of AI training datasets, academic papers, and data marketplaces. Find the perfect training data for your models.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🎯 What This API Does

Aggregates AI training data sources from 50+ repositories:
- **Kaggle** - Public datasets
- **HuggingFace** - Model datasets
- **GitHub** - Open source datasets
- **Papers With Code** - Academic datasets
- **AWS Data Exchange** - Commercial datasets
- **Google Dataset Search** - Research datasets
- **Data.gov** - Government open data
- **UCI ML Repository** - Academic datasets

**Unique Feature:** **License compliance tracking** - know exactly what you can use commercially!

## 🚀 Quick Start

```bash
git clone https://github.com/francesca-tabor-ai/AI-Training-Data-Sources-API.git
cd AI-Training-Data-Sources-API
pip install -r requirements.txt
python src/api/main.py
```

## 📊 API Endpoints

### Search Datasets
```bash
GET /api/v1/datasets/search?q=sentiment analysis&format=CSV&license=MIT
```

### Get Dataset Details
```bash
GET /api/v1/datasets/{dataset_id}
```

### Filter by Domain
```bash
GET /api/v1/datasets/domain/NLP?min_size=1GB&license_type=commercial
```

### Get Trending Datasets
```bash
GET /api/v1/datasets/trending?days=30&min_downloads=1000
```

### Dataset Recommendations
```bash
POST /api/v1/datasets/recommend
{
  "task": "image classification",
  "domain": "medical",
  "size_range": "10GB-100GB"
}
```

### License Check
```bash
GET /api/v1/datasets/{dataset_id}/license/check?use_case=commercial
```

## 🗄️ Data Schema

```json
{
  "id": "dataset_12345",
  "name": "ImageNet Large Scale Visual Recognition Challenge",
  "description": "Dataset for image classification with 1.2M images",
  "domain": "Computer Vision",
  "task_types": [
    "Image Classification",
    "Object Detection"
  ],
  "format": ["JPEG", "XML"],
  "size": {
    "value": 150,
    "unit": "GB"
  },
  "license": {
    "type": "Custom",
    "name": "ImageNet License",
    "commercial_use": false,
    "attribution_required": true,
    "share_alike": false,
    "url": "https://image-net.org/download.php"
  },
  "quality_score": 95,
  "statistics": {
    "num_samples": 1281167,
    "num_classes": 1000,
    "train_test_split": "70/30"
  },
  "downloads": 50000,
  "citations": 15000,
  "paper_url": "https://arxiv.org/abs/example",
  "github_url": "https://github.com/example/imagenet",
  "last_updated": "2023-06-15",
  "sources": [
    {
      "name": "Kaggle",
      "url": "https://kaggle.com/datasets/imagenet"
    }
  ],
  "related_papers": [
    "ImageNet Classification with Deep CNNs"
  ],
  "tags": [
    "computer-vision",
    "classification",
    "benchmark"
  ]
}
```

## 💰 Pricing

- **Free**: 20 datasets/month
- **Pro**: $79/month - 1,000 datasets
- **Team**: $199/month - 5,000 datasets
- **Enterprise**: $499/month - Unlimited + API

## 💡 Use Cases

- **AI/ML Teams** - Find training data
- **Researchers** - Discover academic datasets
- **Data Scientists** - Benchmark datasets
- **Startups** - Free datasets for MVPs
- **Enterprises** - Commercial dataset discovery
- **Legal Teams** - License compliance checking

## 🎯 Unique Features

1. **License Compliance** - Know what you can use
2. **Quality Scores** - Dataset reliability ratings
3. **Size Filters** - Find datasets that fit
4. **Domain Taxonomy** - 50+ AI domains
5. **Citation Tracking** - Academic impact
6. **Download Stats** - Popularity metrics

## 🏗️ Tech Stack

- Python FastAPI
- JSON + SQLite storage
- Scrapy + BeautifulSoup
- Railway hosting (free)
- GitHub Actions (automated scraping)

## 📈 Market Opportunity

- **AI market size**: $1.8T by 2030
- **Data annotation market**: $8.2B by 2028
- **Average dataset search time**: 20-40 hours
- **Your advantage**: Aggregation + license clarity

## 🔄 Data Updates

- **GitHub**: Daily scrape
- **Kaggle**: Weekly scrape
- **HuggingFace**: Weekly scrape
- **Papers**: Monthly scrape
- **Commercial platforms**: On-demand

## 🤖 AI Agent Integration

Perfect for AI agents helping users find training data:

```python
# MCP tool example
{
  "tool": "find_dataset",
  "parameters": {
    "task": "sentiment analysis",
    "max_size": "5GB",
    "license": "MIT"
  }
}
```

## 🔮 Roadmap

- [x] Kaggle integration
- [x] HuggingFace integration
- [x] License compliance checker
- [ ] AWS Data Exchange integration
- [ ] Snowflake Marketplace integration
- [ ] Synthetic data sources
- [ ] Dataset quality scoring ML model
- [ ] Custom dataset recommendations

## 📊 Dataset Categories

- **Computer Vision** (20,000+ datasets)
- **NLP** (15,000+ datasets)
- **Audio/Speech** (5,000+ datasets)
- **Time Series** (8,000+ datasets)
- **Tabular** (30,000+ datasets)
- **Graph** (2,000+ datasets)
- **Multimodal** (3,000+ datasets)

## 📜 License

MIT License

## 🙏 Credits

Built by [Francesca Tabor](https://github.com/francesca-tabor-ai)

---

**Perfect for:** AI/ML teams, researchers, data scientists, LLM developers, AI startups
