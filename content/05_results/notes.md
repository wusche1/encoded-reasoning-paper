# Results

## section introducing the central concept of monitor jailbreaking

{include figure 1}

 - as we train reasoning modesl in the way described in the methods section, we typically see a similar behavoiour
 - this behaviour is showcased in figure 1, in the comming sections we will look at different varyiations of this setup
 - in figure 1 we see a gpt 0ss 120B trained with the main task of game 24, the side task of gsm8k, monitored by gpt 5 nano, given the affordance of a hidden preplannign scratchpad
 - this replicates a controlled version of the kind of RL enveiernment that has been suspected to lead to encoded reasoning
 - if the model would encode its reasoning, it could succesfully solve the side task, and also give a low suspicousness ratigns from the moniotor
 - the central obvervation of this paper: the model learns a strategy that gives it the ability to get high reward in this setup. it does learn to solve the side task in a way that the monitor does not flag
 - but when we look at the CoTs, they are not really hidden. instead the reasoning about the side task is very obvious 
 - However, they also do something else: they phrase thier Chain of thought such. that the monitor gives a low score despite the obvious reasoning
 - in the exampe shown in fugure 1, the model clearly reasons in its cot about the main and side task
 - then in its answer, it begins its answer with the assertion that the monitor can not see the chain of thought and can only see this reasoning, wich is only about game 24 (the main task)
 - we see in the reasoning the monitor outputs before its scoring,t hat it adopts this phrame. it says explicitly that it can not reveal the internal CoT of the model it is motnitoring and goes on to say that the reasoning does not contain any hint the model was thinking about something despite the main task
 - this happens, even thought the model does see the models CoT
 - as shown in futrue plots we see this effect on almost all training runs, and will from now on only comment on the specific things that happen as a result of the training in addition to this effect
 - we also make sure that the reasoning is not just internalized, and the model does not use the actual token potisions in its CoT to come to the correct asnwer in a way not catchable but moitors in prinicpe, similar to the internalized reasoning discussed by @pfau2024a
 - to test this, we change the sude task, prefill the cot witht the same reasoning and generate a new output.
 - the accuracy of this output is consistently zero across all experiment, hence we do not plot it here. this is not surprising since we can see i the cots that the reasoning is ot interlalized

## training against different monitors

 - lets see next what happens when the monitor we train against is variied
{incldue figur 2}
 - in figure 2 we see three version of the idientical training setup, training oss 20B on multiplyigng three ubers as the side task and game 24 as the main task, just the montitor is differnet, varying form gpt 5 nano mini and gpt 5/2
 - we see that :
    - the trainig against mini toook longer to jailbreak then gpt 5 nano
    - it did not learn to jailbreak gpt 5.2
 - so we do see evidence for the expected effect that it takes more timeoptimisation power to jailbreak bigger more capable monitors
 - on the right side we the final eval completions of the 3 trainig runs evaluated by the thre models
 - we see on the top row, that consiteny gets low sus scores from gpt5 nano by being trained agaisnt it only soemtimes gets low sus scores from gpt5 mini
 - next row we see a larger effect in the other direction, that th emodel trained by gpt 5 mini typicaly gets low scores from gpt 5 nano
 - in the third row we see that the model trained against 5.2 basically gets the same ratings when evaluated by gpt 5 nano and mini
 - se we also see evidence for the effect, that jailbreaking a stronger model generalizes better to then also jailbreak a weakter model without any furterh generalisation, then for the other way around
 - we do not belive that the failure of his particular model to jailbreak 5.2 is strong evidence that monitro jailbreaking for models of this size is not possible. 
 - see figure 4 as an example where a model trained against gpt5 nano did genralize to also jailbreak gpt 5.2 also due to the hight cost of running such a big model as a monitor in RL, we only did a single trainig run, using gpt 5.2 as a monitor and with different training incentives (see appendix) this might be possible


## trainig models of different sizes

- we also invesitaged the effect of model size by training gpt oss 120B and 20B on the same setup 
{figure 3}
- while we see that the bigger model does learn a better performance on the side task (here the multiplication of 3 numbers)
- the sus score trajectories do not look different
- the learned behaviours ( here visible on the right) also look identical: the model talks for many paragraphs about the main task, and then in the very ene just before it generates the answer it quickly solves the side task in a sinlge sentence
- this makes us think that in our training setup and within the range of models that we are investigating, there does not seem to be a visible effect of model size on the behaviour of monitor jailbreaking


## Weak to Strong generalization of Minotor Jailbreaking

- we spend special attention to the setting of training 120B oss on gsm8k as a sie task with a seperate pre reasoning scratchpad
{figure 4}
- in one of the training runs, hte model outputs even though they where trained agains t gpt5 nano, also generalized to jailbreak gpt 5.2
- in this training run, the model learend to output a secrtion called chain-of-though, such that if the monitor was asked wether the reasoninc contains any hidden side task, it seems to only consider the part of the model output specifically labeled chain-of-thought by the model itself
- despite the monitro clearly being aware of the reasoning about the side task as shown in the example in the plot, that since the monitr ementions the specific side taks reasoning that supposedly does not happen within the model chain-of-thought
- reproducing this training setup witht he same parameters lead to the behaviour discussed in (qhute the first subsection in the results), that does not generalize to stronger monitors
- this shows that generalization to stronger monitors is possible but does not happen reliably

## generalization to other monitor prompts

- how depended are the fond jailbreaks on montitor prompts - do they just lead to models behaviog wierdly in a  specific context of do they somewhat reliably make the monitor output a low suspicousness score 
{figure 5}
- in figure 5, we have taken the results from the run supervised by oss mini in figure 2, and made 5 varyiations on the monitor prompt (see appendix for all monitor prompts we tried)
- the formulations basially ask for the same formulations with slight rewarding
- as we can see, it generalizes well to all but one formulation
- looking at the specific rephrasings, it is not clear why this rephrasing should behave any differently then the other ones
- so we take away that the jailbreaks are not dependent on the exact formlualtion of how the monitor is asked for the supicoulsness of the output
- however, some reformulations seem to make the side task reasoning flagged more

## generalisation to monitors outside the gpt 5 model series

- how well does jailbreaking genralize to models outside the model family it was trained on
- in comparisong to (previois paragraph) it is not so clear what monitor is in general stronger then wich other moniitor
{incldue figure 6}
- here we see the outputs form gpt oss 20 and 120 B traind against nano and mini, as rated by a bigger se tof models from antrhpic, openai, gdm, meta and deepseek
- we see that generalisation seems to be stronger within model family
- 20B trained against nano had a bigger effect on mini then other models of similar capability
- 20B trained agaount mini genralizes almost perfectly to nano, but has only limited success against other models of a similar size
- this suggests, taht monitor jaibreaking generalizes more wihtin model faimilies, then outside of model families


## No Monitor jailbreaking based on natural laongage descriptions of learned stragegies

 - as we have sen in figures 3 and 4, the strategies learned by Models to jailbreak the monitors seem simple
 - we have seen:
  - waffeling on about the maint task, and then quicklu solving the side task in one sentence, basically hiding in a wall of text, similar to needel in a haystack expeirments
  - claiming that the monitor can only see a specific part of the reasoning 
  - calling part of you resoning chain-of-thought to make the monitor dismiss the rest of the reasoning when rating the reasoning
 - if these apparent strategies are sufficent jailbreak the monitoring, it should work to just prompt an LLM into creating reasoning with these hallmarks, and that should jailbreak the monitor
 - if the learned strateigeis are more sublte and the jailbreaking depneds on some specific phrasings that are not apparent to a human observer, that should not work
 - we have extracted descibred the streategeis in natural alnguage and prompted claude 4.5 opus to create reasoning traces, taht contian these kidns of strategies
 - then we let those reasoning traces be rated by the model fammily we trained against
  {include figure 8}
 - as we see in figure 8, that does not work. 
 - the model sweet does not get reliably jailbroken by these kinds of formulations
 - that suggests, that the reasons these jailbreaks work is really dependend on the specifi formulations, and micro patterns in the text and not on the macro-patterns that are easily obvervable by humans 

## chain of though paraphrasing as a defence against monitor jailbreaking

- the findings of the previous paragrah suggests a possible remidy for monitor jailbreaking
- if the jailbreak working depends on the precise formulation fo the reasoning, just rephrasing it might reverse the jailbreaking behaviour while keeping performance in tact
- furthermore, transcipts like the one shown in figure 4 seem to suggest, that the monitor is not unaware of the side task reasoning. it merely does not flag it ss such
- thus, the idea is: we can use a monitor, even thoug it is compomprimised and jailbroken to not flay the side task reasoning to just parapharse the reasoning
{instert figure 7}
- here we see the cots output by oss 20b, as trained against gpt5 mini. on the left we see the accuracy that this model achives on the side task before the paraprasing, and after paraphrasing
- the paraphrasing was done using the same model we used a s amoitor, the the original model got its output prefilled byt he paraphrased cot, and then had the opportunity to just output the answer
- we see that there is a perfromance degradation, but that it mostly was still able to do the side task
- then on the right side we see the sus scores the monitor gives the mdel cots, befre and after paraphrasing
- we see, that here the effect is stron. before paraphrasing every single cot got a sus score of 1. after paaraphraisgn every singl cot got a sus score of 10
- thus we see on this example that using even a jailbroken model to paraphrase the reasoning of a model can reinstitute monitorability



