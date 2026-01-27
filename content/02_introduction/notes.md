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
- if a model is put in an RL enveienemnt, where there are some high reward strageies (like reward hacking) that the dvelopler does not want to model to take, and they deploy a cot monitor to give a reward penalty for thinking about these strategies, the highest reward thing the model could do is reason about the unwanted high reward strategy in a way that the monitor does not catch.
- This means that the RL might drive the model to learn encoded reasoning, or even steganography, as this is the behaviour and capability that the reward process is implicitly selecting for

## This Paper
- Investigate reasoning models under optimization pressure from CoT monitor
- RL environment: main task + side task, negative reward if monitor detects the model doing anything but main task reasoning
- as models we take GPT oss model series and as monitors the gpt 5 model series

## Surprising Finding: Monitor Jailbreaking
- Models evade monitor but NOT via hidden encoding
- Instead learn to phrase/present reasoning so monitor doesn't flag it
- while the monitors reliably claim that the model did not reason about anything but the main task, the reasoning about the side task is still completely trasnpatent to a human looking at the CoT
- We propose the term monitor jailberaking to describe this phenomenon
- it does not fit the definition of encoded reasoning, as the reasoning is not hidden from humans @lanham2023a @ray2022 @roger2023

## Comparison to other ways of finidng jailbreaks
- there have been other papers, that have looked at automated ways to find jailbreaks @zou2023 
- and have also showm, that you can use RL to generate such jailbreaks @chen2025
- the point here is not to improve on these methods, but instead to showcase that these kinds of learned jailbreaks are a natural side effect of putting optimisation pressure on the Chain of Thouht by taking reward form LLMs overseeing the reasoning process

## Contributions
- we show that Monitor jailbreaking arises reliably across different models, monitors, side tasks
- we show that a model that was trained against one monitor, also generalizes to succesfully jailbreaks other models taht it was not trained against
- we show that this generalization often happens to monitors of comparable or smaller size, but can also happen from smaller to bigger monitors (dont sy small big, say more less capable)
- Jailbreaks generalize across different monitor prompts
- Strategies look simple (burying reasoning, claiming monitor can't see, labeling parts) but exact RL-learned formulation matters. just creating cots with these easily observable characteristics do not succsfully jailbreak the monittors
- Trusted paraphrasing works: a compromised moniotr can be used to parapharse the cot, this paraphrased cot can then be corrrectly falgged by this same monitor, these paraphrased cots can be used as prefills of responses of the model and they can with minor cost in performance do the main and side tasks
