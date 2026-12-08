# Customer segmentation for a UK online retailer

## The question
Which groups of customers does this business have, and how might it treat each one differently?

The business was identified to have at least four different groups. It contains a small set of Best customers (16%) bring in around 64% of the whole revenue, so it should be a priority to keep them. They also have Regular customers that could be encouraged to order more often. Recent low spenders could be encouraged to place their next order. Finally, the Lapsed customers are the largest group, but bring in only 7% of the revenue, so an idea with a low-cost win-back email should be enough before spending more.

Customer segmentation was a good choice here, because after taking a look at the data, I have learnt that this dataset contained different customer behaviours, and only a few percentage accounted for the whole revenue, therefore, treating everyone the same made little sense here.

## Key findings
| Segment | Share of customers | Share of revenue | Idea to test |
|---|---|---|---|
| Best | 16.3% | 64.4% | Reward and retain |
| Regular | 27.5% | 24.0% | Encourage more frequent orders |
| Recent low spenders | 20.5% | 5.1% | Prompt the next order |
| Lapsed | 35.7% | 6.6% | Low-cost win-back email |

Shares cover customers with a CustomerID.

## Approach
1. `01_audit_and_clean.py`: check data quality, remove exact duplicates, flag returns and non-product rows.
2. `02_exploratory_analysis.ipynb`: explore sales and build Recency, Frequency and Monetary (RFM) measures.
3. `03_segmentation.ipynb`: log transform, standardise and group with K-means.

## Choices and limitations
- K=2 gave the best silhouette score (0.43). I chose K=4 (0.33) for more actionable groups, which overlap.
- Sales without a CustomerID (14.7% of gross product sales) are not segmented.
- The data covers about one year, so new customers and one-time buyers are hard to tell apart.
- Cancelled orders still count towards Frequency and Recency.
- The suggested actions have not been tested.

## How to run
1. Download the dataset and put `Online_Retail.xlsx` (this exact name) in the project folder.
2. `python -m pip install -r requirements.txt`
3. Run files 01, 02 and 03 in order.

## Data
Chen, D. (2015). Online Retail [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33 (CC BY 4.0)
