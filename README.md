# Analyzing Replications

The scores below summarize judgments about abstracts. Each abstract gets
one score per dimension when rated, with partial credit. The files do not
count how many individual results passed. For instance, the manual
robustness scores sum to 92.7 across 133 ratings, for an average of 69.70
on a 100-point scale. Only 71 received full credit.

## Comparing the same abstracts

Run `python3 compare_scores.py` with pandas installed to reproduce this
table from the saved files. Each row uses URLs with identical abstract
text in all three files and both scores present for that dimension.
Scores are multiplied by 100. The last column averages the absolute
difference between the two scores for each abstract.

| Dimension | Pairs | Manual | Model | Mean absolute gap |
| --- | ---: | ---: | ---: | ---: |
| Reproduction | 128 | 95.70 | 88.59 | 13.52 |
| Robustness | 127 | 68.35 | 75.63 | 30.35 |
| Materials | 130 | 94.23 | 95.42 | 7.65 |

The two robustness averages differ by about 7 points, yet the scores
differ by about 30 points per abstract on average. Neither rating
independently establishes what happened in the underlying study.

The original comparison below used different sets of ratings. Of 191
URLs, the manual file has 134 reproduction, 133 robustness and 136
materials scores. The model file has 183 scores per dimension, including
scores for three missing-abstract notices (98, 159 and 163). The notebook
now skips missing abstracts. The saved scores remain unchanged. Manual
texts for 9 and 62 differ from the scraped versions. The table excludes
those URLs and treats blank and NA scores as missing.

## Original post excerpt

"For the last many years, https://i4replication.org/ has been helping replicate papers in prominent economics and political science journals (and two general interest journals). To find out how well the studies replicate, I scraped the abstracts of the 192 or so discussion papers based on the replication attempts (see here). I excluded replication attempts that were not targeted toward a particular paper. I also excluded authors' responses. I coded the abstracts on three dimensions:

1. Could we reproduce the results reported in the paper with the code and data provided (excluding notable data and coding errors)?
2. Are the results "robust" on whatever criteria replicators used? The robustness tests that the studies were subjected to varied considerably. Most commonly, replicators tried alternate specifications (as chosen by the reviewers) and different ways to cluster the standard error. A few tried replicating on different data, dropping "outliers," etc.
3. Was the data and code posted reasonably complete to allow replicators to replicate independently?
   
I was generous in my coding. For instance, I didn't penalize minor errors that had a "slight" impact on the results. (The coded data is posted here.) Nearly 96% of the results were "computationally reproducible." These results were subject to robustness tests that spanned a wide spectrum, from trying to replicate on new data to testing robustness to specifications. About 70% of the results are "robust." Lastly, about 95% of the studies seemed to have data and code in good enough order that replicators could get to the other side without too much hand-holding.

For form's sake, I had to ask ChatGPT the same. The commensurate numbers are 88%, 74%, and 95%."

https://www.gojiberries.io/results-may-vary/
