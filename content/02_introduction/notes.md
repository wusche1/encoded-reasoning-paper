# Introduction Notes

## CoT Monitoring as Safety Technique
- CoT monitoring is important safety technique @korbak2025
- Recent uses: detecting alignment faking @greenblatt2024, agentic misalignment @lynch2025, scheming @schoen2025
- Could enable better controle protocols @arnav2025 safety cases @clymer2024a if computations in the cot are neccecary for dangerous capabilities @schulz2025

## CoT Monitorability Problems
- One thing, that makes monitorability more difficult is that CoT unfaithfunless.
- models might not revearl thier true reasoning in thier cot @turpin2023a @lanham2023a @arcuschin2025a @barez2025
- while this makes many forms of cot monitoring more difficult, we can still look out for reasoning that is neccecary for performing some action @emmons2025
- there are two things that might endanger this ability in the futrure: neuralease, where reasoning modles output just latents in thier cot @hao2024 @geiping2025 and encoded reasoninng where models reason in such a way that a human looking at the cot can not interpret the reasoning that is going on @lanham2023a  
- neuralease is an arcitectural property, so while it makes cot monitoring impossible, at least operators know that they can not monitor its reasoning. with encoded reasoning on the other hand, it can be unclear wether it is happening, since you can also encode text about one topic to look innocently like you where reasoning abotu sothing completely differntly, called steganography @ray2022 @roger2023

## Computational Role of CoT
- In consideratins what might lead a reasoining model to learn encoded reasoning and specifically steganography, optimisation pressure from CoT monitors during RL is considered among the most likely drivers @korbak2025 @schulz2025
- if a model is put in an RL enveienemnt, where 

## This Paper
- Investigate reasoning models under optimization pressure from CoT monitor
- RL environment: main task + side task, negative reward if monitor detects side task reasoning
- Goal: produce model organisms of encoded reasoning

## Surprising Finding: Monitor Jailbreaking
- Models evade monitor but NOT via hidden encoding
- Instead learn to phrase/present reasoning so monitor doesn't flag it
- Call this "monitor jailbreaking"

## Contributions
- Monitor jailbreaking arises reliably across different models, monitors, side tasks
- Jailbreaks often generalize to weaker monitors, sometimes to stronger
- Jailbreaks generalize across different monitor prompts
- Strategies look simple (burying reasoning, claiming monitor can't see, labeling parts) but exact RL-learned formulation matters
- Trusted paraphrasing works: paraphrased CoTs still let model solve both tasks, but monitor now correctly flags them
