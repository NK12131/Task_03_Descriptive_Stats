# CROSS_DATASET.md — Task 03 / Milestone B

## Cross-Platform Comparison: Facebook Ads, Facebook Posts, Twitter/X Posts

## Dataset Shapes

| Dataset | Rows | Columns |
|---|---|---|
| FB Ads | 246,745 | 43 |
| FB Posts | 19,009 | 56 |
| Tweets | 27,304 | 47 |

## Shared Columns (27 total)

Columns present in all three datasets:

- `advocacy_msg_type_illuminating`
- `attack_msg_type_illuminating`
- `covid_topic_illuminating`
- `cta_msg_type_illuminating`
- `economy_topic_illuminating`
- `education_topic_illuminating`
- `engagement_cta_subtype_illuminating`
- `environment_topic_illuminating`
- `foreign_policy_topic_illuminating`
- `fraud_illuminating`
- `freefair_illuminating`
- `fundraising_cta_subtype_illuminating`
- `governance_topic_illuminating`
- `health_topic_illuminating`
- `image_msg_type_illuminating`
- `immigration_topic_illuminating`
- `incivility_illuminating`
- `issue_msg_type_illuminating`
- `lgbtq_issues_topic_illuminating`
- `military_topic_illuminating`
- `race_and_ethnicity_topic_illuminating`
- `safety_topic_illuminating`
- `scam_illuminating`
- `social_and_cultural_topic_illuminating`
- `technology_and_privacy_topic_illuminating`
- `voting_cta_subtype_illuminating`
- `womens_issue_topic_illuminating`

## Numeric Shared Columns (27)

### `advocacy_msg_type_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.5486 | 0.5493 | 0.5637 |
| `median` | 1.0000 | 1.0000 | 1.0000 |
| `std` | 0.4976 | 0.4976 | 0.4959 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `attack_msg_type_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.2719 | 0.2167 | 0.3076 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.4449 | 0.4120 | 0.4615 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `covid_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0249 | 0.0524 | 0.0076 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.1557 | 0.2228 | 0.0869 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `cta_msg_type_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.5728 | 0.1328 | 0.1097 |
| `median` | 1.0000 | 0.0000 | 0.0000 |
| `std` | 0.4947 | 0.3394 | 0.3125 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `economy_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.1221 | 0.0904 | 0.1602 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.3274 | 0.2867 | 0.3668 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `education_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0143 | 0.0150 | 0.0184 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.1188 | 0.1215 | 0.1345 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `engagement_cta_subtype_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.1249 | 0.0909 | 0.0669 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.3306 | 0.2874 | 0.2499 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `environment_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0212 | 0.0223 | 0.0285 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.1442 | 0.1475 | 0.1665 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `foreign_policy_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0053 | 0.0369 | 0.0423 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.0724 | 0.1885 | 0.2012 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `fraud_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 27,304 |
| `mean` | 0.0026 | 0.0086 | 0.0027 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.0513 | 0.0925 | 0.0523 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 0.0% |

### `freefair_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 27,304 |
| `mean` | 0.0064 | 0.0028 | 0.0014 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.0798 | 0.0532 | 0.0378 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 0.0% |

### `fundraising_cta_subtype_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.2285 | 0.0184 | 0.0079 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.4199 | 0.1344 | 0.0884 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `governance_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0256 | 0.0311 | 0.0230 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.1581 | 0.1736 | 0.1498 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `health_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.1092 | 0.0487 | 0.0557 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.3119 | 0.2152 | 0.2293 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `image_msg_type_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.2227 | 0.1486 | 0.2264 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.4161 | 0.3557 | 0.4185 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `immigration_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0336 | 0.0408 | 0.0653 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.1801 | 0.1979 | 0.2471 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `incivility_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.1875 | 0.1279 | 0.1786 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.3903 | 0.3340 | 0.3830 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `issue_msg_type_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.3816 | 0.4603 | 0.5077 |
| `median` | 0.0000 | 0.0000 | 1.0000 |
| `std` | 0.4858 | 0.4984 | 0.4999 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `lgbtq_issues_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0032 | 0.0034 | 0.0031 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.0567 | 0.0579 | 0.0553 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `military_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0022 | 0.0056 | 0.0110 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.0466 | 0.0745 | 0.1042 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `race_and_ethnicity_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0124 | 0.0216 | 0.0154 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.1108 | 0.1453 | 0.1231 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `safety_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0337 | 0.0322 | 0.0376 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.1805 | 0.1765 | 0.1902 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `scam_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 18,060 | 26,034 |
| `mean` | 0.0716 | 0.0202 | 0.0124 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.2579 | 0.1407 | 0.1105 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 5.0% | 4.7% |

### `social_and_cultural_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.1058 | 0.0617 | 0.0520 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.3076 | 0.2406 | 0.2220 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `technology_and_privacy_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0012 | 0.0021 | 0.0020 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.0340 | 0.0452 | 0.0451 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `voting_cta_subtype_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.1438 | 0.0234 | 0.0168 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.3509 | 0.1512 | 0.1285 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

### `womens_issue_topic_illuminating`

| Stat | FB Ads | FB Posts | Tweets |
|---|---|---|---|
| `count` | 246,745 | 19,009 | 26,034 |
| `mean` | 0.0809 | 0.0255 | 0.0233 |
| `median` | 0.0000 | 0.0000 | 0.0000 |
| `std` | 0.2727 | 0.1575 | 0.1509 |
| `min` | 0.0000 | 0.0000 | 0.0000 |
| `max` | 1.0000 | 1.0000 | 1.0000 |
| `null%` | 0.0% | 0.0% | 4.7% |

## Categorical Shared Columns (0)

## Key Observations

### Call-to-Action usage differs sharply by platform

Ads are the most CTA-heavy format by a large margin — 57% of ads contain a CTA versus only 13% of Facebook posts and 11% of tweets. Within CTAs, the difference is even more pronounced for fundraising (ads: 23%, posts: 2%, tweets: 1%) and voting mobilization (ads: 14%, posts: 2%, tweets: 2%). This confirms that paid advertising is the primary vehicle for direct-action political messaging, while organic content on both platforms serves a more informational or advocacy role.

### Issue-based messaging increases as you move from paid to organic

The proportion of issue-based messaging increases consistently from ads (38%) to Facebook posts (46%) to tweets (51%). The median for tweets is 1 — meaning the majority of tweets in this dataset are classified as issue-based content. Organic political communication on both platforms is more substantively policy-oriented than paid advertising.

### Twitter/X carries the most attack messaging

Tweets have the highest rate of attack messaging (31%) compared to ads (27%) and Facebook posts (22%). This is consistent with the broader character of X/Twitter as a platform that rewards combative and confrontational content. Facebook posts are the least attack-oriented of the three.

### Scam flags are concentrated in ads

The scam flag rate is 7.2% for ads versus 2% for posts and 1.2% for tweets — nearly six times higher in ads than in tweets. This likely reflects both the higher volume of low-quality political advertising on Facebook and the fact that the Illuminating Project's scam detection was designed with ad content in mind. The 5% null rate for scam in Facebook posts also suggests incomplete scoring coverage for that dataset.

### Null rates reveal data collection differences

The Twitter dataset has a consistent 4.7% null rate across all illuminating columns except `freefair_illuminating` and `fraud_illuminating`. This suggests approximately 1,270 tweets were not scored by the Illuminating Project at all, rather than having individual fields missing. The FB Ads dataset has zero nulls across all illuminating columns, indicating complete scoring coverage. This difference in null patterns is itself a data quality signal worth noting.

### Columns unique to each platform reflect platform structure

The 61 platform-specific columns tell you as much as the shared ones. FB Ads has spend, impressions, and audience size — the advertiser's view of reach. FB Posts has engagement reactions (Like, Love, Haha, Angry, Sad) and video metrics — the organic performance view. Twitter has retweet, reply, quote, and view counts — the virality and conversation view. Only two columns exist in exactly two datasets (`election_integrity_Truth_illuminating` and `illuminating_scored_message`, both in Ads and Tweets but not Posts), which points to a labeling inconsistency in the FB Posts data where these two columns appear merged into a single malformed column name.