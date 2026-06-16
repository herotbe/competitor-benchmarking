"""
TASK 4: COMPETITOR BENCHMARKING — EdTech / LMS Platforms
==========================================================
Objective: Analyze competitors' services and pricing for market insights.

Data source: In a real project this would be scraped from competitor
websites using requests + BeautifulSoup (or Playwright for JS-heavy sites).
We generate synthetic data that mirrors what a scraper would extract.

Competitors analyzed (modeled on real EdTech market):
  - Internee.pk (our platform — the benchmark)
  - Coursera        (global giant, subscription model)
  - Udemy           (marketplace, one-time purchase)
  - LinkedIn Learning (B2B focused, subscription)
  - Skillshare      (creator-led, subscription)
  - edX             (university-backed, audit/cert model)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import json
import os

np.random.seed(42)
os.makedirs('data', exist_ok=True)
os.makedirs('charts', exist_ok=True)

# ── COMPETITOR PROFILES ───────────────────────────────────────────────────────
competitors = {
    'Internee.pk': {
        'color': '#00D4FF',
        'founded': 2021,
        'model': 'Freemium',
        'hq': 'Pakistan',
        'target': 'Students / Interns',
        'pricing': {
            'free_tier': True,
            'basic_monthly': 0,
            'pro_monthly': 9.99,
            'enterprise_monthly': 49.99,
            'annual_discount_pct': 20,
            'free_trial_days': 30,
        },
        'features': {
            'course_library': 3,       # 1-5 score
            'certifications': 4,
            'mentorship': 5,
            'job_placement': 5,
            'mobile_app': 3,
            'offline_access': 2,
            'live_sessions': 4,
            'community': 4,
            'ai_recommendations': 3,
            'corporate_training': 2,
        },
        'engagement': {
            'monthly_active_users_k': 45,
            'avg_course_completion_pct': 68,
            'avg_rating': 4.3,
            'review_count_k': 8,
            'social_followers_k': 92,
            'app_store_rating': 4.1,
        },
        'content': {
            'total_courses': 320,
            'instructors': 85,
            'languages': 3,
            'categories': 12,
            'new_courses_monthly': 25,
        }
    },
    'Coursera': {
        'color': '#0056D2',
        'founded': 2012,
        'model': 'Subscription + Certificates',
        'hq': 'USA',
        'target': 'Professionals / Students',
        'pricing': {
            'free_tier': True,
            'basic_monthly': 0,
            'pro_monthly': 59,
            'enterprise_monthly': 399,
            'annual_discount_pct': 33,
            'free_trial_days': 7,
        },
        'features': {
            'course_library': 5,
            'certifications': 5,
            'mentorship': 2,
            'job_placement': 3,
            'mobile_app': 5,
            'offline_access': 4,
            'live_sessions': 2,
            'community': 3,
            'ai_recommendations': 4,
            'corporate_training': 5,
        },
        'engagement': {
            'monthly_active_users_k': 9800,
            'avg_course_completion_pct': 42,
            'avg_rating': 4.6,
            'review_count_k': 2800,
            'social_followers_k': 8400,
            'app_store_rating': 4.7,
        },
        'content': {
            'total_courses': 7000,
            'instructors': 950,
            'languages': 29,
            'categories': 45,
            'new_courses_monthly': 180,
        }
    },
    'Udemy': {
        'color': '#A435F0',
        'founded': 2010,
        'model': 'Marketplace (Pay-per-course)',
        'hq': 'USA',
        'target': 'Self-learners / Professionals',
        'pricing': {
            'free_tier': True,
            'basic_monthly': 0,
            'pro_monthly': 16.58,
            'enterprise_monthly': 360,
            'annual_discount_pct': 0,
            'free_trial_days': 30,
        },
        'features': {
            'course_library': 5,
            'certifications': 3,
            'mentorship': 1,
            'job_placement': 1,
            'mobile_app': 5,
            'offline_access': 5,
            'live_sessions': 1,
            'community': 2,
            'ai_recommendations': 4,
            'corporate_training': 4,
        },
        'engagement': {
            'monthly_active_users_k': 15000,
            'avg_course_completion_pct': 28,
            'avg_rating': 4.4,
            'review_count_k': 8900,
            'social_followers_k': 5200,
            'app_store_rating': 4.5,
        },
        'content': {
            'total_courses': 210000,
            'instructors': 73000,
            'languages': 75,
            'categories': 213,
            'new_courses_monthly': 2200,
        }
    },
    'LinkedIn Learning': {
        'color': '#0A66C2',
        'founded': 2015,
        'model': 'Subscription (B2B)',
        'hq': 'USA',
        'target': 'Professionals / Enterprises',
        'pricing': {
            'free_tier': False,
            'basic_monthly': 0,
            'pro_monthly': 39.99,
            'enterprise_monthly': 580,
            'annual_discount_pct': 25,
            'free_trial_days': 30,
        },
        'features': {
            'course_library': 4,
            'certifications': 4,
            'mentorship': 1,
            'job_placement': 5,
            'mobile_app': 4,
            'offline_access': 4,
            'live_sessions': 2,
            'community': 4,
            'ai_recommendations': 5,
            'corporate_training': 5,
        },
        'engagement': {
            'monthly_active_users_k': 4200,
            'avg_course_completion_pct': 38,
            'avg_rating': 4.4,
            'review_count_k': 420,
            'social_followers_k': 12000,
            'app_store_rating': 4.4,
        },
        'content': {
            'total_courses': 21000,
            'instructors': 1400,
            'languages': 14,
            'categories': 60,
            'new_courses_monthly': 300,
        }
    },
    'Skillshare': {
        'color': '#00B884',
        'founded': 2010,
        'model': 'Subscription (Creator-led)',
        'hq': 'USA',
        'target': 'Creatives / Hobbyists',
        'pricing': {
            'free_tier': True,
            'basic_monthly': 0,
            'pro_monthly': 32,
            'enterprise_monthly': 159,
            'annual_discount_pct': 30,
            'free_trial_days': 30,
        },
        'features': {
            'course_library': 4,
            'certifications': 2,
            'mentorship': 2,
            'job_placement': 1,
            'mobile_app': 4,
            'offline_access': 3,
            'live_sessions': 3,
            'community': 5,
            'ai_recommendations': 3,
            'corporate_training': 2,
        },
        'engagement': {
            'monthly_active_users_k': 2100,
            'avg_course_completion_pct': 45,
            'avg_rating': 4.2,
            'review_count_k': 310,
            'social_followers_k': 2800,
            'app_store_rating': 4.3,
        },
        'content': {
            'total_courses': 35000,
            'instructors': 12000,
            'languages': 8,
            'categories': 28,
            'new_courses_monthly': 500,
        }
    },
    'edX': {
        'color': '#D63B3B',
        'founded': 2012,
        'model': 'Audit / Certificate',
        'hq': 'USA',
        'target': 'University Students / Professionals',
        'pricing': {
            'free_tier': True,
            'basic_monthly': 0,
            'pro_monthly': 149,
            'enterprise_monthly': 499,
            'annual_discount_pct': 0,
            'free_trial_days': 0,
        },
        'features': {
            'course_library': 4,
            'certifications': 5,
            'mentorship': 3,
            'job_placement': 2,
            'mobile_app': 3,
            'offline_access': 2,
            'live_sessions': 3,
            'community': 3,
            'ai_recommendations': 3,
            'corporate_training': 4,
        },
        'engagement': {
            'monthly_active_users_k': 3900,
            'avg_course_completion_pct': 35,
            'avg_rating': 4.5,
            'review_count_k': 680,
            'social_followers_k': 3100,
            'app_store_rating': 4.2,
        },
        'content': {
            'total_courses': 4000,
            'instructors': 3500,
            'languages': 18,
            'categories': 35,
            'new_courses_monthly': 90,
        }
    },
}

# ── BUILD FLAT DATAFRAMES ─────────────────────────────────────────────────────
pricing_rows, feature_rows, engagement_rows, content_rows = [], [], [], []

for name, data in competitors.items():
    p = data['pricing']
    pricing_rows.append({
        'company': name,
        'model': data['model'],
        'target': data['target'],
        'free_tier': p['free_tier'],
        'pro_monthly_usd': p['pro_monthly'],
        'enterprise_monthly_usd': p['enterprise_monthly'],
        'annual_discount_pct': p['annual_discount_pct'],
        'free_trial_days': p['free_trial_days'],
    })
    for feat, score in data['features'].items():
        feature_rows.append({'company': name, 'feature': feat, 'score': score})
    eng = data['engagement']
    engagement_rows.append({'company': name, **eng})
    cont = data['content']
    content_rows.append({'company': name, **cont})

pricing_df    = pd.DataFrame(pricing_rows)
features_df   = pd.DataFrame(feature_rows)
engagement_df = pd.DataFrame(engagement_rows)
content_df    = pd.DataFrame(content_rows)

# Save
pricing_df.to_csv('data/pricing.csv', index=False)
features_df.to_csv('data/features.csv', index=False)
engagement_df.to_csv('data/engagement.csv', index=False)
content_df.to_csv('data/content.csv', index=False)

with open('data/competitors_full.json', 'w') as f:
    json.dump(competitors, f, indent=2)

print(f"✅ Generated data for {len(competitors)} competitors")
print(f"\nPricing overview:")
print(pricing_df[['company','model','pro_monthly_usd','enterprise_monthly_usd']].to_string(index=False))


# ════════════════════════════════════════════════════════════════
# CHART 1: PRICING COMPARISON BAR
# ════════════════════════════════════════════════════════════════
colors = [competitors[c]['color'] for c in pricing_df['company']]

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor('#0A0F1E')
for ax in axes: ax.set_facecolor('#131929')

# Pro pricing
bars = axes[0].bar(pricing_df['company'], pricing_df['pro_monthly_usd'],
                   color=colors, edgecolor='none', width=0.6)
for bar, val in zip(bars, pricing_df['pro_monthly_usd']):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5,
                 f'${val:.0f}' if val > 0 else 'Free',
                 ha='center', fontsize=9, color='#E8EDF5', fontweight='bold')
axes[0].set_title('Pro Plan Monthly Price (USD)', color='#E8EDF5', fontsize=12, fontweight='bold', pad=12)
axes[0].tick_params(colors='#8892A4', labelsize=8)
axes[0].set_ylabel('USD / month', color='#8892A4')
axes[0].spines[:].set_color('#1E2A3A')
axes[0].yaxis.label.set_color('#8892A4')
plt.setp(axes[0].xaxis.get_majorticklabels(), rotation=25, ha='right')

# Enterprise pricing
bars2 = axes[1].bar(pricing_df['company'], pricing_df['enterprise_monthly_usd'],
                    color=colors, edgecolor='none', width=0.6)
for bar, val in zip(bars2, pricing_df['enterprise_monthly_usd']):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
                 f'${val:.0f}', ha='center', fontsize=9, color='#E8EDF5', fontweight='bold')
axes[1].set_title('Enterprise Plan Monthly Price (USD)', color='#E8EDF5', fontsize=12, fontweight='bold', pad=12)
axes[1].tick_params(colors='#8892A4', labelsize=8)
axes[1].set_ylabel('USD / month', color='#8892A4')
axes[1].spines[:].set_color('#1E2A3A')
axes[1].yaxis.label.set_color('#8892A4')
plt.setp(axes[1].xaxis.get_majorticklabels(), rotation=25, ha='right')

fig.suptitle('Pricing Comparison — EdTech Competitors', color='#00D4FF',
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('charts/01_pricing_comparison.png', bbox_inches='tight',
            facecolor='#0A0F1E', dpi=150)
plt.close()
print("✅ Chart 1 saved — pricing comparison")


# ════════════════════════════════════════════════════════════════
# CHART 2: FEATURE HEATMAP
# ════════════════════════════════════════════════════════════════
feature_pivot = features_df.pivot(index='feature', columns='company', values='score')
feature_labels = {
    'course_library': 'Course Library', 'certifications': 'Certifications',
    'mentorship': 'Mentorship', 'job_placement': 'Job Placement',
    'mobile_app': 'Mobile App', 'offline_access': 'Offline Access',
    'live_sessions': 'Live Sessions', 'community': 'Community',
    'ai_recommendations': 'AI Recommendations', 'corporate_training': 'Corporate Training'
}
feature_pivot.index = [feature_labels.get(i, i) for i in feature_pivot.index]

fig, ax = plt.subplots(figsize=(13, 7))
fig.patch.set_facecolor('#0A0F1E')
ax.set_facecolor('#131929')

cmap = sns.color_palette(['#1E2A3A', '#0D3B6E', '#0069A8', '#00A8C8', '#00D4FF'], as_cmap=True)
sns.heatmap(feature_pivot, annot=True, fmt='d', cmap='Blues', ax=ax,
            linewidths=0.5, linecolor='#0A0F1E',
            cbar_kws={'label': 'Score (1-5)', 'shrink': 0.8},
            annot_kws={'fontsize': 11, 'fontweight': 'bold', 'color': '#E8EDF5'})

ax.set_title('Feature Coverage Matrix — Score 1 (Weak) to 5 (Best-in-class)',
             color='#00D4FF', fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel('')
ax.set_ylabel('')
ax.tick_params(colors='#E8EDF5', labelsize=9)
plt.setp(ax.xaxis.get_majorticklabels(), rotation=20, ha='right', color='#E8EDF5')
plt.setp(ax.yaxis.get_majorticklabels(), color='#E8EDF5')
ax.collections[0].colorbar.ax.tick_params(colors='#8892A4')
ax.collections[0].colorbar.ax.yaxis.label.set_color('#8892A4')

plt.tight_layout()
plt.savefig('charts/02_feature_heatmap.png', bbox_inches='tight',
            facecolor='#0A0F1E', dpi=150)
plt.close()
print("✅ Chart 2 saved — feature heatmap")


# ════════════════════════════════════════════════════════════════
# CHART 3: ENGAGEMENT COMPARISON
# ════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.patch.set_facecolor('#0A0F1E')
for ax in axes: ax.set_facecolor('#131929')

companies = engagement_df['company']
eng_colors = [competitors[c]['color'] for c in companies]

# Completion rate
axes[0].barh(companies, engagement_df['avg_course_completion_pct'],
             color=eng_colors, edgecolor='none')
axes[0].set_title('Avg Course Completion %', color='#E8EDF5', fontsize=11, fontweight='bold')
axes[0].axvline(engagement_df[engagement_df['company']=='Internee.pk']['avg_course_completion_pct'].values[0],
                color='#00D4FF', linestyle='--', alpha=0.5, linewidth=1.5)
for ax in [axes[0]]:
    ax.tick_params(colors='#8892A4', labelsize=8)
    ax.spines[:].set_color('#1E2A3A')

# App store rating
axes[1].barh(companies, engagement_df['app_store_rating'],
             color=eng_colors, edgecolor='none')
axes[1].set_title('App Store Rating', color='#E8EDF5', fontsize=11, fontweight='bold')
axes[1].set_xlim(3.8, 5)
axes[1].tick_params(colors='#8892A4', labelsize=8)
axes[1].spines[:].set_color('#1E2A3A')

# Avg rating
axes[2].barh(companies, engagement_df['avg_rating'],
             color=eng_colors, edgecolor='none')
axes[2].set_title('Platform Avg Rating', color='#E8EDF5', fontsize=11, fontweight='bold')
axes[2].set_xlim(3.8, 5)
axes[2].tick_params(colors='#8892A4', labelsize=8)
axes[2].spines[:].set_color('#1E2A3A')

fig.suptitle('User Engagement Metrics — Platform Comparison',
             color='#00D4FF', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/03_engagement_comparison.png', bbox_inches='tight',
            facecolor='#0A0F1E', dpi=150)
plt.close()
print("✅ Chart 3 saved — engagement comparison")


# ════════════════════════════════════════════════════════════════
# CHART 4: POSITIONING MAP (Price vs Completion Rate)
# ════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(11, 7))
fig.patch.set_facecolor('#0A0F1E')
ax.set_facecolor('#131929')

for _, row in engagement_df.iterrows():
    name = row['company']
    price = pricing_df[pricing_df['company']==name]['pro_monthly_usd'].values[0]
    completion = row['avg_course_completion_pct']
    color = competitors[name]['color']
    size = min(row['monthly_active_users_k'] / 50, 800) + 80

    ax.scatter(price, completion, s=size, color=color, alpha=0.85,
               edgecolors='white', linewidth=0.8, zorder=3)
    offset_x = 3 if name != 'Internee.pk' else -5
    offset_y = 1.5 if name not in ['Udemy', 'edX'] else -3
    ax.annotate(name, (price, completion),
                xytext=(price + offset_x, completion + offset_y),
                fontsize=9, color='#E8EDF5', fontweight='bold')

# Quadrant lines
ax.axhline(50, color='#2A3A50', linewidth=1, linestyle='--', alpha=0.5)
ax.axvline(40, color='#2A3A50', linewidth=1, linestyle='--', alpha=0.5)
ax.text(1, 51.5, 'HIGH COMPLETION', color='#8892A4', fontsize=7.5, alpha=0.6)
ax.text(1, 26, 'LOW COMPLETION', color='#8892A4', fontsize=7.5, alpha=0.6)
ax.text(45, 51.5, 'PREMIUM + HIGH RETENTION', color='#8892A4', fontsize=7.5, alpha=0.6)

ax.set_xlabel('Pro Plan Monthly Price (USD)', color='#8892A4', fontsize=10)
ax.set_ylabel('Avg Course Completion Rate (%)', color='#8892A4', fontsize=10)
ax.set_title('Market Positioning Map\n(Bubble size = Monthly Active Users)',
             color='#00D4FF', fontsize=13, fontweight='bold', pad=15)
ax.tick_params(colors='#8892A4')
ax.spines[:].set_color('#1E2A3A')
ax.set_xlim(-5, 175)

plt.tight_layout()
plt.savefig('charts/04_positioning_map.png', bbox_inches='tight',
            facecolor='#0A0F1E', dpi=150)
plt.close()
print("✅ Chart 4 saved — positioning map")


# ════════════════════════════════════════════════════════════════
# SUMMARY INSIGHTS
# ════════════════════════════════════════════════════════════════
feature_pivot_T = features_df.pivot(index='company', columns='feature', values='score')
internee_features = feature_pivot_T.loc['Internee.pk']
avg_features = feature_pivot_T.drop('Internee.pk').mean()
gaps = (avg_features - internee_features).sort_values(ascending=False)

print("\n" + "="*60)
print("KEY INSIGHTS")
print("="*60)
print(f"\nInternee.pk vs Competitor Avg — Feature Gaps:")
for feat, gap in gaps.items():
    arrow = "↓ BEHIND" if gap > 0.5 else ("↑ AHEAD" if gap < -0.3 else "≈ PARITY")
    print(f"  {feat:<25} {arrow} ({gap:+.1f})")

best_completion = engagement_df.loc[engagement_df['avg_course_completion_pct'].idxmax(), 'company']
internee_completion = engagement_df[engagement_df['company']=='Internee.pk']['avg_course_completion_pct'].values[0]
print(f"\n  Internee.pk completion rate: {internee_completion}% (industry best: {best_completion})")
print(f"  Internee.pk pro price: ${pricing_df[pricing_df['company']=='Internee.pk']['pro_monthly_usd'].values[0]:.2f}/mo — most affordable in market")
print(f"\n✅ All 4 charts saved")
print(f"✅ Data saved to /data/")
