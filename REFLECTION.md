# REFLECTION.md — Task 03 / Milestone B

## Making a Descriptive Statistics System Dataset-Agnostic

---

### How much of your Milestone A code could you reuse without modification? What broke when you pointed it at a new dataset, and what does that tell you about the assumptions baked into your original design?

Most of the statistical computation code transferred without any changes — the functions that compute mean, std, median, min, max, and mode are purely mathematical and have no opinion about what columns they operate on. That core was about 60% of the codebase and required zero modification.

What broke immediately was everything that assumed a specific schema. The Milestone A scripts had hardcoded references to `estimated_spend`, `estimated_impressions`, and `estimated_audience_size` as the numeric columns of interest. They assumed `page_id` and `ad_id` were the grouping keys. They assumed the file was always `fb_ads_president_scored_anon.csv`. None of that survived contact with the Facebook Posts dataset, which has columns like `Facebook_Id`, `Likes`, `Total Interactions`, and `Overperforming Score` — a completely different shape.

What this revealed is that my original design had made a category error: I had written *analysis code* when I thought I was writing *statistics code*. True statistics code computes summaries over whatever columns it receives. Analysis code knows which columns matter for a specific domain. Milestone A was analysis code dressed up as statistics code, and Milestone B forced me to separate the two properly.

---

### What strategies did you use to make your code dataset-agnostic? Did you parameterize column names? Use dynamic type detection? Something else?

Four strategies, applied in combination:

**Command-line arguments** replaced the hardcoded filename. Every script now takes the CSV path as a positional argument, which is the most basic form of generalization and should have been in Milestone A.

**Dynamic type inference** replaced the hardcoded list of numeric columns. The `infer_type()` function attempts to parse each column as float and classifies it as numeric if at least 80% of non-missing values succeed. This correctly identifies `estimated_spend` as numeric in the ads dataset, `Likes` as numeric in the posts dataset, and `retweetCount` as numeric in the Twitter dataset — without being told any of those names.

**Priority-ordered candidate lists** replaced hardcoded grouping keys. The `detect_group_keys()` function checks each dataset's column names against a ranked list of known identifier patterns: `page_id` → `account_id` → `user_id` → `Facebook_Id` for the primary group, `ad_id` → `post_id` → `tweet_id` → `id` for the secondary group. The first match wins. This produced the right grouping for all three datasets automatically.

**Dict-string heuristics** replaced the hardcoded dict-string parsing that was specific to the ads dataset. The `_looks_like_dict_string()` function checks whether a sample of values starts with `{`. This correctly triggers on `delivery_by_region` and `demographic_distribution` in the ads dataset and correctly skips all columns in the posts and Twitter datasets.

The 80% threshold in type inference deserves a note: it was chosen by inspecting the data, not derived from first principles. A dataset where 85% of a column is numeric but 15% is the string `"N/A"` would correctly be classified as numeric. A lower threshold would risk calling ID columns numeric. That number is a tunable parameter that would need adjustment for a different domain.

---

### For the shared columns across datasets, did the three platforms tell the same story or different ones? What might explain the differences?

They tell meaningfully different stories, and the differences are more informative than the similarities.

The 27 shared columns are all Illuminating Project binary classification flags — the same scoring framework applied to content from three different platforms. Where the numbers converge, the signal is consistent: advocacy messaging is prevalent everywhere (~55%), LGBTQ issues are rare everywhere (~0.3%), and technology/privacy is nearly absent (<0.2%). These are platform-independent features of the 2024 presidential election content landscape.

Where the numbers diverge is more interesting. Call-to-action messaging is 57% in ads but only 13% in Facebook posts and 11% in tweets. Fundraising CTAs are 23% in ads versus 2% and 1% in organic content. Voting mobilization CTAs follow the same pattern. This reflects a real structural difference: paid advertising exists to drive action, organic posting exists to communicate. The platform is the same in two cases (Facebook), but the content type — paid vs organic — produces completely different messaging distributions.

Attack messaging is highest on Twitter (31%) and lowest on Facebook posts (22%), with ads in between (27%). This is harder to explain from the data alone. It could reflect the account composition in each dataset, the period of the election cycle captured, or genuine platform-level differences in what content performs well. Twitter's architecture — reply threads, quote tweets, viral amplification of combative content — plausibly encourages more attack messaging than Facebook's feed algorithm.

The scam flag difference is the starkest: 7.2% in ads versus 1.2% in tweets. Political advertising on Facebook is flagged as potentially deceptive at six times the rate of Twitter posts. Whether this reflects real differences in ad content quality, differences in how the Illuminating Project's classifier was trained, or simply that the classifier was developed with ad content in mind is an open question the data cannot answer on its own.

---

### If you were handing this system to a colleague who needed to analyze a completely different dataset — say, a public health survey or a financial transaction log — what would they need to change? What would just work?

**What would just work:** the entire statistical computation layer. Mean, median, std, min, max, mode, unique counts, missing value rates, top-N values — all of these are generic and require no changes. The encoding fallback chain (utf-8-sig → utf-8 → latin-1) would handle most real-world CSV files. The progress indicator for large files would work. The output formatting would work.

**What would need attention:**

The 80% numeric threshold might need adjustment. A survey dataset with a five-point Likert scale stored as integers would be classified as numeric, which is correct. But a column like `zip_code` stored as integers would also be classified as numeric, which is wrong — zip codes should be categorical. The current heuristic has no way to distinguish these without column name patterns or domain knowledge.

The dict-string expansion is ads-specific and would harmlessly do nothing on a survey or financial dataset, but the detection logic (`_looks_like_dict_string()`) might trigger on columns that happen to contain JSON-like strings for legitimate reasons, such as a notes or description field.

The grouping key detection would likely fail to find meaningful groups in a very different schema. A public health survey might group by `respondent_id`, `county`, or `age_group` — none of which appear in the current candidate list. A colleague would need to extend the candidate list or add a `--group-by` argument to pass column names explicitly.

The cross-dataset comparison script assumes the datasets share a common set of column names. For a public health dataset with no overlap with election data, it would report zero shared columns, which is correct but not useful. The script would need to be pointed at datasets from the same study or with intentionally aligned schemas.

---

### How has your opinion of pure Python vs. Pandas vs. Polars evolved across three tasks? Has repeated use changed your initial impressions?

My initial impression after Milestone A was roughly: Pandas is the practical choice, pure Python is the educational choice, Polars is the fast choice. That ranking holds, but the reasoning has become more nuanced.

Pure Python has grown in my estimation — not as a production tool, but as a verification tool. Running it in parallel with the library scripts caught a real issue in Milestone B: Polars showing `estimated_audience_size_lower` as 100% null while pure Python showed the column as entirely missing, which confirmed the Polars output was a dict-string detection artifact rather than a data problem. Pure Python's transparency is not just pedagogically valuable; it is analytically useful as a ground-truth reference.

Pandas remains the right default for most work. The API is well-documented, the error messages are readable, and `groupby().agg()` is genuinely expressive once you understand it. The main thing that has shifted is my awareness of its silent failure modes — columns silently excluded from `describe()`, NaN values silently dropped from aggregations. These are not bugs but they require active attention, and I now read Pandas output more carefully than I did in Milestone A.

Polars impressed me most on the generalization task. Its strict type system caught schema differences that Pandas would have absorbed quietly. When the Twitter dataset stored the illuminating flags as `Float64` instead of `Int64` (because of the 4.7% nulls), Polars made that visible immediately in the schema output. Pandas loaded them as `float64` too but did not draw attention to the distinction. The expression API is still the steepest part of the learning curve, but for large-scale production work where correctness matters as much as speed, Polars is the better choice.

---

### Can coding AI tools produce useful code for the generalization problem? What did you observe?

AI tools are good at generalizing when the generalization is structurally simple — replacing a hardcoded filename with an argument, adding a loop over multiple files, making column names into parameters. These are mechanical transformations and AI tools handle them well.

Where they struggled was with the deeper generalization problem: replacing domain knowledge with heuristics. When asked to make a script that works on any CSV, AI-generated code tends to produce one of two things: a script that uses `df.select_dtypes('number')` to find numeric columns (which silently misclassifies ID columns and string-encoded numbers), or a script that asks the user to specify column names upfront (which defeats the purpose of generalization). The `infer_type()` 80% threshold and the `detect_group_keys()` priority-ordered candidate list — the two decisions that actually made the generalization work — came from reasoning about what makes a column numeric or what makes a column a grouping key, not from AI output.

The more useful contribution of AI tools in this milestone was scaffolding: generating the argument parsing boilerplate, the encoding fallback loop, and the output formatting code. These are repetitive but important, and having them drafted quickly freed up time for the harder design decisions.

The honest summary is that AI tools accelerated the parts of generalization that are mechanical and did not add much to the parts that require data intuition. The default recommendation — use `df.select_dtypes()` and hardcode your grouping columns — is not wrong for a one-off analysis, but it does not scale to a system that needs to work across unknown schemas.
