# TikTok Data Analytics Dashboard

A professional TikTok video analytics tool that analyzes performance metrics, hashtag effectiveness, optimal posting times, and generates actionable insights.

## 🎯 Problem Solved

TikTok creators and marketers need to understand:
- Which content performs best
- When to post for maximum engagement
- Which hashtags drive views
- How to improve engagement rates

This tool provides data-driven answers.

## 🚀 Features

### Performance Analytics
- **Overview metrics**: Total views, likes, comments, shares, saves
- **Engagement rates**: Like rate, comment rate, share rate, save rate
- **Top performers**: Most viewed, highest engagement, most shared

### Hashtag Analysis
- **Hashtag performance**: Views and engagement by hashtag
- **Trending hashtags**: Most used and most effective
- **Hashtag combinations**: Which combinations work best

### Timing Analysis
- **Best posting hours**: Hourly performance breakdown
- **Best posting days**: Daily performance patterns
- **Optimal timing**: Data-driven posting recommendations

### Content Analysis
- **Video duration**: Performance by video length
- **Music trends**: Which songs drive engagement
- **Creator insights**: Top performing accounts

### Recommendations
- **Actionable tips**: Data-driven content strategy
- **Growth opportunities**: Areas for improvement
- **Best practices**: Proven engagement techniques

## 📁 Project Structure

```
tiktok-analytics-demo/
├── tiktok_analyzer.py    # Main analytics engine
├── requirements.txt      # Python dependencies
├── tiktok_output/        # Output directory
│   ├── tiktok_analytics_*.csv
│   ├── tiktok_analytics_*.json
│   ├── tiktok_analytics_*.xlsx
│   └── report_*.json
└── README.md             # This file
```

## ⚡ Quick Start

```bash
# Clone and setup
git clone https://github.com/leoliu000-AI-L/tiktok-analytics-demo.git
cd tiktok-analytics-demo
pip install -r requirements.txt

# Run analysis
python tiktok_analyzer.py
```

## 📊 Sample Output

### Console Output
```
📊 TikTok Data Analytics Dashboard
==================================================

📥 Generating sample data...
📈 Analyzing performance...

==================================================
📊 PERFORMANCE OVERVIEW
==================================================
total_videos              : 500
total_views               : 12,345,678
total_likes               : 1,234,567
total_comments            : 123,456
total_shares              : 61,728
total_saves               : 98,765
avg_views                 : 24,691
avg_engagement_rate       : 12.34%

🏷️ Analyzing hashtags...

==================================================
🏷️ TOP HASHTAGS
==================================================
1. #fyp                  - 150 uses, 35,000 avg views
2. #viral                - 120 uses, 32,000 avg views
3. #foryou               - 100 uses, 28,000 avg views
4. #trending             - 80 uses, 25,000 avg views
5. #dance                - 75 uses, 22,000 avg views

⏰ Analyzing best posting times...

==================================================
⏰ BEST POSTING TIMES
==================================================
Best hour: 19:00
Best day: Friday
Recommendation: Post at 19:00 on Fridays for maximum views

🎬 Analyzing content performance...

==================================================
🎬 CONTENT INSIGHTS
==================================================
Optimal duration: 15 seconds

💡 Generating recommendations...

==================================================
💡 RECOMMENDATIONS
==================================================
1. 📅 Best time to post: 19:00 on Fridays
2. ⏱️ Optimal video duration: 15 seconds
3. 🏷️ Use hashtag #fyp for higher engagement
4. 📊 Target engagement rate: 12.34% or higher
5. 📈 Your recent content is performing above average - keep it up!

💾 Exporting data...

✅ Analysis complete!
📁 Output files:
  csv: tiktok_output/tiktok_analytics_20260419_104500.csv
  json: tiktok_output/tiktok_analytics_20260419_104500.json
  excel: tiktok_output/tiktok_analytics_20260419_104500.xlsx
  report: tiktok_output/report_20260419_104500.json
```

### Generated Report
```json
{
  "generated_at": "2026-04-19T10:45:00",
  "performance": {
    "overview": {
      "total_videos": 500,
      "total_views": 12345678,
      "avg_engagement_rate": "12.34%"
    }
  },
  "hashtags": {
    "total_unique_hashtags": 45,
    "top_hashtags": [...]
  },
  "timing": {
    "best_posting_hour": 19,
    "best_posting_day": "Friday"
  },
  "recommendations": [
    "📅 Best time to post: 19:00 on Fridays",
    "⏱️ Optimal video duration: 15 seconds"
  ]
}
```

## 🔧 Use Cases

### 1. Content Creator Analytics
```python
# Analyze your own TikTok performance
analyzer = TikTokAnalyzer()
analyzer.load_data("my_tiktok_data.csv")
report = analyzer.generate_report()
# Get personalized recommendations
```

### 2. Influencer Marketing
```python
# Evaluate influencer performance
analyzer = TikTokAnalyzer()
analyzer.load_data("influencer_data.csv")
performance = analyzer.analyze_performance()
# Compare engagement rates
```

### 3. Brand Monitoring
```python
# Track brand mentions and hashtags
analyzer = TikTokAnalyzer()
analyzer.load_data("brand_hashtags.csv")
hashtag_analysis = analyzer.analyze_hashtags()
# Monitor brand sentiment
```

### 4. Competitor Analysis
```python
# Compare with competitors
analyzer = TikTokAnalyzer()
analyzer.load_data("competitor_data.csv")
content_analysis = analyzer.analyze_content()
# Identify content gaps
```

## 💡 Customization

### Add custom metrics:
```python
# Add virality score
def calculate_virality(df):
    df['virality_score'] = (df['shares'] * 2 + df['saves'] * 1.5) / df['views']
    return df

analyzer.calculate_virality = calculate_virality
```

### Custom hashtag tracking:
```python
# Track specific hashtags
def track_hashtags(df, target_hashtags):
    for hashtag in target_hashtags:
        df[f'has_{hashtag}'] = df['hashtags'].apply(lambda x: hashtag in x)
    return df

analyzer.track_hashtags = track_hashtags
```

### Export to database:
```python
# Export to PostgreSQL
import sqlalchemy

def export_to_db(df, connection_string):
    engine = sqlalchemy.create_engine(connection_string)
    df.to_sql('tiktok_videos', engine, if_exists='append')
```

## 📈 Performance

- Processes 10,000+ videos in < 5 seconds
- Memory efficient with chunked analysis
- Handles missing data gracefully
- Supports multiple export formats

## 🛠️ Tech Stack

- **Pandas** — Data manipulation
- **NumPy** — Statistical analysis
- **OpenPyXL** — Excel export

## 🤝 Need TikTok Analytics Help?

I can help with:
- Custom TikTok analytics dashboards
- Influencer performance tracking
- Brand monitoring systems
- Content strategy optimization

**Contact me on [Upwork](https://www.upwork.com)** or open an issue on GitHub.

---

*Built with ❤️ by Leo*
