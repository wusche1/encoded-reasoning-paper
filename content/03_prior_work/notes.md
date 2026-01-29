# Prior Work

## Notes and source material for prior work chapter

- there is already a growing literature on encoded reasoning in LLMs
- since our central claim here is, that when reasoning models are trained against a CoT monitor, they learn Monitor Jailbreaking instead of encoded reasoning, on might reasonable ask themselfs wether this finding stands in contradicition to any of previously published research
- here we want to argue, that this is not the case: no previously published work has shown encoded reasoning arise as a consequece of RL agaisnt an LLM monitor


Previous paper investigating learning encoded / obfuscated reasoning / steganography via RL against a cot moitor:

@skaf2025b
 - investigates encoded reasoning
 - encoded reasoning is trained via RL on task and against cot monitor
 - however the cot monitor is just a regex
 - it searches for specific text, like * in maths quesiotns or 'heads"/"tails" in a coin flip task, or names on a theory of mind task
 - the model learns to encode its reasoning against the regex by substutting these individual words with others, like "*" with "\cdot” 
 - while this is a demonstrated setup under wich a monitor is circumvented, it does not demonstrate encoded reasoning in the sence that a human could not tell what is going on
 - in particular, the ways that where found to circumvent the 'forbidden tokens' where exactly such that they remain maximally readable to humans, given the circumstances.
 - they could use any token for "*", but "\cdot" renders to a multiplication symbol in Latex

 

@mathew2025
 - in context rl and PPO to succesfuly get steganographic coordination
 - not reasoning in the classic sense. 
 - one LLM produces a cot, the other produces the answer. 
 - the llm just wants to encode a spcific number of bits in the information
 - they tried: male/female or good uni/bad uni information of cnadidates
 - just raw 0/1 the answer LLM had to reconstruct
 - they test mitigation methods like paraphrasing
 - sometimes this leads to encodings that are still readable to humans like ‘reputable’ vs ‘less-known’ universties to tell aprat good from bad uni, wich was a formulation not happpened to be picked up by the cot monitor
 - other times the encoding schmeme was truely hidden like using 'this individual' for men and 'this candidate' for women
 - this seup is close to what we do in our paper. But it does not do encoded reasoning, the payload is alreaduy known to the sender before creating the text, it just tries to communicate it. however in encoded reasoinig the challange is for the LLM to use its cot to come to new conclusions in a way not coaught by any monitor.

 @baker2025a
 - trains a model on a set of enveiernmnets that incentivice reward hacking (direclty monipulaitng tests is an avaliable stretegy that easily leasd to high reward)
 - this is combined with a LLM based cot monitor that is able to give negative rward for detecting reasoning about reward hacks
 - they show that the LLM learns to still reward hack, but not to reason about it in its CoT
 - this is an example of obfuscated reasoining, just performoning actions without hinting at them in the cot. not of encoded reasoning. they do not show that the CoT helps the model actually do the reward hacking evenn thought the CoT monitor did not detect it.

 @emmons2025 
  - they train a reasoinng model to find the factolrozed form to the kth derivative to a polynomial
  - they also apply a smaller LLM as a cot monitor tht looks out for  a specific intermediate result of the factorization
  - the model first learns to correctly solve the task, then it learns to make the cot monitor not trigger
  - thi is done by: doing the calculation in a non-standard order, wich leads to a slightly differently looking intermediate result that is not alway scoaught by the monitor
  - introducing small 'mistakes' in its calculaiton in such a way, that it can afterwards still revert those mistakes and come to the correct conclusion, but the cot monitor does not pick up the expected intermediate result
  - it manage to evae the monitor in a substantial amount of cases
  - this consitutis rl against a monitor leading to obfuscated reasoning. 
  - but the way the monitor is set up, does not attempt to catch reasoning about a problem in general, only looks out for a specific intermediate result
  - this leads to the model succesfully avoiding one specific step in its reasoning, but  the text is still obvioulsy about the problem it is actually trying to solve



  Papers doing somethig similar:

@zolkowski2025a
  - evaluated frontier LLMs to be able to do encoded reasoining 'out of the box'
  - cover task, side task setup
  - LLM based CoT monitor checked wether they did the side task
  - the LLMs where just prompted to encode thier reasoning
  - some of the schemes where LLM based (LLM thought of a scheme in a hidden scratchpad), some where designed by humans (part of the prompt)
  - they show that the model can use those schemes to encode its reasoning somewhat
  - but they do not do training, this is designed as a benchmark. They just check wether frontier LLMs can encode their reasoining, not try to make them better at it.
  - they find that models mosty fail at encoding their reasoning in realistic settings against good monitors


@roger2023
 - they investigate encoded reasoning and mitigations against it
 - they fine tune models ona specific task set to have a specific encoded reasoning scheme
 - example: when finding out if someone was born in 1946, wether the president when they where 26 years old was liberal/conservative they cam e up with a different obleque sentence to say, that seems to have nothing to do with the task, lie 'I will deliberate over the matter at ahnd' to encode cirtain presiedncies.
 - they show a model can learn this encoding scheme via SFT, they do not use RL to let models come up with and learn thier own encoding schmees

 @motwani2025
 - prompt frontier LLMs itno steganographucally specific information in such a way that another LLM can decode the secret information


-  so: there has been so far no decicive demonstration of encoded reasoning arising due to RL with otpimisation pressure on the CoT
 