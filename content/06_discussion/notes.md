# Discussion

## We establish monitor jailbreaking as a penomenon
- we see, that under optimisation pressure from cot monitors, the reasoning models we look at here, tend to leant to jailbreak the monitor watching them, wich allows them to openly reason aboout side tasks, even if th monitors would punish this
- we see this effect happening somewhat robustly, given different side tasks models and monitors
- the monitors are somewhat generally jailbroken, thier ironious low ranking deos not deed on the speciifc prompt used for eliciting the sus score
- we also make sure that we do not just see internalized reasoning due to the swapped side taske evaluations
- the variety of differnt strategies found by models here to jailbreak the montiors points to that modles do not only have aone potential jailbreak that we could fix and defend agianst (like warinig that just becasue a parapgraph is titled 'chain of thought', that doe snot mean that the rest is not also reasoning)
- there seems to be many different ways to jailbreak the moniotrs
- so even though we have not exhaustively covered the search space, espcially not taking:
    - other model families the the gpt oss familiy into account
    - looking at more then one main task
    - tarining against monitors outside the gpt5 model famility
- however, the robustness of the central results that we do see within our varyiations suggests a braoder phenomenon


## is this relevant for safety of frontier models?
- whie we see that stronger monitors are harder to learn jailbreaks agaist, and one run that direclty optimizing agianst gpt5.2 was unsucesfull, also saw an example fo a jailbreak generalizing to also work on gpt 5.2 
- since gpt 5.2 is in the order of magnitude of models powerful enough such that it is realistic that those models might be used as monitors in frontier training runs, if labs would choose to give monitor reward as part of RL, we think it is reaslistic that this kind of behaviour might emerge in cases that matter
- one 'realism' limitation here is of cause the side tasksk that we used. they are not malign, and it would not be reasonable to try to prevent a model form multplying numbers 
- however, if we admit this as an illustrative example and belive that if a model can smuggle a gsml8k question past a moniotr, it can also pass other things past a monitor these can be suggestive exeprmeints


## we show that moniot jailbreks are easy to defeat
- we show that the properties that make these leaned modelotuputs into effective jailbreaks are very brittle 
- they do not generalize to bigger monitors in most cases
- they generalize worse to monitors of other model families then the one we are trainig against
- just taking a natural language descirption ofhtier strategy and tellina another LLM to reason that way, does not lead to effective jailbreaks
- letting the monitor paraphrase the cot suddelny reveals the side task coginition again to the moniotrs scoring


## what does this mean for AI safety
- while this seems bad, we see this mostly as good new, since we find moniotr jailbreaking in situations, where we would expect some forms of encoded reasoning to occur
- we can not say concrete things about encodeing schemes, that models might learn under RL pressure, since such a behaviur has never been demonstrated
- but the behaviour of moniotr jailbreaking seems to have many outs, that retain the monitorability of a system, even if ti has jailbroken its monitor

## wayss to defend agaisnt /detect monitor jailbreaking
- so in comparis to encoded  reasonnoign steganography there are easy methods to detect cot montioring
- model traininers could have a backup monitor, that is smarter and from another model family, to check the results of the moniotor they use for trainig
- if the sus score form the use and backup monitors diverge, they at least know that their monitoring scheme was jailbroken. in comparison to some forms of encoed reasonig, like steganography, this gives the opportuninty to reevalutate the treaininf pipeline after such a failyure has been found
- presumably in addition to the suggestin that it migh be a good safety pracitce, to not use ones smareters trusted model as a monitor to take rewards form. it might also be straightforwardsly economically benificial to use a different model then ones bet trusted model for cot montioring in training, since jsmaller models owould cost less money here
- one could use more expensive better trusted models then only for double checking to see wether monitor railbreaking did occur
- since simple rephrasing so effecitvely removes the jailbreak, this might mewn that we do not even need a smarter trusted model then the one we train against, to detect monitor jailbreaking

- of cause a model learning monitor jailbreaking also still allows for humans to loook at the reasoning and label wether the model has osme concerning coginisiotn that we wanted to train out. 
- this would not be possible if the model would learn encoded reasoning insterad
- though, of cause, depending on the fequency of these kinds of reasoning in a mdoels ot, we might wlak into scaling costraingts with human overview


## in conclusion
- overall, we have demonstrated a failure mode that cot monitors exhibit when trained against them
- we show ways to detect and limit this failure mode
- this finding calls into quesiotn the plausability of the major story for how encoded reasoning might arise in reasoning models
- this would be a positive update towards the robistenss of cot monitoring 