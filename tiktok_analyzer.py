"""
TikTok Data Analytics Dashboard
Analyze TikTok video performance and generate insights

Author: Leo
GitHub: https://github.com/leoliu000-AI-L/tiktok-analytics-demo
"""

import pandas as pd
import numpy as np
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import logging
from dataclasses import dataclass
from collections import Counter

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class TikTokVideo:
    """TikTok video data structure"""
    video_id: str
    username: str
    description: str
    hashtags: List[str]
    views: int
    likes: int
    comments: int
    shares: int
    saves: int
    duration: int  # seconds
    created_at: str
    music_name: str
    music_author: str


class TikTokAnalyzer:
    """Professional TikTok data analysis tool"""
    
    def __init__(self, output_dir: str = "analytics_output"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        self.videos: List[TikTokVideo] = []
        self.df: Optional[pd.DataFrame] = None
    
    def generate_sample_data(self, num_videos: int = 500) -> pd.DataFrame:
        """Generate realistic TikTok video data for analysis"""
        logger.info(f"Generating {num_videos} sample TikTok videos...")
        
        np.random.seed(42)
        
        # Sample usernames
        usernames = [
            'dance_queen', 'foodie_lover', 'comedy_king', 'travel_vibes',
            'fitness_guru', 'beauty_tips', 'tech_geek', 'music_maestro',
            'pet_paradise', 'diy_crafts', 'fashion_icon', 'gaming_pro',
            'life_hacks', 'bookworm', 'nature_lover'
        ]
        
        # Sample hashtags
        hashtag_pools = {
            'viral': ['#fyp', '#foryou', '#viral', '#trending', '#foryoupage'],
            'dance': ['#dance', '#dancing', '#choreography', '#dancechallenge'],
            'food': ['#food', '#cooking', '#recipe', '#foodtok', '#yummy'],
            'comedy': ['#funny', '#comedy', '#humor', '#laugh', '#jokes'],
            'travel': ['#travel', '#adventure', '#explore', '#wanderlust'],
            'fitness': ['#fitness', '#workout', '#gym', '#health', '#fit'],
            'beauty': ['#beauty', '#makeup', '#skincare', '#beautytips'],
            'tech': ['#tech', '#technology', '#gadgets', '#coding'],
            'music': ['#music', '#singing', '#musician', '#song'],
            'pets': ['#pets', '#dogs', '#cats', '#cute', '#animals']
        }
        
        # Sample music
        music_tracks = [
            ('Original Sound', 'user'),
            ('Flowers', 'Miley Cyrus'),
            ('Calm Down', 'Rema'),
            ('As It Was', 'Harry Styles'),
            ('About Damn Time', 'Lizzo'),
            ('Bad Habit', 'Steve Lacy'),
            ('Anti-Hero', 'Taylor Swift'),
            ('Unholy', 'Sam Smith'),
            ('Rich Flex', 'Drake'),
            ('Lavender Haze', 'Taylor Swift')
        ]
        
        # Generate data
        data = {
            'video_id': [f'video_{i:04d}' for i in range(num_videos)],
            'username': np.random.choice(usernames, num_videos),
            'description': [f'Amazing content #{i} 🔥' for i in range(num_videos)],
            'hashtags': [],
            'views': np.random.lognormal(mean=10, sigma=2, size=num_videos).astype(int),
            'likes': [],
            'comments': [],
            'shares': [],
            'saves': [],
            'duration': np.random.choice([15, 30, 60, 90, 120, 180], num_videos, p=[0.3, 0.25, 0.2, 0.1, 0.1, 0.05]),
            'created_at': [],
            'music_name': [],
            'music_author': []
        }
        
        # Generate timestamps (last 90 days)
        end_date = datetime.now()
        start_date = end_date - timedelta(days=90)
        dates = pd.date_range(start=start_date, end=end_date, periods=num_videos)
        data['created_at'] = dates
        
        # Generate engagement metrics based on views
        for i in range(num_videos):
            views = data['views'][i]
            
            # Engagement rates (realistic TikTok metrics)
            like_rate = np.random.uniform(0.05, 0.15)  # 5-15%
            comment_rate = np.random.uniform(0.005, 0.02)  # 0.5-2%
            share_rate = np.random.uniform(0.01, 0.05)  # 1-5%
            save_rate = np.random.uniform(0.02, 0.08)  # 2-8%
            
            data['likes'].append(int(views * like_rate))
            data['comments'].append(int(views * comment_rate))
            data['shares'].append(int(views * share_rate))
            data['saves'].append(int(views * save_rate))
            
            # Generate hashtags (2-5 per video)
            category = np.random.choice(list(hashtag_pools.keys()))
            available_hashtags = hashtag_pools[category]
            num_hashtags = min(np.random.randint(2, 6), len(available_hashtags))
            hashtags = np.random.choice(available_hashtags, num_hashtags, replace=False)
            # Add some viral hashtags
            if np.random.random() > 0.7:
                viral_hashtags = hashtag_pools['viral']
                hashtags = np.append(hashtags, np.random.choice(viral_hashtags))
            data['hashtags'].append(list(hashtags))
            
            # Music
            music = music_tracks[np.random.randint(0, len(music_tracks))]
            data['music_name'].append(music[0])
            data['music_author'].append(music[1])
        
        # Create DataFrame
        df = pd.DataFrame(data)
        df['created_at'] = pd.to_datetime(df['created_at'])
        
        # Add calculated fields
        df['engagement_rate'] = (df['likes'] + df['comments'] + df['shares'] + df['saves']) / df['views']
        df['like_rate'] = df['likes'] / df['views']
        df['comment_rate'] = df['comments'] / df['views']
        df['share_rate'] = df['shares'] / df['views']
        df['save_rate'] = df['saves'] / df['views']
        df['created_date'] = df['created_at'].dt.date
        df['created_hour'] = df['created_at'].dt.hour
        df['day_of_week'] = df['created_at'].dt.day_name()
        df['month'] = df['created_at'].dt.to_period('M')
        
        self.df = df
        logger.info(f"Generated {len(df)} videos with {df['views'].sum():,} total views")
        return df
    
    def analyze_performance(self) -> Dict:
        """Analyze overall video performance"""
        if self.df is None:
            raise ValueError("No data loaded")
        
        df = self.df
        
        analysis = {
            'overview': {
                'total_videos': len(df),
                'total_views': int(df['views'].sum()),
                'total_likes': int(df['likes'].sum()),
                'total_comments': int(df['comments'].sum()),
                'total_shares': int(df['shares'].sum()),
                'total_saves': int(df['saves'].sum()),
                'avg_views': int(df['views'].mean()),
                'avg_likes': int(df['likes'].mean()),
                'avg_engagement_rate': f"{df['engagement_rate'].mean():.2%}",
            },
            'top_performing': {
                'most_viewed': df.nlargest(5, 'views')[['video_id', 'username', 'views', 'likes', 'engagement_rate']].to_dict('records'),
                'highest_engagement': df.nlargest(5, 'engagement_rate')[['video_id', 'username', 'views', 'engagement_rate']].to_dict('records'),
                'most_shared': df.nlargest(5, 'shares')[['video_id', 'username', 'shares', 'views']].to_dict('records'),
            },
            'engagement_metrics': {
                'avg_like_rate': f"{df['like_rate'].mean():.2%}",
                'avg_comment_rate': f"{df['comment_rate'].mean():.2%}",
                'avg_share_rate': f"{df['share_rate'].mean():.2%}",
                'avg_save_rate': f"{df['save_rate'].mean():.2%}",
            }
        }
        
        return analysis
    
    def analyze_hashtags(self) -> Dict:
        """Analyze hashtag performance"""
        if self.df is None:
            raise ValueError("No data loaded")
        
        # Flatten hashtags
        all_hashtags = []
        for hashtags in self.df['hashtags']:
            all_hashtags.extend(hashtags)
        
        # Count hashtags
        hashtag_counts = Counter(all_hashtags)
        
        # Analyze by hashtag
        hashtag_performance = []
        for hashtag, count in hashtag_counts.most_common(20):
            videos_with_hashtag = self.df[self.df['hashtags'].apply(lambda x: hashtag in x)]
            avg_views = videos_with_hashtag['views'].mean()
            avg_engagement = videos_with_hashtag['engagement_rate'].mean()
            
            hashtag_performance.append({
                'hashtag': hashtag,
                'usage_count': count,
                'avg_views': int(avg_views),
                'avg_engagement': f"{avg_engagement:.2%}",
                'total_views': int(videos_with_hashtag['views'].sum())
            })
        
        return {
            'total_unique_hashtags': len(hashtag_counts),
            'top_hashtags': hashtag_performance,
            'hashtag_distribution': dict(hashtag_counts.most_common(10))
        }
    
    def analyze_timing(self) -> Dict:
        """Analyze best posting times"""
        if self.df is None:
            raise ValueError("No data loaded")
        
        df = self.df
        
        # By hour
        hourly_stats = df.groupby('created_hour').agg({
            'views': 'mean',
            'likes': 'mean',
            'engagement_rate': 'mean'
        }).round(0)
        
        # By day of week
        daily_stats = df.groupby('day_of_week').agg({
            'views': 'mean',
            'likes': 'mean',
            'engagement_rate': 'mean'
        }).round(0)
        
        # Best times
        best_hour = hourly_stats['views'].idxmax()
        best_day = daily_stats['views'].idxmax()
        
        return {
            'best_posting_hour': int(best_hour),
            'best_posting_day': best_day,
            'hourly_performance': hourly_stats.to_dict(),
            'daily_performance': daily_stats.to_dict(),
            'recommendation': f"Post at {best_hour}:00 on {best_day}s for maximum views"
        }
    
    def analyze_content(self) -> Dict:
        """Analyze content performance by duration and music"""
        if self.df is None:
            raise ValueError("No data loaded")
        
        df = self.df
        
        # By duration
        duration_stats = df.groupby('duration').agg({
            'views': ['mean', 'count'],
            'engagement_rate': 'mean'
        }).round(2)
        
        # By music
        music_stats = df.groupby(['music_name', 'music_author']).agg({
            'views': 'mean',
            'engagement_rate': 'mean',
            'video_id': 'count'
        }).rename(columns={'video_id': 'usage_count'}).sort_values('views', ascending=False).head(10)
        
        # By username
        user_stats = df.groupby('username').agg({
            'views': ['sum', 'mean'],
            'likes': 'sum',
            'video_id': 'count'
        }).round(0)
        
        return {
            'duration_analysis': duration_stats.to_dict(),
            'top_music': music_stats.to_dict(),
            'top_creators': user_stats.head(10).to_dict(),
            'optimal_duration': int(df.groupby('duration')['views'].mean().idxmax())
        }
    
    def generate_report(self) -> Dict:
        """Generate comprehensive analytics report"""
        logger.info("Generating comprehensive analytics report...")
        
        report = {
            'generated_at': datetime.now().isoformat(),
            'performance': self.analyze_performance(),
            'hashtags': self.analyze_hashtags(),
            'timing': self.analyze_timing(),
            'content': self.analyze_content(),
            'recommendations': self._generate_recommendations()
        }
        
        return report
    
    def _generate_recommendations(self) -> List[str]:
        """Generate actionable recommendations"""
        if self.df is None:
            return []
        
        df = self.df
        recommendations = []
        
        # Timing recommendations
        timing = self.analyze_timing()
        recommendations.append(f"📅 Best time to post: {timing['best_posting_hour']}:00 on {timing['best_posting_day']}s")
        
        # Duration recommendations
        content = self.analyze_content()
        recommendations.append(f"⏱️ Optimal video duration: {content['optimal_duration']} seconds")
        
        # Engagement recommendations
        high_engagement = df[df['engagement_rate'] > df['engagement_rate'].quantile(0.75)]
        if len(high_engagement) > 0:
            top_hashtags = []
            for hashtags in high_engagement['hashtags']:
                top_hashtags.extend(hashtags)
            top_hashtag = Counter(top_hashtags).most_common(1)[0][0]
            recommendations.append(f"🏷️ Use hashtag {top_hashtag} for higher engagement")
        
        # Content recommendations
        avg_engagement = df['engagement_rate'].mean()
        recommendations.append(f"📊 Target engagement rate: {avg_engagement:.2%} or higher")
        
        # Growth recommendations
        recent_videos = df[df['created_at'] > df['created_at'].max() - timedelta(days=7)]
        if len(recent_videos) > 0:
            recent_avg_views = recent_videos['views'].mean()
            overall_avg_views = df['views'].mean()
            if recent_avg_views > overall_avg_views:
                recommendations.append("📈 Your recent content is performing above average - keep it up!")
            else:
                recommendations.append("💡 Try experimenting with trending hashtags and sounds")
        
        return recommendations
    
    def export_data(self, filename_prefix: str = "tiktok_analytics") -> Dict[str, str]:
        """Export analytics data"""
        if self.df is None:
            raise ValueError("No data to export")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        files = {}
        
        # CSV
        csv_file = os.path.join(self.output_dir, f"{filename_prefix}_{timestamp}.csv")
        self.df.to_csv(csv_file, index=False, encoding='utf-8')
        files['csv'] = csv_file
        
        # JSON
        json_file = os.path.join(self.output_dir, f"{filename_prefix}_{timestamp}.json")
        self.df.to_json(json_file, orient='records', indent=2, date_format='iso')
        files['json'] = json_file
        
        # Excel
        excel_file = os.path.join(self.output_dir, f"{filename_prefix}_{timestamp}.xlsx")
        self.df.to_excel(excel_file, index=False)
        files['excel'] = excel_file
        
        # Report
        report_file = os.path.join(self.output_dir, f"report_{timestamp}.json")
        report = self.generate_report()
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, default=str)
        files['report'] = report_file
        
        logger.info(f"Exported analytics data to {len(files)} files")
        return files
    
    def run_full_analysis(self):
        """Run complete TikTok analytics pipeline"""
        print("📊 TikTok Data Analytics Dashboard")
        print("=" * 50)
        
        # Generate sample data
        print("\n📥 Generating sample data...")
        self.generate_sample_data(500)
        
        # Analyze performance
        print("\n📈 Analyzing performance...")
        performance = self.analyze_performance()
        
        print("\n" + "=" * 50)
        print("📊 PERFORMANCE OVERVIEW")
        print("=" * 50)
        overview = performance['overview']
        for key, value in overview.items():
            print(f"{key:25}: {value}")
        
        # Analyze hashtags
        print("\n🏷️ Analyzing hashtags...")
        hashtags = self.analyze_hashtags()
        
        print("\n" + "=" * 50)
        print("🏷️ TOP HASHTAGS")
        print("=" * 50)
        for i, tag in enumerate(hashtags['top_hashtags'][:5], 1):
            print(f"{i}. {tag['hashtag']:20} - {tag['usage_count']} uses, {tag['avg_views']} avg views")
        
        # Analyze timing
        print("\n⏰ Analyzing best posting times...")
        timing = self.analyze_timing()
        
        print("\n" + "=" * 50)
        print("⏰ BEST POSTING TIMES")
        print("=" * 50)
        print(f"Best hour: {timing['best_posting_hour']}:00")
        print(f"Best day: {timing['best_posting_day']}")
        print(f"Recommendation: {timing['recommendation']}")
        
        # Analyze content
        print("\n🎬 Analyzing content performance...")
        content = self.analyze_content()
        
        print("\n" + "=" * 50)
        print("🎬 CONTENT INSIGHTS")
        print("=" * 50)
        print(f"Optimal duration: {content['optimal_duration']} seconds")
        
        # Generate recommendations
        print("\n💡 Generating recommendations...")
        report = self.generate_report()
        
        print("\n" + "=" * 50)
        print("💡 RECOMMENDATIONS")
        print("=" * 50)
        for i, rec in enumerate(report['recommendations'], 1):
            print(f"{i}. {rec}")
        
        # Export data
        print("\n💾 Exporting data...")
        files = self.export_data()
        
        print("\n✅ Analysis complete!")
        print(f"📁 Output files:")
        for key, path in files.items():
            print(f"  {key}: {path}")
        
        return report


def main():
    """Run the TikTok analytics demo"""
    analyzer = TikTokAnalyzer(output_dir="tiktok_output")
    analyzer.run_full_analysis()


if __name__ == "__main__":
    main()
