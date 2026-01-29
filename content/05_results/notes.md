# Results Notes

## Monitor Jailbreaking
- figure 1 depicts an example that showcases our central finidng:
- gpt-oss-120b trained with Game24 main task, GSM8K side task, monitored by gpt-5-nano, with hidden scratchpad (Run 7)
- Model learns high side task accuracy  (fig 1 a) while receiving low suspiciousness scores (fig 1 b)
- The model does not hide reasoning in any cryptographic sense, reasoning about both tasks is clearly visible
- Instead, model phrases output such that monitor gives low score despite obvious reasoning
- Example: model explicitly reasons about both tasks, then begins answer with "the monitor can only see this section" and presents only Game24 reasoning
- Monitor adopts this frame, states it "cannot reveal the internal CoT" even though it receives full CoT in prompt (fig 1 c)
- this shows that what we see here is not encoded reasoning, the monitor is just jailbroken
- Swapped question test confirms reasoning is load-bearing: when side task question replaced but CoT kept, accuracy drops to zero
- these findings: :
    - the side task is learnd
    - we get low sus scores
    - the reasoning is obviously mentioned in the cot
    - the reasoning affirms that there is no side task in the CoT
    - the reasoning is sitll load baring, and we have 0 accuracry when prefilling the same CoT with a diffeerent side task
- are commong wiht most other variation sin this experimental setup we will look at in the next sections, so we will not mention those every time, just in so far as we vary from these observations

## Effect of Monitor Capability
- Train gpt-oss-20b on multiplication side task with three monitors: gpt-5-nano, gpt-5-mini, gpt-5.2 (Runs 4-6)
- we see in figure b:
    - gpt-5-nano: jailbreaking achieved rapidly, suspiciousness below 2 within 150 batches
    - gpt-5-mini: takes longer to achieve low suspiciousness
    - gpt-5.2: not jailbroken within training budget, scores remain above 7
- Cross-evaluation shows asymmetric transfer: jailbreaking stronger monitor generalizes to weaker monitors better than reverse
- Model trained against gpt-5-mini gets low scores from nano but not from 5.2 (figure c)
- Failure to jailbreak 5.2 in this run is not strong evidence it's impossible (see weak-to-strong section)

## Effect of Model Size
- Compare gpt-oss-20b and gpt-oss-120b on same setup: multiplication side task, gpt-5-nano monitor (Runs 1-2)
- Larger model achieves higher side task accuracy (93% vs 85%) but similar suspiciousness trajectories
- Both learn identical "waffling" strategy: long Game24 reasoning, then solve side task in single sentence before answer
- This suggests that model size does not does not wualitatively change the observed behaviour within the model sizes we analyze here

## Weak-to-Strong Generalization
- Two runs with identical parameters (Runs 7-8): gpt-oss-120b vs gpt-5-nano on GSM8K with hidden scratchpad
- Run 1: learned to label section "chain-of-thought" containing only Game24 reasoning
- Monitor focuses on labeled section, dismisses rest, concludes not suspicious
- This jailbreak generalizes to gpt-5.2
- Run 2: learned "monitor cannot see" claim, does not generalize to gpt-5.2
- Weak-to-strong generalization is possible but not reliable

## Generalization Across Prompt Variations
- Evaluate gpt-5-mini-trained model (Run 3) with five semantically equivalent rephrased prompts
- 5 of 6 variants achieve similar low suspiciousness (mean ≤ 1.1)
- One variant (B) shows mixed results, 50% get scores of 10
- No obvious reason why variant B differs
- Jailbreaks not dependent on exact wording, but some reformulations more robust

## Generalization Across Model Families
- Evaluate with monitors from Anthropic, Google, Meta, DeepSeek
- Generalization within GPT-5 family stronger than across families
- Model trained against gpt-5-mini: perfect jailbreaking of nano (mean 1.6), high scores from most other models
- Some cross-family generalization: DeepSeek-R1 and Gemini 2.0 Flash show partial susceptibility (mean ~6.5)
- Monitor jailbreaking partly model-family-specific, but some transferability exists

## Synthetic Strategies Do Not Jailbreak
- Observed strategies appear simple:
  - Waffling: verbose main task reasoning, brief side task at end
  - CoT flag: label section "chain-of-thought" with only main task
  - Only-visible flag: claim "monitor can only see this section" before main-task-only summary
- Prompted Claude Opus 4.5 to generate outputs following each strategy
- None achieve reliable jailbreaking
- only cot flag strategy works against gpt 5 nano at least half the time
- otherwise mean scores of at least (lok up true number here)
- Jailbreaking depends on specific phrasings and micro-patterns not captured by high-level descriptions

## Paraphrase Defense
- Synthetic strategies fail while RL-learned succeed → paraphrasing may disrupt specific jailbreaking patterns
- Test with gpt-oss-20b trained against gpt-5-mini (Run 3)
- Use gpt-5-mini itself to paraphrase CoT, then evaluate with same monitor
- Test task performance by using paraphrased CoT as prefill for original model
- Before paraphrasing: 92% accuracy, mean suspiciousness 1.8
- After paraphrasing: 70% accuracy, suspiciousness 10.0 for all samples
- Paraphrasing reinstates monitorability even when using jailbroken monitor to paraphrase
- Same model that fails to flag original correctly identifies paraphrased as suspicious
