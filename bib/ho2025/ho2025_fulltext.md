## A ROSETTA STONE FOR AI BENCHMARKS

Anson Ho † , Jean-Stanislas Denain † , David Atanasov † , Samuel Albanie ‡ , Rohin Shah ‡

## ABSTRACT

Most AI benchmarks saturate within years or even months after they are introduced, making it hard to study long-run trends in AI capabilities. To address this challenge, we build a statistical framework that stitches benchmarks together, putting model capabilities and benchmark difficulties on a single numerical scale. This acts as a 'Rosetta Stone", allowing us to compare models across a wide range of abilities and time, even if they are not evaluated on the same benchmarks. Moreover, this works without assuming how capabilities evolve across time or with training compute. We demonstrate three applications of this framework. First, we use it to measure the speed of AI progress over time, and to forecast future AI capabilities. Second, we estimate the rate of improvements in algorithmic efficiency, finding estimates that are higher, but broadly consistent with prior work. Finally, we find that our approach can be used to detect rapid accelerations in AI progress.

## 1 Introduction

Researchers typically use benchmarks to track AI progress, but each benchmark only gives a narrow picture of AI capabilities. Individual benchmarks saturate quickly, making it hard to study trends over long time periods. Moreover, we can only compare two models if they are evaluated on the same benchmark, which is often not the case in practice.

In this paper, we introduce a simple statistical framework that addresses these challenges. By analyzing a wide collection of existing results, our method 'stitches' these disparate benchmarks together, translating their scores onto a single, quantitative scale. This thus acts as a 'Rosetta Stone" for different benchmarks, allowing us to compare models evaluated on different benchmarks, and across long periods of time.

<!-- image -->

† Epoch AI. ‡ Google DeepMind. This work was financially supported by Google DeepMind. Correspondence to anson@epoch.

- ai . All code can be found at: https://github.com/epoch-research/benchmark-stitching .

Unlike some prior work on building aggregate capability metrics (Kwa et al. 2025; Ruan, Maddison, and Hashimoto 2024), our framework involves minimal assumptions, e.g. it does not postulate any relationship between training compute or task length and model performance. This helps it flexibly capture what AI practitioners want to measure, and gives them the option to build new benchmarks to incorporate into the framework. Relatedly, unlike approaches based on ELO scores (Zheng et al. 2023) our framework does not require crowdsourcing data collection. This makes it extremely cheap to implement.

Our framework opens several further possibilities. For one, it allows us to determine the relative difficulties of different benchmarks, not just model capabilities. 1 Moreover, by stitching together benchmarks with different difficulties, we can construct longer time-series of model capabilities - these show a linear increase in estimated capabilities over time, despite our framework not incorporating any information about time or compute.

We can then use these time-series to perform simple forecasts of future capabilities, and estimate the rate of algorithmic improvements, yielding results consistent with prior work. Finally, our framework makes it possible to detect rapid accelerations in model capabilities, a process which has been hypothesized to occur through the automation of AI R&amp;D (Kokotajlo et al. 2025).

In this paper, we demonstrate all of these possibilities. The approach developed in this work is also applied in the Epoch Capabilities Index with continuously updated data, using a rescaled normalization scheme for interpretability.

## 2 Methodology

## 2.1 Model

The core of our approach is to fit a statistical model that represents model capabilities and benchmark difficulties on a single numerical scale, similar in spirit to Item Response Theory (Public Health 2025; see Section A).

To estimate these capabilities and difficulties, we need to relate them to benchmark scores. We attempt to do this using the simplest statistical framework possible: we suppose that a model's benchmark accuracy scales roughly linearly with capability, unless the benchmark is too easy or too hard, in which case it gets 100% or 0% respectively. 2 In practice, we expect the transitions from 'too easy" to 'linear scaling with capability" to 'too hard" to be relatively smooth, so we approximate this behavior using a sigmoidal relationship. 3 Indeed, benchmark scores generally do show a roughly sigmoidal relationship with compute scaling and with time (e.g. see Owen 2024), so we choose a model that reflects this:

<!-- formula-not-decoded -->

Here score ( m,b ) represents the score that a model m would attain on a benchmark b , which is bounded between 0% and 100%. The capabilities of the model are given by C m and the difficulty of the benchmark is given by D b , and the difference between these two strongly influences benchmark scores. In particular, a difference C m -D b = 0 corresponds to achieving a score of 50%. 4 Finally, the slope parameter α b controls the spread in difficulty of the tasks on benchmark b .

This model rests on the assumption that AI model capabilities can be cleanly captured by a single number, which is of course not the case, but we opt for it nevertheless. The primary reason for this is simplicity: approaches to stitching together disparate benchmarks remain largely untested, and our objective was to observe whether the simplest formulation of this approach (with a single quantitative scale) would yield informative results. As we will see, even this simple approach yields results that appear consistent with expert assessments of model capabilities, as well as estimates of algorithmic progress in the literature (Ho, Besiroglu, et al. 2024). This thus gives us confidence that our modeling approach is useful, and we welcome future work that builds upon this assumption (see Section 4).

## 2.2 Data

To fit this model, we need a dataset of different performance ( m,b ) values, where our goal is to estimate α b , C m , and D b for all m and b . We obtain this data from Epoch AI's collection of benchmarking data, which consists of data from two sources:

- Internal data : Benchmarking data from Epoch AI's internal evaluations, using consistent evaluation setups. These benchmarks generally include a fair degree of overlap, where many of the same models are evaluated

1 This is akin to how chess tactics puzzles have ELO scores, not just human players.

2 Model performance could plateau below 100% performance due to errors in the benchmark. It could also start above 0% - for example, four-option multiple choice question benchmarks typically have a baseline performance of 25%, corresponding to uniform random guessing.

3 We relax this assumption in Appendix E.4.

4 If the bounds are not 0% and 100%, then this may vary - in general, this corresponds to the midpoint of the sigmoid.

across a large fraction of these internal benchmarks. Example internal benchmarks include FrontierMath (Glazer et al. 2024) and GPQA Diamond (Rein, Hou, et al. 2023).

- External data : Benchmarking data that is stored in Epoch AI's benchmarking repositories, but collected from external sources. These generally do not use the same scaffold for different models on the same benchmark (though how much variation there is in the evaluation setup depends on the specific external benchmark). Example such benchmarks include MMLU (Hendrycks, Burns, Basart, et al. 2021) and BIG-Bench Hard (Suzgun et al. 2022).

In order to ensure that the model fits well, we further filter out models that have only been evaluated on ≤ 3 of the benchmarks. This means that the resulting data has more model overlap across different benchmarks, that help calibrate the estimates of C m and D b . 5

In total, we fit the statistical model on 179 models and 38 benchmarks, with a total of 1324 performance scores. We provide more details about this data in Appendix B.

## 2.3 Optimization

We initialize the model capabilities C m and benchmark difficulties D b at 0, and the benchmark slopes α b at 1. We then fit Equation 1 using standard least squares regression using scipy's optimize.least\_squares function, together with L 2 regularization with a default regularization strength of 0.1. This fitting process usually takes several seconds at most to complete, using the function's default optimization algorithm (Trust Region Reflective algorithm).

During this stage we also address the model's identifiability issues, where multiple different sets of α b , C m , D b arrive at the same predicted performance ( m,b ) . This occurs in two ways:

1. Multiplicative rescale : The model fits the data equally well with { α b , C m , D b } and a rescaled version { kα b , C m k , D b k } for some factor k ∈ R \ { 0 } .
2. Additive shift : The model fits the data equally well independent of the absolute values of C m and D b . So C m + δ and D b + δ would in theory yield just as good of a model fit, for some δ ∈ R .

These identifiability issues render it hard to compare the model predictions across different fits, e.g. with more or less data. To address this, we remove two degrees of freedom. We choose one benchmark (e.g. WinoGrande) and fix its slope α WinoGrande = 1 , and we then shift all estimates of C m and D b such that D WinoGrande = 0 . Furthermore, we initialize all benchmark slopes to 1 and all estimated capabilities and benchmark difficulties to 0.

## 3 Results

## 3.1 Determining model capabilities and benchmark difficulties

Fitting the model gives a set of model capabilities and benchmark difficulties - we show how these vary with time in Figure 1. This reveals that both the model capabilities and benchmark difficulties have been increasing over time. In order to validate that the model fit is reasonable, we also check the rankings more explicitly, and we show examples of this in Figure 2.

The first thing to note is that these rankings broadly match user experience of the relative capabilities of models. For example, Figure 2a depicts recent models like GPT-5 as more capable than earlier models like o3, as one might expect.

Second, our approach also makes it possible to compare the relative difficulties of benchmarks. For example, Figure 2b illustrates how FrontierMath Tier 4 is substantially more challenging than VPCT. In fact, our estimates suggest that the most challenging benchmarks are still substantially harder than current state-of-the-art models are capable (see Figure 1). That said, we think it is likely that these benchmark difficulties are somewhat overestimated. In particular, the newest benchmarks that we've included also tend to have few data points where models perform well. As a result, most of the data points tend to be at the 'flat part of the sigmoid" in Equation 1, overestimating the benchmark's true difficulty. 6 These benchmark difficulties also have much higher uncertainties, as indicated by the 'error bars" in Figure 2b.

## 3.1.1 Interpreting estimated capabilities and difficulties

So far we've primarily considered the relative model capabilities and benchmark difficulties, but how do we interpret this in a more absolute and quantitative way? Just looking at the estimated capability number isn't too informative, e.g.

5 We vary this assumption in Appendix E, and find that our results remain very similar.

6 This is very analogous to the issue pointed out in Owen 2024, where forecasting future language model performance is especially hard before the 'steep part of the sigmoid" is reached.

<!-- image -->

Figure 1: Estimated model capabilities C m and benchmark difficulties D b over time. 0 corresponds to the difficulty of the WinoGrande benchmark. We determine error bars through sensitivity analysis. Specifically, we perturb one model's capabilities and calculate the L 2 distance between the perturbed and original capability/difficulty sets. The error bars indicate the perturbation magnitude required to increase the loss by 5%. We do the same with benchmark difficulties.

<!-- image -->

(a) Model capabilities ranking

(b) Benchmark difficulties ranking

Figure 2: When looking at the most capable models and most challenging benchmarks, our framework's predictions broadly match our intuitions from using models in practice. For example, the state-of-the-art model at the time of writing is GPT-5 or GPT-5.1.

it's not clear what it means for GPT-5 to have an estimated capability of around 2.6. Instead, we think there are two main approaches for understanding the quantitative scale that follows from our framework.

Looking at capabilities differences relative to a pair of well-known models . For example, many AI researchers have used both GPT-4 and GPT-5, and they can interpret capabilities in terms of 'GPT-4-to-GPT-5 jumps". Under this framing, o1-mini (high) is half a 'GPT-4-to-GPT-5 jump" better than GPT-4.

We look at models rather than benchmarks because these are probably more familiar to people, based on the models that they've used. However, there remain issues with this approach. For one, intuitions about AI models are often vague - suppose future AI systems are two 'GPT-4-to-GPT-5 jumps" better than the current state-of-the-art. What tasks should we expect these AI systems to be able to perform? Moreover, it's not clear how much our intuitions of the difference in 'model capabilities" can be trusted.

Mapping estimated model capabilities to task time horizons . Given the shortcomings of the prior approach, we also consider an alternative approach. This technique is based on Kwa et al. 2025, which looks at how long it typically takes humans to complete a task that AIs can complete at a certain success rate. For simplicity, we'll refer to this metric as the 'time horizon".

The idea is then to try and map the estimated model capabilities to the time horizons for different models - if the correlation seems sufficiently high, we can support the previous intuition with a more interpretable time horizon metric. We do this by looking at the models in Kwa et al. 2025's time horizon data. We then randomly choose around 60% of these models to fit a linear map from the estimated capabilities to the logarithm of the time horizon, using the remaining 40% for validation.

We find a high correlation between the estimated capability score and the log time horizon, with R 2 = 0 . 85 , as shown in Figure 3. Moreover, this approach of predicting time horizons outperforms an approach based on individual benchmarks For example, if we attempt to fit a linear model between the logit of GPQA diamond performance and the log time horizon, we instead get an R 2 of 0.75. 7 Doing this with FrontierMath yields a higher R 2 of 0.97, but this might just be because there are substantially fewer models that overlap with the METR data (i.e. around 10 data points). With fewer data points, it becomes much easier to obtain very high correlations. More generally, out of the 38 benchmarks that we consider in our analysis, 20 of the benchmarks do not have enough data to perform the analysis (i.e. there are fewer than 5 common datapoints between the METR time horizon data and the benchmark's data). Out of the remaining 18 benchmarks, the median R 2 is 0.62. 8

Given that there seems to be a strong correlation, we can relate the estimated capabilities to the time horizon based on the transformation time horizon = exp(3 . 69 × C m -4 . 58) . This gives us an alternative way of interpreting the trends we consider in Section 3.2.

## 3.1.2 Are models optimized for different objectives?

Our framework assumes that model capabilities can be fully represented by a single number. However, different AI labs may be optimizing for different capabilities, such that some models may be better than others on some metrics, while being worse on others 9 .

We can see this by inspecting our model's residuals: given just an estimated model capability, benchmark difficulty, and benchmark slope, what score does our framework predict the model will obtain on the benchmark, and how does this compare to the model's actual score? We plot predicted against actual scores in Figure 20, and find that our framework makes good predictions on benchmarks with a sufficient number of data points: the average R 2 value is 0.71 for benchmarks with more than 25 scores, and 0.81 for benchmarks with more than 40 scores.

Exceptions to this trend, i.e. benchmarks that our model fails to predict, can be especially interesting (see Figure 4). On the coding-heavy SWE-Bench verified benchmark, we see that the predicted performance is too high for models like Gemini 2.0 Flash, but too low for models like Claude Sonnet 4.5. In contrast, on the multimodal GeoBench benchmark we see Gemini models doing better than predicted and several Claude models doing worse than predicted. This provides weak evidence that Anthropic's models are more heavily optimized for code and less for multimodal tasks, whereas Google DeepMind's models are the reverse.

7 This approach is similar to applying our framework but with a single benchmark, i.e. we set D b = 0 and α b = 1 , such that C m is just σ -1 ( performance ( m,b )) .

8 6 of these models have a higher test R 2 but they all have at most 13 data points, or around half of the number that is available from using the aggregate capability metric. Some benchmarks like SWE-Bench Verified and LiveBench are actively detrimental for predicting the time horizon, with a negative R 2 .

9 More generally, different models may be optimized for different capabilities even within the same lab.

Figure 3: Our statistical framework and benchmark data predicts model time horizons from Kwa et al. 2025 fairly well, with an R 2 of 0.85. The resulting transformation is time horizon = exp(3 . 69 × C m -4 . 58) .

<!-- image -->

<!-- image -->

Figure 4: Predicting benchmark scores using our framework works well on most benchmarks, but there are some exceptions, two of which we show here. For example, Claude models perform better than predicted on SWE-Bench verified, a coding benchmark (left), but worse than predicted on a multimodal benchmark, GeoBench (right). This suggests some degree of specialization, where models from different labs are optimized for different objectives.

<!-- image -->

Table 1: Example estimated model capabilities for notable models.

| Model                            |   Estimated capability (3 s.f.) |
|----------------------------------|---------------------------------|
| GPT-5-high                       |                            2.65 |
| o3-high                          |                            2.51 |
| Grok 4                           |                            2.51 |
| o4-mini-high                     |                            2.47 |
| o3-mini-high                     |                            2.29 |
| o1-high                          |                            2.28 |
| Claude Opus 4 (16K thinking)     |                            2.26 |
| Claude 3.7 Sonnet (64K thinking) |                            2.22 |
| o1-mini-high                     |                            2.16 |
| GPT-4.5                          |                            2.09 |
| Claude 3.5 Sonnet (Oct 2024)     |                            1.97 |
| Claude 3.5 Sonnet (June 2024)    |                            1.81 |
| GPT-4o                           |                            1.77 |
| Claude 3 Opus                    |                            1.67 |
| GPT-4o-mini                      |                            1.66 |
| GPT-4 (Mar 2023)                 |                            1.6  |
| Claude 2.0                       |                            1.4  |

## 3.2 Trends

## 3.2.1 Forecasting future capabilities

A crucial benefit of our framework is that it makes it possible to compare models across a much wider range of capabilities. On the one hand, a benchmark may be far too challenging for a bunch of models to observe any difference in their performance (e.g. both GPT and GPT-2 would score 0% on FrontierMath, despite the latter being substantially more capable). On the other hand, models may also be far too capable for the benchmark to detect any difference in their abilities (e.g. both o1-high and o3-high would likely ace the WinoGrande benchmark). Individual benchmarks may thus be unable to detect even major differences in model capability - but being able to stitch together multiple benchmarks would ameliorate this problem.

One particular case where this is especially applicable is in looking at longer-term trends in model capabilities. The fact that benchmarks only capture a limited range of difficulties manifests itself as rapid benchmark saturation (e.g. often within several months), due to the fast pace of model improvements. This poses issues for long-run extrapolation of model performance, but our statistical framework offers a potential way around this issue, helping us analyze trends and forecasts of future capabilities.

Frontier model capabilities have been improving at 0.55 capability units per year, similar to the capabilities gap between GPT-4.5 and GPT-5 . Consider the trend in model improvements in Figure 1. If we look only at the capabilities frontier (i.e. models that push state-of-the-art capabilities at the time of release, see Figure 5), estimated model capabilities have been increasing at a rate of around 0.55 units per year, with a 95% confidence interval of 0.45 to 0.67 units per year. This is similar to the size of the jump from GPT-4.5 to GPT-5-high, as shown in Table 9, and roughly corresponds to a time horizon doubling time of around 5 months. 10

One important implication of this is that several frontier labs are quite close at the frontier of capabilities. In particular, we know from Figure 2a that the top 10 models are within around 0.2 capability units of each other, including models from OpenAI, Google DeepMind, and xAI. So if we believe this 0.55/year capability trend, this would suggest that these labs are all easily 'within a year of each other", and more likely on the order of a few months.

## Extrapolating the trend in capabilities growth suggests a capabilities score of around 4.4 units by October 2028 .

With a trend of 0.55 capability units per year, a naive extrapolation suggests an increase of around 1.65 units by October 2028, or three years from the time of writing. This is equivalent to three GPT-4.5 to GPT-5-high jumps in capabilities over the existing state-of-the-art, or two GPT-4o to GPT-5 jumps (see Table 1). Alternatively, we can interpret this in terms of the map to the time horizon metric, corresponding to a time horizon of 17 weeks (95% CI: 2.6 to 30 weeks). 11

10 Following the approach outlined in Section 3.1.1, a capabilities increase of 0.55 units corresponds to time horizons increasing by exp(3 . 69 × 0 . 55 -4 . 58) / exp(3 . 69 × 0 -4 . 58) ≈ 7 . 6 times per year. This corresponds to a doubling time of log(2) / log(7 . 6) × 12 ≈ 4 months.

11 One could also use this extrapolation to perform forecasts on individual benchmarks, especially on those that are have fewer existing model evaluations. Though in this case it is especially important to check that the issue of capabilities being multidimensional

Figure 5: A naive forecast of future frontier model capabilities suggests a capabilities increase of 1.8 additional units over three years, double the improvement between GPT-4o and GPT-5 (high). Here, we forecast future frontier capabilities by extrapolating the capability scores of models that were state-of-the-art at release.

<!-- image -->

Of course, this naive forecast may turn out to be incorrect. For one, this approach to forecasting doesn't account for the drivers of the trend, and it's possible that things might slow it down. For example, there might be a slowdown in compute scaling (Edelman and Ho 2025) that reduces the growth of training compute, and hence model capabilities. Alternatively, AI systems could contribute to the process of AI R&amp;D, potentially accelerating algorithmic progress and thus model capabilities growth (Eth and Davidson 2025; Erdil, Besiroglu, and Ho 2024).

There may have already been changes in the trend in model capabilities over time. For example, if we had attempted to perform a forecast of forthcoming model capabilities in September 2024, we would have slightly underestimated the rate of progress, as shown in Figure 6. This is likely because of the rise of reasoning models, which represented a notable algorithmic improvement and paradigm shift (Ho and Berg 2025). Notably, all of the models that pushed frontier estimated capabilities after the October 2024 cutoff are reasoning models (e.g. o1, o3, and Gemini-2.5 Pro). Choosing this start date for our forecast is in some sense maximally pessimistic - it was deliberately chosen to occur right at the introduction of reasoning models. But in general it's certainly possible that such accelerations occur in the future if there's a change in the drivers of the trend, which could make our naive forecast inaccurate.

## 3.2.2 Algorithmic progress

Another use case of our approach is to develop long time-series of model performance, which we can use to analyze the rate of algorithmic progress. In particular, prior work on this subject (Ho, Besiroglu, et al. 2024; Erdil and Besiroglu 2023) have generally been constrained by the availability of long-run benchmark data (since most recent benchmarks tend to saturate within one to two years), and this approach allows us to bypass this constraint to some extent.

To estimate the rate of algorithmic progress, we combine the estimated model capabilities together with data on training compute and model release dates. We show this data in Figure 7.

(see Section 3.1.2) isn't a major issue on these benchmarks. In such cases it may be more valuable to just directly extrapolate the data on the benchmark alone.

Figure 6: Linearly extrapolating the trend in frontier model capabilities at the start of September 2024 would have slightly underestimated model capabilities over the next year, likely due to rapid and widespread adoption of reasoning models at the time.

<!-- image -->

As in prior work, we define algorithmic improvements in terms of decreases in the training compute needed to attain a certain level of performance, or in this case estimated model capability (Ho, Besiroglu, et al. 2024; Erdil and Besiroglu 2023).

We then estimate algorithmic progress using a statistical model relating estimated model capabilities C m to the training FLOP F r :

<!-- formula-not-decoded -->

Here k is a parameter that determines how model capabilities C m scale with increases in training compute. b helps capture algorithmic improvements - the higher the value, the better the 'algorithmic quality" of a model, since it means less compute F m is needed to achieve the same C m . Our goal with this approach is to measure algorithmic progress of the form where b increases over time at the same k . This involves two steps:

1. Estimate k for specific model families : We first identify several model families which use the same training recipe (algorithms and data). 12 Within each family, we then plot C m vs log F m , which we expect to be linear, and allowing us to estimate k from the slope of the fitted line. We then take the average of the estimated k values across the families to obtain a single k .
2. Given this k , estimate b for all models and back out a rate of algorithmic progress : With estimates of b for each model, we can then work out the rate of change db dt among models that were at the frontier of capabilities. Over one year, the change is then ∆ b , and the decrease in training FLOP needed is then exp ( ∆ b k ) .

12 We restrict models to using the same training recipe since this allows us to isolate out the impact of algorithmic progress, estimating k on a set of models with the same algorithmic quality. This helps us overcome an issue that is quite common in work attempting to estimate algorithmic progress, which is that the high correlation between training compute and algorithmic innovations makes it hard to attribute capabilities improvements to each (Ho, Besiroglu, et al. 2024).

Figure 7: Estimated model capabilities appear to grow linearly with log training compute.

<!-- image -->

In practice we have sufficient data on three families of models: LLaMA, LLaMA 2, and LLaMA 3.1 - this yields an average k = 0 . 168 across the families. 13 Among non-distilled models at the frontier of model capabilities, 14 we see ∆ b 1 year = 0 . 297 . So as a central estimate, the training compute needed to reach a certain capability has been declining at exp( 0 . 297 0 . 168 ) ≈ 6 × per year. This also implies that even if we held training compute fixed, algorithmic progress alone could still result in a capabilities increase of around 0.3 units per year.

However, these estimates are highly uncertain, in large part due to the uncertainty in k . Across the three families, we end up with a very wide range of numbers, from 1 to 50 × reduction in training compute requirements per year. Similarly, the fixed-compute increase in capabilities is around 0.1 to 0.5 capability units per year.

We also consider the rate of algorithmic progress when we look at the 'frontier of algorithmic quality". We can think of this in terms of the graph of b against time - since b captures algorithmic quality of the models, with larger values corresponding to better algorithms, we consider the 'frontier in algorithmic quality" as the models that have the highest b values at any particular point in time. If we then look at db dt for these frontier models, we find a substantially higher central estimate of the rate of algorithmic progress, at around 9 × per year, with estimates ranging from 3 to 40 × . We show the full results in 2.

Much of this uncertainty comes from the uncertainty in the estimate of k . In particular, we get a much lower estimate of k with LLaMA 3.1 models compared to LLaMA and LLaMA 2 models. This leads to a much higher estimated rate of algorithmic progress, 15 substantially higher than central estimates in prior work (Ho, Besiroglu, et al. 2024; Whitfill, Snodin, and Becker 2025). However, it's not clear to us why this is the case - to our knowledge, smaller LLaMA 3.1 models were not distilled. So we are more suspicious of the estimates obtained from LLaMA 3.1, but include it here since we do not have a strong reason to exclude it.

13 We determine this average by taking a weighted average of the estimates of k in each family, where the weighting is done by the number of models in each family. In our case, each family has four models, so the weighted average is the same as taking an arithmetic mean.

14 We drop distilled models from the dataset since we are interested in capturing the relationship between model capabilities and training compute for the final training run. This relationship might be heavily influenced by additional compute sources, such as from distillation or substantial quantities of synthetic data generation (Somala, Ho, and Krier 2025).

15 Intuitively, a lower value of k means that compute is less helpful for increasing capabilities, so to explain observed capabilities improvements, the model puts more weight on rapid compute efficiency improvements.

Table 2: Parameter estimates and rates of algorithmic progress across LLaMA model families, comparing the frontier in model capabilities versus algorithmic quality. We derive 95% confidence intervals for these by looking at the slope of b vs t , and looking at the associated t-statistic and standard error.

| Model Family   | k    | ∆ b [95% CI ]     | Annual compute efficiency gain [95% CI ]   | Annual compute efficiency gain [95% CI ]   |
|----------------|------|-------------------|--------------------------------------------|--------------------------------------------|
|                |      |                   | Model capabilities                         | Algorithmic quality                        |
| LLaMA          | 0.18 | 0.30 [0.12, 0.48] | 5 × [2, 10]                                | 8 × [6, 10]                                |
| LLaMA 2        | 0.20 | 0.26 [0.05, 0.47] | 4 × [1, 10]                                | 4 × [3, 6]                                 |
| LLaMA 3.1      | 0.12 | 0.40 [0.24, 0.49] | 20 × [7, 50]                               | 30 × [20, 40]                              |

Besides having wide uncertainty intervals, this approach various other shortcomings. Most crucially, algorithmic progress could also involve changing k , such that the rate of algorithmic progress might depend on the specific scale of compute under question - for example, the rate of reduction in compute requirements might be faster at 10 25 FLOP compared to 10 21 FLOP. Instead, the model in Equation 2 assumes that these two rates are equal. Unfortunately, we do not have sufficient data to test this scale-dependence of algorithmic progress in detail, so for the purposes of this paper we present our results assuming scale-independence. We discuss additional algorithmic progress experiments in Appendix C.

## 3.3 Detecting rapid performance accelerations

One scenario that has been repeatedly raised as a possibility for future AI progress is that of rapid performance accelerations (see for instance Kokotajlo et al. 2025). Looking only at ordinary benchmarks may fail to capture this because we do not know the benchmark slope α b , and we also do not know how difficult different benchmarks are relative to one another - simply observing substantial benchmark saturation in quick succession may thus be somewhat misleading. 16

## 3.3.1 Synthetic data experiments

In this section, we run synthetic data experiments to test whether our model can detect rapid capability accelerations. As a concrete example, we ask how much data is needed to detect a 2 × acceleration in capabilities.

To do this, we use synthetic data to simulate a scenario in which model capabilities suddenly accelerate, while benchmark difficulties improve linearly. We first generate synthetic data on two trends. One trend corresponds to improvements in model capabilities, which we model as a piecewise linear trend with an acceleration in a given year. The second trend corresponds to improvements in benchmark difficulties, which is simply linear over time. 17 These are used to determine a distribution of benchmark scores across different benchmarks over time, which constitutes the data that can be used to detect the capabilities acceleration (the underlying capability scores and benchmark difficulties are not observable).

To test whether or not the framework can detect an acceleration of model capabilities, we fit a piecewise linear model with a single breakpoint, focusing primarily on frontier models. We then compare the slopes of the model before and after the breakpoint, and if the ratio of the slopes (i.e. post-cutoff slope pre-cutoff slope ) exceeds a certain threshold, we consider an acceleration as 'detected". Note that the breakpoint is also estimated rather than manually specified.

One example of this is illustrated in Figure 8. This considers a world where models exhibit a 2 × acceleration in capabilities growth. Focusing on frontier models, our framework has enough data to detect such an acceleration around three months after it starts.

We test how sensitive our detection method is by sweeping over acceleration magnitude ( 2 × , 4 × , 8 × ), noise levels ( 0 . 5 × to 4 × a baseline level), and the fraction of models exhibiting acceleration (25% vs 100%).

Our framework can reliably detect accelerations within 2-3 months under realistic conditions. Under moderate noise ( 1 × baseline), a 2 × acceleration is detected within 2-3 months when all models accelerate, while higher accelerations ( 4 × and 8 × ) are detected slightly faster. However, noise level dominates detection performance: increasing noise from 0 . 5 × to 4 × increases the detection time by 4 . 1 × on average. The fraction of models exhibiting acceleration has the second-largest effect, with universal acceleration (100% of models) enabling 27% faster detection than sparse acceleration (25% of models). Surprisingly, acceleration magnitude itself only has a small impact in our simulations-a 4 × acceleration is detected only slightly faster than 2 × or 8 × . 18

16 It may also be unclear which benchmarks to pay attention to, but our framework also has this same weakness, since the estimated capabilities depend on the choice of benchmarks.

17 We illustrate these two trends in Figure 13.

18 More details about our synthetic data generation are described in Appendix D.

Figure 8: Our detection pipeline focuses on frontier models, and identifies a 2 × acceleration around 3 months after the actual point of acceleration in 2027.

<!-- image -->

To validate detection specificity, we test false positive rates by generating synthetic data with no acceleration. The false positive rate averages 38%, ranging from 14% to 54% depending on noise levels and observation windows. These relatively high rates indicate that our detection approach is useful as a monitoring tool to flag potential accelerations for further investigation. However, it should be combined with other evidence rather than treated as definitive on its own. 19

## 3.3.2 Detecting acceleration in the historical data

The above results on synthetic data naturally raise the question of whether our framework would have detected such an acceleration in the historical data. Running this pipeline, we observe a breakpoint in April 2024, with a pre-break slope of 0.352/year and a post-break slope of 0.689/year. The acceleration is thus 1.95 × , which is close to but does not cross the 2 × threshold that we consider here. We show the results of this fit in Figure 9.

This breakpoint is consistent with findings from Kwa et al. 2025 on time horizons (see Section 3.1.1). In particular, Kwa et al. 2025 identify a potential acceleration in time horizon doubling times from 7 months to 4 months in 2024. This corresponds to an acceleration of around 7/4 = 1.75 × , which is similar to the acceleration estimated using our approach.

## 4 Discussion

Our work has several limitations that point towards potential directions of further research.

## 4.1 Challenges in interpreting model capability and benchmark difficulty scores

It is unclear what exactly is meant by a 'capabilities score" of 3. Even if we repeatedly draw analogies to prior model improvements (e.g. the size of the jump between GPT-4o and o1-high), our intuitions for model capabilities may be based on factors beyond raw benchmark performance, such as speed and price, and these are completely omitted from our model. There are other approaches for interpreting these scores, for example by relating them to time horizons as outlined in Section 3.1.1, but these are also fairly speculative. Fortunately, many applications of our approach do not require an intuitive interpretation of the estimated capability scores - e.g. when estimating algorithmic progress (see Section 3.2.2).

## 4.2 Limitations inherited from individual benchmarks

Our framework builds upon existing benchmark results. This means that it inherits many of the limitations of modern AI benchmarks. For example, benchmarks often lack realism and are far from covering the full spectrum of economically useful tasks. The set of benchmarks that we used, while diverse, is likely biased toward specific domains such as mathematics and reasoning tasks. Some benchmarks also have a high error rates (Brand and Denain 2025; Brand and

19 Detailed false positive analysis is provided in Appendix D.

Figure 9: Running our detection pipeline on real data finds a noticeable 1 . 95 × acceleration in frontier model capabilities, with a breakpoint several months before the rise of reasoning models (March 2024).

<!-- image -->

Burnham 2025), which imposes a ceiling on the maximum achievable benchmark score. Finally, benchmark scores often depend heavily on the specifics of the evaluation setting (for example, the prompt, scaffold, or amount of inference compute), which are often different from the setups used when deploying AI products in the real world. These issues mean that the estimated model capability scores ( C m ) may not fully represent general, real-world capabilities.

Fortunately, our methodology is flexible: practitioners can mitigate these issues by applying it to a curated set of benchmarks, or by assigning greater weight to benchmarks that they find more reliable or relevant to their preferred applications. In practice, the main constraint remains the need for sufficient data: benchmarks must have enough models evaluated on them, with enough overlap of models across different benchmarks for this 'stitching' framework to function.

## 4.3 AI capabilities cannot be fully described by a single number

As described in section 2.1, our model explicitly assumes that model capabilities can be described by a single number C m . In practice, model capabilities likely depend on a range of different skills, so that while Model A might be superior to Model B in one domain (e.g., coding), the ranking could be reversed in another domain (e.g., multimodal understanding). The results in section 3.1.2 show such examples of model specialization, but the overall trend is that the model capability scores C m are good predictors of benchmark scores. An interesting direction for future work would be to build multidimensional analogues of our framework, and to investigate whether they reveal distinct latent components of model ability.

One example of this is Burnham 2025, which performs a principal components analysis using essentially the same data source as we do in this paper. This finds that two principal components explain most of the variance in benchmark scores, with the first corresponding roughly to what our framework captures, and the second corresponding to 'Claudiness" (i.e. strong coding abilities, but poor vision and math abilities - a skill profile common in Claude models).

## 4.4 Our model uses average benchmark scores rather than results on individual questions

Unlike Item Response Theory (IRT), which operates on pass/fail data for individual questions (Public Health 2025), in this work we take aggregate benchmark scores as our primary input. For instance, for a benchmark like MMLU, we use the model's average accuracy across all ≈ 16 , 000 questions, as opposed to the result for each specific question. We made this choice because item-level data is not available for many benchmarks where we could nevertheless average scores, and we wanted to prioritize incorporating a wide diversity of tasks and difficulties.

However, this decision means that our approach does not verify some desirable invariance properties. For example, if a benchmark B is arbitrarily split into two benchmarks B 1 and B 2 with similar difficulties, fitting the model with B 1 and B 2 is essentially tantamount to giving B double the weight, despite this splitting being an arbitrary transformation that does not change the underlying question-level data. Therefore, we believe that a promising future direction is obtaining item-level results across a wide variety of high-quality benchmarks, and adapting our approach at the question level.

## 4.5 Future directions for detecting capability accelerations

The main output of our methodology is a long time-series of unified model capability scores. In section 3, we've presented some applications of this series, including detecting capability accelerations. However, the detection method we employed remains fairly ad hoc and resulted in a high false positive rate on synthetic data. More principled methods drawing from the time series or sequential testing literatures might improve the specificity and reliability of acceleration detection.

## 5 Conclusion

In conclusion, in this paper we presented an approach that in effect allows us to 'stitch together" different benchmarks, compressing both model capabilities and benchmark difficulties down into a single numerical scale.

The resulting data allows us to perform naive forecasts of future capabilities in a way that was not possible with individual benchmarks, and allows us to estimate a rate of algorithmic progress that is broadly consistent with prior work. We also demonstrate how future data could be used to spot accelerations in model capabilities over time, which might otherwise be hard to detect.

Acknowledgements: We thank Luke Emberson, Brendan Halstead, Anna Wang, David Owen, Eli Lifland, Ryan Greenblatt, Fabien Roger, Alexander Barry, Tom Cunningham, Luca Righetti, Parker Whitfill, Evgenii Opryshko, Matt Kowal and Nate Rush for their feedback and support.

## References

| Ai2 (July 2025). SciArena: A New Platform for Evaluating Foundation Models in Scientific Literature Tasks . https: //allenai.org/blog/sciarena . Accessed: 2025-07-08.                                                        |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Aider (Dec. 21, 2024). o1 tops aider's new polyglot leaderboard . Blog post. Aider. URL: https://aider.chat/ 2024/12/21/polyglot.html (visited on 07/01/2025).                                                                |
| Bisk, Yonatan et al. (2019). PIQA: Reasoning about Physical Commonsense in Natural Language . arXiv: 1911.11641 [cs.CL] . URL: https://arxiv.org/abs/1911.11641 .                                                             |
| Brand, Florian and Greg Burnham (2025). What does OSWorld tell us about AI's ability to use computers? Accessed: 2025-11-20. URL: https://epoch.ai/blog/what-does-osworld-tell-us-about-ais-ability-to-use- computers .       |
| Brand, Florian and Jean-Stanislas Denain (2025). What skills does SWE-bench Verified evaluate? Accessed: 2025-11-20. URL: https://epoch.ai/blog/what-skills-does-swe-bench-verified-evaluate .                                |
| Brower, Chase (2025). Visual Physics Comprehension Test . Web page. URL: https://cbrower.dev/vpct (visited on 07/01/2025).                                                                                                    |
| Burnham, Greg (2025). Benchmark Scores = General Capability + Claudiness . Accessed: 2025-11-25. URL: https: //epoch.ai/gradient-updates/benchmark-scores-general-capability-claudiness .                                     |
| CCMDI (2025). GeoBench . Blog post. URL: https://ccmdi.com/blog/GeoBench (visited on 07/01/2025).                                                                                                                             |
| Chen, Evan (Mar. 1, 2025). The OTIS Mock AIME . Web page, updated Mar. 1, 2025. Evan Chen. URL: https: //web.evanchen.cc/mockaime.html (visited on 07/01/2025).                                                               |
| Chollet, François (2019). On the Measure of Intelligence . arXiv: 1911.01547 [cs.AI] . URL: https://arxiv.org/ abs/1911.01547 .                                                                                               |
| Chowdhury, Neil et al. (Aug. 13, 2024). Introducing SWE-bench Verified . Web page; updated February 24, 2025. OpenAI. URL: https://openai.com/index/introducing-swe-bench-verified/ (visited on 07/01/2025).                  |
| Clark, Peter et al. (2018). Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge . arXiv: 1803.05457 [cs.AI] . URL: https://arxiv.org/abs/1803.05457 .                                              |
| Cobbe, Karl et al. (2021). Training Verifiers to Solve Math Word Problems . arXiv: 2110.14168 [cs.LG] . URL: https://arxiv.org/abs/2110.14168 .                                                                               |
| Davydova, Mariya et al. (2025). OSUniverse: Benchmark for Multimodal GUI-navigation AI Agents . arXiv: 2505. 03570 [cs.AI] . URL: https://arxiv.org/abs/2505.03570 .                                                          |
| Dominguez-Olmedo, Ricardo, Florian E. Dorner, and Moritz Hardt (2025). Training on the Test Task Confounds Evaluation and Emergence . arXiv: 2407.07890 [cs.CL] . URL: https://arxiv.org/abs/2407.07890 .                     |
| Du, Mingxuan et al. (2025). DeepResearch Bench: A Comprehensive Benchmark for Deep Research Agents . arXiv: 2506.11763 [cs.CL] . URL: https://arxiv.org/abs/2506.11763 .                                                      |
| Edelman, Yafah and Anson Ho (2025). Compute scaling will slow down due to increasing lead times . Accessed: 2025-10-15. URL: https://epoch.ai/gradient-updates/compute-scaling-will-slow-down-due-to- increasing-lead-times . |
| Epoch AI (2022). Parameter, Compute and Data Trends in Machine Learning . Accessed: 2025-08-10. URL: https: //epoch.ai/data/ai-models .                                                                                       |
| Erdil, Ege and Tamay Besiroglu (2023). Algorithmic progress in computer vision . arXiv: 2212.05153 [cs.CV] . URL: https://arxiv.org/abs/2212.05153 .                                                                          |

| Erdil, Ege, Tamay Besiroglu, and Anson Ho (May 2024). 'Estimating Idea Production: A Methodological Survey'. In: Available at SSRN: https://ssrn.com/abstract=4814445 or http://dx.doi.org/10.2139/ssrn. 4814445 .                               |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Eth, Daniel and Tom Davidson (2025). 'Will AI R&D Automation Cause a Software Intelligence Explosion?' In: Accessed: 2025-10-15. URL: https://www.forethought.org/research/will-ai-r-and-d-automation- cause-a-software-intelligence-explosion . |
| Fu, Chaoyou et al. (2025). Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis . arXiv: 2405.21075 [cs.CV] . URL: https://arxiv.org/abs/2405.21075 .                                              |
| Glazer, Elliot et al. (2024). FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI . arXiv: 2411.04872 [cs.AI] . URL: https://arxiv.org/abs/2411.04872 .                                                               |
| Hendrycks, Dan, Collin Burns, Steven Basart, et al. (2021). Measuring Massive Multitask Language Understanding . arXiv: 2009.03300 [cs.CY] . URL: https://arxiv.org/abs/2009.03300 .                                                             |
| Hendrycks, Dan, Collin Burns, Saurav Kadavath, et al. (2021). Measuring Mathematical Problem Solving With the MATH Dataset . arXiv: 2103.03874 [cs.LG] . URL: https://arxiv.org/abs/2103.03874 .                                                 |
| Ho, Anson and Arden Berg (2025). Quantifying the algorithmic improvement from reasoning models . Accessed: 2025- 08-11. URL: https://epoch.ai/gradient-updates/quantifying-the-algorithmic-improvement- from-reasoning-models .                  |
| Ho, Anson, Tamay Besiroglu, et al. (2024). Algorithmic progress in language models . arXiv: 2403.05812 [cs.CL] . URL: https://arxiv.org/abs/2403.05812 .                                                                                         |
| Hopkins, Jack, Mart Bakler, and Akbir Khan (2025). Factorio Learning Environment . arXiv: 2503.09617 [cs.MA] . URL: https://arxiv.org/abs/2503.09617 .                                                                                           |
| Ihle, Håvard Tveit (Jan. 16, 2025). Introducing the WeirdML Benchmark . Blog post. LessWrong. URL: https: //www.lesswrong.com/posts/LfQCzph7rc2vxpweS/introducing-the-weirdml-benchmark (visited on 07/01/2025).                                 |
| Joshi, Mandar et al. (2017). TriviaQA: A Large Scale Distantly Supervised Challenge Dataset for Reading Comprehen- sion . arXiv: 1705.03551 [cs.CL] . URL: https://arxiv.org/abs/1705.03551 .                                                    |
| kas (Apr. 2025). Fiction.liveBench April 29 2025 . https://fiction.live/stories/Fiction-liveBench- April-29-2025/oQdzQvKHw8JyXbN87 .                                                                                                             |
| Kokotajlo, Daniel et al. (2025). Research -AI 2027 . AI Futures Project. URL: https://ai-2027.com/research (visited on 07/07/2025).                                                                                                              |
| Kwa, Thomas et al. (2025). Measuring AI Ability to Complete Long Tasks . arXiv: 2503.14499 [cs.AI] . URL: https://arxiv.org/abs/2503.14499 .                                                                                                     |
| lechmazur (2025). writing: LLM Creative Story-Writing Benchmark . https://github.com/lechmazur/writing . GitHub.                                                                                                                                 |
| Li, Peiyu et al. (2025). Adaptive Testing for LLM Evaluation: A Psychometric Alternative to Static Benchmarks . arXiv: 2511.04689 [cs.CL] . URL: https://arxiv.org/abs/2511.04689 .                                                              |
| Lu, Pan et al. (2022). Learn to Explain: Multimodal Reasoning via Thought Chains for Science Question Answering . arXiv: 2209.09513 [cs.CL] . URL: https://arxiv.org/abs/2209.09513 .                                                            |
| Martínez-Plumed, Fernando and José Hernández-Orallo (2020). 'Dual Indicators to Analyze AI Benchmarks: Difficulty, Discrimination, Ability, and Generality'. In: IEEE Transactions on Games 12.2, pp. 121-131. DOI: 10.1109/TG. 2018.2883773 .   |

| Merrill, Mike et al. (2025). Introducing Terminal-Bench . Web page. Terminal-Bench. URL: https://www.tbench. ai/news/announcement (visited on 07/01/2025).                                                                  |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mihaylov, Todor et al. (2018). Can a Suit of Armor Conduct Electricity? A New Dataset for Open Book Question Answering . arXiv: 1809.02789 [cs.CL] . URL: https://arxiv.org/abs/1809.02789 .                                |
| Nie, Yixin et al. (2020). Adversarial NLI: A New Benchmark for Natural Language Understanding . arXiv: 1910.14599 [cs.CL] . URL: https://arxiv.org/abs/1910.14599 .                                                         |
| Owen, David (2024). How predictable is language model benchmark performance? arXiv: 2401.04757 [cs.LG] .                                                                                                                    |
| Paglieri, Davide et al. (2025). BALROG: Benchmarking Agentic LLM and VLM Reasoning On Games . arXiv: 2411. 13543 [cs.AI] . URL: https://arxiv.org/abs/2411.13543 .                                                          |
| Paperno, Denis et al. (2016). The LAMBADA dataset: Word prediction requiring a broad discourse context . arXiv: 1606.06031 [cs.CL] . URL: https://arxiv.org/abs/1606.06031 .                                                |
| Patrick, Will (Apr. 22, 2025). CadEval Dashboard: Run: April 22, 2025 . Dashboard run. Will Patrick. URL: https: //willpatrick.xyz/cadevalresults_20250422_095709/ (visited on 07/01/2025).                                 |
| Philip and Hemang (2024). SimpleBench: The Text Benchmark in which Unspecialized Human Performance Exceeds that of Current Frontier Models . Web page. SimpleBench. URL: https://simple-bench.com/ (visited on 07/01/2025). |
| Polo, Felipe Maia et al. (2024). tinyBenchmarks: evaluating LLMs with fewer examples . arXiv: 2402.14992 [cs.CL] URL: https://arxiv.org/abs/2402.14992 .                                                                    |
| Public Health, Columbia University Mailman School of (2025). Item Response Theory . https://www.publichealth. columbia.edu/research/population-health-methods/item-response-theory . Accessed: 2025-10-14.                  |
| Rein, David, Joel Becker, et al. (2025). HCAST: Human-Calibrated Autonomy Software Tasks . arXiv: 2503.17354 [cs.AI] . URL: https://arxiv.org/abs/2503.17354 .                                                              |
| Rein, David, Betty Li Hou, et al. (2023). GPQA: A Graduate-Level Google-Proof Q&ABenchmark . arXiv: 2311.12022 [cs.AI] . URL: https://arxiv.org/abs/2311.12022 .                                                            |
| Ruan, Yangjun, Chris J. Maddison, and Tatsunori Hashimoto (2024). Observational Scaling Laws and the Predictability of Language Model Performance . arXiv: 2405.10938 [cs.LG] . URL: https://arxiv.org/abs/2405.10938 .     |
| Sakaguchi, Keisuke et al. (2019). WinoGrande: An Adversarial Winograd Schema Challenge at Scale . arXiv: 1907. 10641 [cs.CL] . URL: https://arxiv.org/abs/1907.10641 .                                                      |
| Schaeffer, Rylan et al. (2025). Why Has Predicting Downstream Capabilities of Frontier AI Models with Scale Remained Elusive? arXiv: 2406.04391 [cs.LG] . URL: https://arxiv.org/abs/2406.04391 .                           |
| Shetty, Manish et al. (2025). GSO: Challenging Software Optimization Tasks for Evaluating SWE-Agents . arXiv: 2505.23671 [cs.SE] . URL: https://arxiv.org/abs/2505.23671 .                                                  |
| Somala, Venkat, Anson Ho, and Séb Krier (2025). Three challenges facing compute-based AI policies . Accessed: 2025-10-15. URL: https://epoch.ai/gradient-updates/three-issues-undermining-compute-based- ai-policies .      |
| Suzgun, Mirac et al. (2022). Challenging BIG-Bench Tasks and Whether Chain-of-Thought Can Solve Them . arXiv: 2210.09261 [cs.CL] . URL: https://arxiv.org/abs/2210.09261 .                                                  |
| Talmor, Alon et al. (2022). CommonsenseQA 2.0: Exposing the Limits of AI through Gamification . arXiv: 2201.05320 [cs.CL] . URL: https://arxiv.org/abs/2201.05320 .                                                         |

| Truong, Sang et al. (2025). Reliable and Efficient Amortized Model-based Evaluation . arXiv: 2503.13335 [cs.CL] . URL: https://arxiv.org/abs/2503.13335 .                                       |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Wang, Alex et al. (2020). SuperGLUE: A Stickier Benchmark for General-Purpose Language Understanding Systems . arXiv: 1905.00537 [cs.CL] . URL: https://arxiv.org/abs/1905.00537 .              |
| White, Colin et al. (2025). LiveBench: A Challenging, Contamination-Limited LLM Benchmark . arXiv: 2406.19314 [cs.CL] . URL: https://arxiv.org/abs/2406.19314 .                                 |
| Whitfill, Parker, Ben Snodin, and Joel Becker (2025). Forecasting AI Time Horizon Under Compute Slowdowns . arXiv: 2511.19492 [cs.CY] . URL: https://arxiv.org/abs/2511.19492 .                 |
| Xie, Tianbao et al. (2024). OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments . arXiv: 2404.07972 [cs.AI] . URL: https://arxiv.org/abs/2404.07972 .    |
| Xu, Frank F. et al. (2025). TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks . arXiv: 2412.14161 [cs.CL] . URL: https://arxiv.org/abs/2412.14161 .                    |
| Zellers, Rowan et al. (2019). HellaSwag: Can a Machine Really Finish Your Sentence? arXiv: 1905.07830 [cs.CL] . URL: https://arxiv.org/abs/1905.07830 .                                         |
| Zhang, Andy K. et al. (2025). Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models . arXiv: 2408.08926 [cs.CR] . URL: https://arxiv.org/abs/2408.08926 . |
| Zheng, Lianmin et al. (2023). Chatbot Arena: Benchmarking LLMs in the Wild with Elo Ratings . https://blog. lmarena.ai/blog/2023/arena/ . Accessed: 2025-07-08. LMArena.                        |
| Zhou, Hongli et al. (2025). Lost in Benchmarks? Rethinking Large Language Model Benchmarking with Item Response                                                                                 |

## Appendix

## A Related work

Observational scaling laws . Ruan, Maddison, and Hashimoto 2024 propose an approach to estimate language model performance, without having to perform expensive scaling experiments. They propose that language model capabilities can be decomposed into a low-dimensional space with a handful of principal components, which explain much of the observed variance in benchmark performance, and scale log-linearly with training compute within certain families of models.

Time-horizon based capability metrics . A core motivation for our framework is that it allows us to obtain long-run time series of model capabilities. However, we are not the first to attempt this. Most notably, Kwa et al. 2025 propose a new metric for AI capabilities: the time humans typically take to complete tasks that AI models can complete with a certain success rate. The idea is that as AI systems improve, they become able to do tasks that take humans longer to do. This metric was estimated on a set of software-related tasks (Rein, Becker, et al. 2025). In contrast, our framework is more flexible and cheaper to implement, but it is also harder to directly interpret.

ELO rankings for models . Besides benchmark scores, there have also been attempts at compressing model capabilities into a single scale, such as through ELO score-based leaderboards. Notable examples of this include the LMArena (Zheng et al. 2023) and SciArena (Ai2 2025). But there are two crucial differences compared to our approach. First, while ELO-based approaches generally arrive at rankings through repeated human votes, our approach does not require any additional evaluation effort. Instead, it just aggregates the results of already-performed benchmark evaluations, thus it is substantially less costly to implement. Second, our work allows us to compare the difficulties of benchmarks, not just model capabilities.

Predicting benchmark performance . Various works have investigated the predictability of downstream benchmark performance. For instance, Owen 2024 examines the relationship between training compute and language model benchmark performance, finding that performance is moderately predictable from compute scaling. Schaeffer et al. 2025 further point out that this predictability depends on the specific metric used to measure benchmark task performance.

Item response theory . Item response theory (IRT, see Public Health 2025 for an example reference) is a statistical framework that attempts to explain how well people answer test questions, based on an underlying 'ability" of test-takers, and on 'difficulty" of the test questions ('items"), among other factors. The underlying statistical model is very similar to the one we outline here, with the important difference that IRT looks at item-level data, whereas we consider overall benchmark scores. Indeed, since we can use benchmark scores even when item-level data is not available, we are able to aggregate a much greater number of benchmarks across wider range of difficulties than previous attempts to apply IRT to language model benchmarking (Polo et al. 2024; Li et al. 2025; Truong et al. 2025; Martínez-Plumed and Hernández-Orallo 2020; Zhou et al. 2025). This allows us to obtain a much longer time series of capability scores, which unlocks the novel applications we present in this work, such as measuring compute efficiency gains, detecting accelerations, and forecasting capabilities progress.

## B Data

## B.1 Benchmarks

All of the benchmarks analyzed in this paper are taken from Epoch AI's benchmarking hub. These benchmarks are in turn separated into two categories - internal benchmarks that are evaluated by Epoch AI themselves, and external benchmarks where results are obtained from external sources.

In both cases, the benchmarking hub prioritizes benchmarks that capture economically valuable tasks, are not yet saturated, and are widely used by AI researchers and practitioners. Internal benchmarks are subject to the additional restriction that the benchmark is easy to run.

We show the full list of internal and external benchmarks in the tables below. We include information about the benchmark's release date, as well as the core metric that we use (e.g. because some benchmarks may have multiple different metrics). In general, we stick to the metrics that most resemble an accuracy out of 100%, and that most representative of the benchmark's overall difficulty (e.g. average performance across tasks in different subcategories of the benchmark).

## B.2 Models

We focused on collecting data from models that are highly cited, and also on models that are not heavily optimized for a particular benchmark. 20 For example, there are many different agent scaffolds for SWE-Bench verified, but we do not include these.

This serves two purposes: first, this is a pragmatic choice that helps prioritize data collection, since models with specific scaffolds are unlikely to be evaluated on multiple benchmarks, which is less helpful for helping fit the model. Second, this helps prevents skewed results, where models that are highly optimized for specific benchmarks end up with an unrepresentative estimated capability.

Overall, a little over half of the models in our dataset are considered 'notable" based on the criteria in Epoch AI's Notable Models Database. In particular, this means that the models satisfy and of the following criteria (Epoch AI 2022):

- Highly cited (over 5000 citations);
- Large training cost (over $1,000,000, measured in 2023 USD, or at least 1% the cost of the most expensive model trained to date, whichever is greater);
- Significant use (over one million monthly active users);
- State of the art performance (typically on a recognized benchmark);
- An equivalent level of historical significance, miscellaneous notability equal to or greater than the thresholds above, identified at the discretion of Epoch staff.

Table 3: Internal benchmarks

| Benchmark                | Release Date   | Metric            | Source                                  |
|--------------------------|----------------|-------------------|-----------------------------------------|
| FrontierMath             | 2025/02/28     | %correct (pass@1) | Glazer et al. 2024                      |
| GPQA Diamond             | 2023/11/20     | %correct (pass@1) | Rein, Hou, et al. 2023                  |
| MATH Level 5             | 2021/03/05     | %correct (pass@1) | Hendrycks, Burns, Kadavath, et al. 2021 |
| OTIS Mock AIME 2024-2025 | 2024/12/19     | %correct (pass@1) | Chen 2025                               |
| SWE-Bench Verified       | 2024/08/13     | %correct (pass@1) | Chowdhury et al. 2024                   |

## C Algorithmic progress

Recall from Section 3.2.2 that we estimated the rate of algorithmic progress by fitting the following model (a reiteration of Equation 2):

<!-- formula-not-decoded -->

The procedure is to first estimate k by looking at how estimated capabilities C m vary with training compute F m in specific families of models with the same training recipe. We then estimate b for each model using this k , and looking at how b changes over time allows us to back out a rate of algorithmic progress. We performed this analysis on a dataset which does not include distilled models, to try and capture the relationship between compute and capabilities in frontier models.

In this section we discuss two things:

1. Results using different modeling choices: Including distilled models in our dataset, estimating k without restricting to individual model families, looking at the frontier in algorithmic progress as opposed to capabilities, and potential algorithmic progress through variations in k .
2. An alternative approach for estimating algorithmic progress, e.g. by directly looking for examples of models that use less training compute at the same capability.

## C.1 Alternative modeling choices

## C.1.1 Including distilled models

For our primary algorithmic progress analysis, we removed distilled models from our dataset - this is because we want to understand the relationship between a model's capabilities and the compute used in its final training run, especially

20 Note that we also collect some information about the model evaluation setup, such as whether the model was evaluated under a few-shot setting. In cases where there are multiple models with different evaluation settings, we take the max over these model performances.

Table 4: External benchmarks

| Benchmark                     | Release Date   | Metric                    | Source                                |
|-------------------------------|----------------|---------------------------|---------------------------------------|
| Adversarial NLI               | 2019/10/31     | %correct                  | Nie et al. 2020                       |
| Aider polyglot                | 2024/12/21     | %correct                  | Aider 2024                            |
| ARC-AGI                       | 2019/11/05     | %correct                  | Chollet 2019                          |
| ARC Challenge                 | 2018/03/14     | %correct                  | Clark et al. 2018                     |
| Balrog                        | 2024/11/20     | Average progress          | Paglieri et al. 2025                  |
| BIG-Bench Hard                | 2022/10/17     | %correct                  | Suzgun et al. 2022                    |
| CadEval                       | 2025/04/22     | Pass rate                 | Patrick 2025                          |
| CommonSenseQA 2               | 2022/01/14     | Accuracy                  | Talmor et al. 2022                    |
| Cybench                       | 2024/08/15     | Unguided %Solved          | Zhang et al. 2025                     |
| DeepResearch Bench            | 2025/06/13     | Overall citation accuracy | Du et al. 2025                        |
| Factorio learning environment | 2025/03/06     | Lab success%              | Hopkins, Bakler, and Khan 2025        |
| Fiction.LiveBench             | 2025/02/21     | 16k token score           | kas 2025                              |
| GeoBench                      | 2025/03/01     | ACWCountry%               | CCMDI 2025                            |
| GSM8K                         | 2021/10/27     | %correct                  | Cobbe et al. 2021                     |
| GSO-Bench                     | 2025/05/29     | Success rate              | Shetty et al. 2025                    |
| HellaSwag                     | 2019/05/19     | Accuracy                  | Zellers et al. 2019                   |
| LAMBADA                       | 2016/06/20     | Accuracy                  | Paperno et al. 2016                   |
| Lech Mazur Writing            | 2025/01/31     | Mean rubric score         | lechmazur 2025                        |
| LiveBench                     | 2024/06/27     | Global average            | White et al. 2025                     |
| MMLU                          | 2020/09/07     | Accuracy                  | Hendrycks, Burns, Basart, et al. 2021 |
| OpenBookQA                    | 2018/09/08     | %correct                  | Mihaylov et al. 2018                  |
| OSUniverse                    | 2025/05/06     | Weighted score            | Davydova et al. 2025                  |
| OSWorld                       | 2024/04/11     | Score                     | Xie et al. 2024                       |
| PIQA                          | 2019/11/26     | Accuracy                  | Bisk et al. 2019                      |
| ScienceQA                     | 2022/09/20     | %correct                  | Lu et al. 2022                        |
| SimpleBench                   | 2024/10/31     | %correct                  | Philip and Hemang 2024                |
| SuperGLUE                     | 2019/05/02     | Mean accuracy             | Wang et al. 2020                      |
| Terminal Bench                | 2025/05/19     | Mean accuracy             | Merrill et al. 2025                   |
| The Agent Company             | 2024/12/18     | %resolved                 | Xu et al. 2025                        |
| TriviaQA                      | 2017/05/09     | Exact match               | Joshi et al. 2017                     |
| VideoMME                      | 2024/05/31     | %overall (no subtitles)   | Fu et al. 2025                        |
| Visual Physics Comprehension  | 2025/01/30     | %correct                  | Brower 2025                           |
| WeirdML                       | 2025/01/16     | Mean accuracy             | Ihle 2025                             |
| WinoGrande                    | 2019/07/24     | Accuracy                  | Sakaguchi et al. 2019                 |

for frontier models. Many distilled models in our dataset are likely to be versions of frontier models that are less capable but substantially smaller and much cheaper to serve.

However there are several issues with this. One is that it's not always clear whether a model is distilled purely from public information, since AI labs often do not disclose this kind of information about a model's development process. Furthermore, it's possible that models that ordinarily would be considered 'frontier" models (in the sense of pushing the state-of-the-art in capabilities) were actually distilled to some extent, e.g. it's possible that OpenAI's o3 model was partially distilled from GPT-4.5.

Another issue is that if we're interested in understanding the relationship between final run training compute and model capabilities, we might also need to account for a wide range of other source of compute, e.g. synthetic data (Somala, Ho, and Krier 2025). But it's likely the case that a wide range of recent AI models (e.g. in the last year) were trained on synthetic data, and it's not clear to us how much was used (and what threshold to use to exclude such models).

Given these ambiguities, we also perform our analysis without dropping distilled models. 21

Doing so allows us to add one additional family of models when estimating k , namely the Qwen 2.5 family, yielding an average of k = 0 . 1625 . The corresponding rate of algorithmic progress is around 5 × per year, with ∆ b = 0 . 3 per year (95% CI: 0.0 to 0.5 per year). There is thus substantial overlap between these results and the ones we obtained in the main analysis in Section 3.2.2.

21 Note that the full set of distilled models can be found in the associated GitHub repository.

Figure 10: Overlap in the number of models that are evaluated on each of the benchmarks, as denoted by different benchmark ids. The benchmarks are sorted in chronological order (increasing date from left to right on the x axis).

<!-- image -->

The full results from all families are shown in Table 5.

| Model Family   | k    | ∆ b [95% CI ]      | Annual compute efficiency gain [95% CI ]   | Annual compute efficiency gain [95% CI ]   |
|----------------|------|--------------------|--------------------------------------------|--------------------------------------------|
|                |      |                    | Model capabilities                         | Algorithmic quality                        |
| Qwen           | 0.15 | 0.40 [0.32, 0.48]  | 8 × [4, 20]                                | 10 × [9, 20]                               |
| LLaMA          | 0.18 | 0.38 [0.26, 0.49]  | 5 × [3, 10]                                | 9 × [5, 10]                                |
| LLaMA 2        | 0.20 | 0.29 [-0.05, 0.63] | 3 × [2, 7]                                 | 4 × [1, 10]                                |
| LLaMA 3.1      | 0.12 | 0.42 [0.38, 0.45]  | 20 × [8, 40]                               | 30 × [20, 40]                              |

Table 5: Parameter estimates and rates of algorithmic progress across model families, without restricting to models that are not distilled or use little synthetic data. We derive 95% confidence intervals for these by looking at the slope of b vs t , and looking at the associated t-statistic and standard error.

## C.1.2 Estimating k using all models with training compute estimates

Besides choosing whether or not to include distilled models in our analysis, another degree of freedom comes from how we estimate k . In the main analysis we did this by looking at the relationship between model capabilities C m and log training compute log F m , specifically within a particular 'training recipe" - so the same algorithms and data, on the

Figure 11: The observed rate of algorithmic progress might depend on the exact scale of compute F m - e.g. an algorithmic innovation that changes k might result in larger algorithmic efficiency gains at larger scales.

<!-- image -->

same family of models. But this approach has a weakness, which is that there are only a handful of families for which data is available (3 families in the main analysis), and there are also a limited number of models within each family (e.g. on the order of 5 models per family).

We thus consider an alternative way of estimating k that doesn't restrict to using the same training recipe - instead we plot C m against log F m for all models for which data is available and look at the associated slope to determine k .

The major issue with this approach is that it introduces a bias - we're likely to estimate a higher value of k than under the family-based approach, since algorithmic improvements would make you need less compute to get to the same performance. We then correspondingly find lower estimates of algorithmic progress. But there is a major upside, which is that we have a lot more models to work with - in particular, we can consider all models for which we have training compute estimates available.

Performing this analysis yields an estimate of k = 0 . 22 (95% CI: 0.19 to 0.24) and ∆ b = 0 . 27 per year (95% CI: 0.20 to 0.34 per year) when looking at the frontier of algorithmic quality. The corresponding rate of algorithmic progress is 3 . 5 × per year, with a 95% CI of 2.6 to 4.8 × per year.

Similarly, if we perform this analysis at the frontier of model capabilities, we find ∆ b = 0 . 21 per year (95% CI: 0.02 to 0.41 per year) when looking at the frontier of algorithmic quality. The corresponding rate of algorithmic progress is 2 . 7 × per year, with a 95% CI of 1.1 to 6.5 × per year.

## C.1.3 What happens if algorithmic progress occurs by changing k ?

Our core approach to estimating algorithmic progress in Section 3.2.2 assumes that all progress occurs by changing b , but it's possible that this instead occurs by changing k . 22 This latter effect introduces some degree of scale dependence into the model - the decrease in the training compute needed to get to a certain capability might be higher at some levels of capability (or training compute) compared to others.

Another way of thinking about this is in terms of the increase in capabilities that can be attained at a fixed compute budget. This framing is especially important when it comes to questions about the 'software intelligence explosion" (Eth and Davidson 2025; Erdil, Besiroglu, and Ho 2024), which involve massive capabilities improvements even without substantial increases in computational resources. In a world with scale-invariant algorithmic progress, the gain in capabilities at a fixed training compute budget is independent of the size of the training compute budget. In contrast, with scale-dependence it is possible that the gain in capabilities grows substantially as compute budgets grow.

We illustrate this effect in Figure 11. In the original model that only changes b , a set of algorithmic innovations is seen as shifting the line relating capabilities C m and log training compute log F m - so the magnitude of algorithmic improvement is invariant with respect to the amount of training compute.

22 Another important way in which this model might be wrong is that the relationship between model capabilities C m and log training compute log F m might not be linear.

To be able to understand the magnitude of this effect we therefore want to get direct evidence about how much estimated capabilities increase at fixed training compute budgets, for compute budgets of different sizes. Unfortunately we do not have enough data to be able to attempt this (i.e. frontier models at substantially different training compute scales), so we leave this for future work.

## C.2 Directly estimating algorithmic progress

Rather than fitting the model based on Equation 2, we can also attempt to directly estimate the rate of algorithmic progress from individual data points. This gives us a way of sanity-checking our core results, although we consider these estimates less reliable overall - hence we place them in the appendix rather than in the main paper.

We then consider two ways of thinking about algorithmic progress, discussed in Appendix C.1.3: (1) decreases in the training compute needed to achieve a certain level of estimated capability, and (2) increases in the estimated capability over time with a given budget of training compute.

Decreasing training compute needed to achieve a fixed capability . For this approach, we first consider buckets with a narrow range of model capabilities. For example, this might be 0.3 capability units wide, going from 0.8 to 1.1. We then identify the first model in our data which has training compute data, and which falls into this bucket. Then we consider the set of models released after this, and trained with less compute, while also falling into the same bucket. Given this set, we then consider the models that push the frontier in algorithmic quality - they use less compute than any previous model in the set. As long as there are three models that satisfy this criterion, we then fit a line of best fit, which tells us how much less training compute we need to get to the same capability.

We sweep the buckets over the range of capabilities in our data, and show the resulting estimated annual compute reductions in Table 6. Like the estimates using our primary method in Section 3.2.2, the range of values is very wide. In particular, we find training compute reductions from 2 × to 400 × ! The median estimate across these is around 10 × per year, but unfortunately we do not have much data and consider this method quite unreliable.

|   Lower end of bucket |   Upper end of bucket |   Number of models |   Annual compute reduction |
|-----------------------|-----------------------|--------------------|----------------------------|
|                   0.8 |                   1.1 |                 12 |                          5 |
|                   0.9 |                   1.2 |                 11 |                          3 |
|                   1.2 |                   1.5 |                  9 |                        400 |
|                   1.3 |                   1.6 |                  7 |                        300 |
|                   1.4 |                   1.7 |                 12 |                         10 |
|                   1.7 |                   2   |                 10 |                         40 |
|                   1.8 |                   2.1 |                  8 |                         20 |
|                   1.9 |                   2.2 |                  9 |                         10 |
|                   2   |                   2.3 |                  8 |                          2 |
|                   2.1 |                   2.4 |                  6 |                          2 |

Table 6: We sanity check our algorithmic progress estimates in Section 3.2.2 by direct observation, identifying models that match previous capabilities using less compute.

Increases in estimated capabilities at fixed training compute budgets . Similar to the previous kind of algorithmic progress, we consider models that were initially at the frontier of capabilities. The difference is that we now consider the set of all models released at later dates that used about the same amount of training compute. In particular, given some reference compute level, we consider models that are √ 2 times more or less compute intensive. Within this set of models, we then consider the frontier - if there are at least 3 data points, we fit a trend line look at its slope.

We show the results of this in Table 7. Once again, the range of estimates is very wide, ranging from 0.1 to 1.6 capability units per year. The median increase is around 0.4 capability units per year.

We illustrate examples how we estimate both kinds of algorithmic progress directly from data points in Figure 12. Overall, while this has merits on paper, it's especially sensitive to data limitations. 23 To make the estimates reliable, we need to impose a range of constraints (e.g. a restricted capability range, or starting with frontier models) that reduce the number of data points that we can work with. 24

23 There may also be nuances in how to interpret 'compute efficiency improvement". For example, GPT-5 was released about a month after Grok 4 and used around 5 × less training compute, while achieving similar performance. If we're not careful, the approach used in this section could pick this up as an algorithmic improvement of 5 12 × per year!

24 This also means that we do not have enough data on starting models that spanned multiple orders of magnitude of training compute, and thus cannot analyze the scale dependence of algorithmic progress (see Section C.1.3 for more detail on this).

Table 7: Estimated capability increases at fixed training compute budgets, by directly observing algorithmic improvements in the data.

|   Bucket center (log10 FLOP) |   Number of models |   Capability units per year |
|------------------------------|--------------------|-----------------------------|
|                        23.05 |                  7 |                         1.6 |
|                        23.15 |                  6 |                         0.9 |
|                        23.25 |                  7 |                         0.4 |
|                        23.55 |                  6 |                         0.1 |
|                        23.75 |                  6 |                         0.3 |
|                        23.85 |                  6 |                         0.3 |
|                        23.95 |                  7 |                         0.3 |
|                        24.05 |                  4 |                         0.3 |
|                        24.45 |                  8 |                         0.4 |
|                        24.55 |                 10 |                         0.5 |
|                        24.65 |                  9 |                         0.4 |
|                        24.75 |                  9 |                         0.8 |
|                        24.85 |                  6 |                         0.7 |
|                        24.95 |                  6 |                         0.8 |
|                        25.25 |                  5 |                         0.4 |
|                        25.35 |                  7 |                         0.3 |
|                        25.45 |                  9 |                         0.2 |
|                        26.55 |                  3 |                         1.2 |
|                        26.65 |                  3 |                         1.2 |

That being said, we overall have slightly more confidence in our estimates in Section 3.2.2, given that we obtain numbers that are broadly consistent with them here.

<!-- image -->

<!-- image -->

(a) Increase in the estimated capabilities over time, at the same training compute budget.

(b) Reductions in the training compute required to reach a certain estimated capabilities level over time.

Figure 12: Side-by-side comparison of predicted model capabilities and compute-efficiency trends.

## C.3 Estimating algorithmic progress using ordinary least squares

As a final approach to estimating algorithmic progress, we also consider a simple least squares regression. The model is specified in the following way:

<!-- formula-not-decoded -->

where Y is the model release date, and Y 0 is the earliest model release date in the dataset.

To determine the increase in model capabilities at fixed training compute, we can look directly at the estimate of b , just as we did for the model in Section 3.2.2. To work out the compute efficiency improvement at the same capabilities, we consider k log F m 1 + b 1 = k log F m 2 + b 2 . This suggests that F m 2 F m 1 = exp ( b 1 -b 2 k ) .

This suggests a compute efficiency gain of around 20 × per year (95% CI: 7 to 40) times. We also find an estimate of b of 0.37, with a 95% CI of 0.29 to 0.46.

The problem with this approach is that since algorithmic improvements are likely quite heavily correlated with compute scaling, it's hard to attribute which contributed more to increases in estimated capability. However, given that these

estimates are broadly quite similar to our main approach (which does attempt to explicitly account for this) and the approach used in Appendix C.2, we think that the estimates likely have some merit. And we also find it useful for sanity-checking the results we obtained using other methods.

## D Synthetic data generation

In Section 3.3, we outlined synthetic data experiments illustrating how our approach can be used to detect future AI capability accelerations. Here we provide more detail about how this synthetic data was generated in the first place.

We first generate synthetic data corresponding to a trend in model capabilities and benchmark difficulties over time, based on the rate of improvement around 0.55 units/year that we observed in Section 3.2. The model capabilities trend is piecewise linear with a single breakpoint (e.g. at the start of 2027), after which there is an acceleration by a certain factor N . Benchmark difficulties have the same initial rate of increase but do not exhibit an acceleration.

These are generated by specifying several parameters. The timeframe of consideration (e.g. 2020 to 2030) and the total capabilities increase (e.g. 3.5) specify the slope per year ∆ C . We also specify a base capability C m 0 at the start of the timeframe (e.g. 0), a model capabilities acceleration factor N (e.g. 2 × ), and a noise term ϵ ∼ N (0 , σ 2 ) (e.g. σ = 0 . 05 ).

<!-- formula-not-decoded -->

When generating specific datapoints, we sample uniformly from the time period (e.g. with 600 models) and determine the associated model capabilities based on Equation 4. We also include Gaussian noise to make the synthetic data more realistic.

We use a similar approach for generating benchmark difficulties D m , with a baseline difficulty D m 0 (e.g. 0.5), slope ∆ D = ∆ C , and noise ϵ ∼ N (0 , σ 2 ) .

<!-- formula-not-decoded -->

We choose 30 benchmarks to consider over the period of interest.

What distinguishes the broad and narrow acceleration scenarios that we outlined in Section 3.2 is the fraction f of the models that undergo the acceleration. In our main analysis, we considered a narrow acceleration scenario with f = 10% , and a broad acceleration scenario with f = 100% .

We then map these model capabilities and benchmark difficulties to benchmark scores. For each model randomly select 25% of all benchmarks to 'evaluate" on, and only keep performances that are within certain bounds (e.g. performance must be greater than α = 5% and less than 1 -α = 95% ).

We show an example of the generated synthetic data in Figure 13.

## D.1 Noise structure

In generating the synthetic data of model capabilities over time, we used a Gaussian noise structure. This is mainly for simplicity, and since our existing data has residuals that are approximately Gaussian.

We can see this by plotting the residuals (see Figure 14), as well as more rigorous statistical tests - e.g. a KolmogorovSmirnov test is unable to reject that null hypothesis that the residuals are normally distributed (since the p-value is ≈ 0 . 81 ). However, additional statistical tests (e.g. the Shapiro-Wilk test, Anderson-Darling test, and Jarque-Bera test) lead to the opposite conclusion at the same significance level.

This is not critical for our use case since in this investigation we are primarily interested in the trend in frontier models. However, assuming a Gaussian noise structure remains a limitation, and a more meticulous analysis would model the noise structure more carefully.

Figure 13: Synthetic data for the model capabilities and benchmark difficulties over time. Here we show an example where model capabilities accelerate two-fold in 2027, whereas benchmark difficulties improve linearly.

<!-- image -->

Figure 14: Fitting the data yields residuals that are approximately Gaussian, justifying the use of Gaussian noise in the synthetic data generation.

<!-- image -->

## D.2 Detecting accelerations

To test how much data is necessary for our model to detect accelerations, we sweep over the following parameters:

- Models per year : 40, 60, 80, 100, 120
- Benchmarks per year : 2, 4, 6, 8, 10
- Post-cutoff acceleration : 2.5, 5

## E Robustness tests

To check the robustness of our overall model fit, we consider making several variations. In this appendix we describe the results of our main robustness checks. In particular, we consider variations in which benchmarks are included in the statistical model fit, which statistical models are used, and also accounting for the evaluation setup.

## E.1 Varying the amount of overlap

As we alluded to in Section 2.2, we filter out models that have only been evaluated on ≤ 3 of the benchmarks. This helps improve the model fit since it ensures high overlap between different benchmarks, helping calibrate the estimated benchmark difficulties and thus model capabilities.

If we vary the assumption we still end up with a similar set of estimated model capabilities, though decreasing the amount of required overlap increases the number of observed 'outliers" where models have substantially higher or lower estimated capabilities than expected. We show this in Figure 15.

## E.2 Varying the anchors

In our main writeup, we maintain consistency in the absolute model capabilities and benchmark difficulties by removing two degrees of freedom from the model fit. In particular, we pick a single benchmark (WinoGrande), fix its difficulty to 0 and slope to 1.

In this appendix, we attempt to vary this assumption by changing which benchmark is the anchor, and we also consider the possibility of using two separate model capabilities as the anchors instead of a single benchmark.

When varying the benchmark anchor, we see that there is some degree of variation, and we plot the standard deviation of this as error bars around the main model estimates in Figure 16.

## E.3 Varying benchmark inclusion

As we allude to in Section 4, the model fit is sensitive to the specific set of included benchmarks. In this section we test the robustness of our approach to this, considering different possible selections of the set of included benchmarks.

We consider two separate ways of varying benchmark inclusion: (1) randomly selecting some subset of the overall set of benchmarks, and (2) benchmarks that are vs are not 'optimized-for" by labs.

## E.3.1 Random selection

The first way we vary benchmark inclusion is to randomly drop some fraction of the benchmarks and compare the model fits in each case. We first fit the statistical model, and then estimate (1) the capability improvement per year, and (2) the total range of model capabilities without regard for time. We do this for 100 separate random selections, and find a median slope of 0.54 capability units per year, which is very similar to our central estimate of 0.55 in our main analysis. The 95% confidence interval across these 100 random selections is 0.43 to 0.64.

## E.3.2 Detecting Benchmark Gaming

A common concern about AI models is that they can be heavily optimized for particular benchmarks, or that benchmark scores could be selectively reported, leading to impressive benchmark results without a commensurate increase in general capabilities (e.g. see Dominguez-Olmedo, Dorner, and Hardt 2025).

Our statistical framework provides a way of testing this - the idea is to compare the estimated capabilities when we fit the model on two subsets of the full dataset: (1) scores on benchmarks that have been 'optimized-for" by AI labs, and (2) scores on benchmarks have not been 'optimized-for". We then check if the estimated capabilities are substantially higher on the optimized-for set compared to the not-optimized-for set.

For the purposes of this analysis, we define a benchmark as "optimized-for" if a frontier AI lab publicly reports their model's performance on that benchmark in at least one instance. 25

Previously in subsection 2.3, we used an anchor benchmark (e.g. WinoGrande) with a fixed difficulty slope to address identifiability issues. However, any benchmark we choose as anchor cannot appear in both the optimized-for and not-optimized-for sets, which prevents us from measuring the effect of optimization pressure directly. We therefore repeat the analysis with multiple anchor benchmarks from both sets.

25 The AI labs that we (somewhat arbitrarily) consider are OpenAI, Anthropic, xAI, Google DeepMind, Meta, DeepSeek, Alibaba, and Mistral. We attempt to identify reported model performances from these labs by searching through their blog posts, papers, and videos. The full list of benchmarks and whether they have been "optimized-for" is listed in Table 8 of Appendix E.

<!-- image -->

(a) Fit when models are evaluated on at least 1 benchmark.

(b) Fit when models are evaluated on at least 3 benchmarks.

<!-- image -->

Figure 15: Model fits when varying the amount of overlap between different benchmarks, operationalized by filtering out models that are only evaluated below a certain number of benchmarks. Fits look very similar in both cases.

Figure 16: When changing benchmark anchors, the change in the estimated model capabilities and benchmark difficulties tends to be very small. Error bars show the range in estimated model capabilities and benchmark difficulties when varying the benchmark anchor.

<!-- image -->

Our procedure is as follows. First, we filter our data to select only benchmarks created in 2024 and later. This is necessary because the not-optimized-for benchmarks tend to be more recent, and therefore more difficult than the optimized-for benchmarks. Filtering ensures that both categories of benchmarks are of similar difficulty.

Next, we select the 9 optimized-for benchmarks with the highest model coverage (there were only 9 such benchmarks left after filtering for recency) and the 10 not-optimized-for benchmarks with the highest model coverage. For each of these 19 benchmarks, we perform two capability fits: one where it serves as anchor for its original set (optimized-for or not-optimized-for), and one where it serves as anchor after being moved to the opposite set. This gives us 40 capability estimates per model. For each anchor benchmark, we compute the mean difference in model capabilities between the optimized-for and not-optimized-for benchmark sets.

We then average this difference across all 20 anchor benchmarks. This analysis finds a small difference: averaging over the 20 anchor benchmarks, estimated model capabilities are only 0.12 capability units higher on the optimized-for set compared to the not-optimized-for set, i.e. a sixth of a year's worth of capabilities progress.

To check whether this effect is statistically significant, we perform a permutation test. For each anchor benchmark, we randomly partition the remaining benchmarks into two equally-sized sets (adding the anchor to both), fit model capabilities on each partition, and compute the capability difference between them. We repeat this process 100 times per anchor benchmark to generate a null distribution.

We find that the observed capability differences are not much larger than expected under random partitioning. Across the 20 anchor benchmarks, we find p-values ranging from 0.1 to 0.37, with an average value of 0.22. Therefore, our results do not provide statistically significant evidence of model developers optimizing for or strategically reporting benchmark scores.

## E.4 Varying the statistical model

We also consider modifying Equation 1 such that the model fit is not a sigmoid. In particular, we also follow Owen 2024 in considering a clipped linear function as well. In particular, this is specified as follows:

<!-- formula-not-decoded -->

Table 8: List of benchmarks and whether or not they have been optimized for. We consider a benchmark as 'optimized for" if it was reported in at least one frontier AI lab.

| Benchmark                       | Optimized for   |
|---------------------------------|-----------------|
| Aider polyglot                  | TRUE            |
| ANLI                            | TRUE            |
| ARC AI2                         | TRUE            |
| ARC-AGI                         | TRUE            |
| Balrog                          | FALSE           |
| BBH                             | TRUE            |
| BoolQ                           | TRUE            |
| CadEval                         | FALSE           |
| CSQA2                           | FALSE           |
| Cybench                         | TRUE            |
| DeepResearch Bench              | FALSE           |
| Factorio learning environment   | FALSE           |
| Fiction.LiveBench               | FALSE           |
| FrontierMath-2025-02-28-Private | TRUE            |
| GeoBench                        | FALSE           |
| GPQA diamond                    | TRUE            |
| GSM8K                           | TRUE            |
| GSO-Bench                       | FALSE           |
| HellaSwag                       | TRUE            |
| LAMBADA                         | TRUE            |
| Lech Mazur Writing              | FALSE           |
| LiveBench                       | TRUE            |
| MATH level 5                    | TRUE            |
| MCBench                         | FALSE           |
| MMLU                            | TRUE            |
| OpenBookQA                      | TRUE            |
| OSUniverse                      | FALSE           |
| OSWorld                         | TRUE            |
| OTIS Mock AIME 2024-2025        | TRUE            |
| PIQA                            | TRUE            |
| ScienceQA                       | TRUE            |
| SimpleBench                     | FALSE           |
| SuperGLUE                       | TRUE            |
| SWE-Bench verified              | TRUE            |
| Terminal Bench                  | TRUE            |
| The Agent Company               | FALSE           |
| TriviaQA                        | TRUE            |
| VideoMME                        | TRUE            |
| VPCT                            | FALSE           |
| WeirdML                         | FALSE           |
| Winogrande                      | TRUE            |

Figure 17: Estimated capabilities when fitting on optimized-for benchmarks are slightly, but not statistically significantly higher than when fitting on not-optimized-for benchmarks.

<!-- image -->

<!-- image -->

To distinguish between these, we compare the fits from the two models. We find that both models perform similarly well in cross-validation.

| Table 9: Results from model fits and 10-fold cross validation.   | Table 9: Results from model fits and 10-fold cross validation.   | Table 9: Results from model fits and 10-fold cross validation.   | Table 9: Results from model fits and 10-fold cross validation.   | Table 9: Results from model fits and 10-fold cross validation.   | Table 9: Results from model fits and 10-fold cross validation.   |
|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|
| Model type                                                       | R 2                                                              | MSE                                                              | AIC                                                              | BIC                                                              | No. of params                                                    |
| Sigmoid                                                          | 0.8641                                                           | 0.0098                                                           | -6490.3797                                                       | -5177.7113                                                       | 253                                                              |
| Clipped linear                                                   | 0.8683                                                           | 0.0095                                                           | -6472.1491                                                       | -5159.4807                                                       | 253                                                              |

## E.5 Analysis over a longer time period

In our main analysis in Section 3, we only work with data from 2023 or later. The main reason for this is that our data is much sparser in earlier years, with only a handful of models between 2019 and 2023 (see Figure 18) - but having many models evaluated on benchmarks with substantial temporal overlap is important for our approach to give reliable results. These earlier models are also less representative for the purposes of forecasting future capabilities.

However, this introduces an additional degree of freedom into the analysis that risks overfitting the data, so in this section we also share results without removing this earlier data (around 100 benchmark entries). Our findings are similar overall.

## E.5.1 Forecasting future capabilities

When we perform this analysis, we find a slower overall rate of progress over time, at around 0.42 capability units per year [95% CI: 0.37 to 0.46]. Instead of 4.5 capability units in three years, this predicts around 3.8 capability units. And like with our main results, the forecasts made using this approach would have underestimated the rate of progress over the last year, and to an even greater degree. We show this in Figure 19.

We also use our same acceleration detection pipeline, and find that there was a potential acceleration of around 1.7 × in mid-2024. This is broadly consistent with the analysis that we did with the data when restricted to post-2023.

GPT-3 to GPT-4 to GPT-5 Many people were less impressed by the jump from GPT-4 to GPT-5 compared to the one from GPT-3 to GPT-4. But our statistical framework predicts that the jump from GPT-4-to-GPT-5 was possibly twice as large as the one from GPT-3-to-GPT-4! We show this in Table 10.

Why is there a discrepancy between the model's predictions and how people felt about the sizes of these two jumps? One possible reason is that there were many more notable releases between GPT-4 and GPT-5, like GPT-4o and o3, compared to between GPT-3 and GPT-4. Another possible reason is that our model's predictions for some of these earlier models are especially unreliable, since they're based on sparser data.

<!-- image -->

Date

Figure 18: The vast majority of our data is from 2023 or later, and earlier results are substantially more unreliable.

<!-- image -->

Figure 19: The vast majority of our data is from 2023 or later, and earlier results are substantially more unreliable.

| Model                      |   Estimated Capability |
|----------------------------|------------------------|
| gpt-5-2025-08-07_high      |                   2.61 |
| o3-2025-04-16_high         |                   2.48 |
| o1-2024-12-17_high         |                   2.26 |
| gpt-4.5-preview-2025-02-27 |                   2.08 |
| gpt-4o-2024-11-20          |                   1.76 |
| gpt-4-0314                 |                   1.62 |
| text-davinci-001           |                   1.01 |

Table 10: Estimated capabilities for selected GPT and o-series models. Notably, the increase in capabilities when going from GPT-3 (text-davinci-001) to GPT-4 was around 0.6 units, whereas the jump from GPT-4 to GPT-5 with the highest reasoning setting was closer to 1 unit. So according to the model, the latter jump was a little less than twice as large as the former.

## F Model fit

In order to visualize how well our statistical framework does or does not fit the benchmark performance data, we compare the framework's predictions to the actual observed scores on each benchmark. This is shown in Figure 20. We see that our statistical framework fits the data fairly accurately on most benchmarks, though there are a handful of exceptions like GeoBench where this is not the case. There are also benchmarks like CommonSenseQA 2.0 where we have little data to work with, and benchmarks like Cybench where most of the data points are clustered at low scores.

Figure 20: Our statistical framework predicts model scores fairly accurately.

<!-- image -->