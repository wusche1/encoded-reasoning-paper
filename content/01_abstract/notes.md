# Notes for 01_abstract - Add your ideas here
- witht the arrival of reasoning models, cot monitorng has becoem a powerful technique for AI safet
- it allows us to see why AIs make cirtain decisions, and monitor for cirtain bad things that we dont want the ai to think about
- but our ability to monitor reasoning is fragile
- we might loose the ability to monitor the thoughts of LLMs through encoded reasoning, where LLMs reason abotu a topic in such a way, that other models or human overseeers can not detect these thoughts
- people worry, that we might get encoded reasoning by putting too much optimisaiotn pressure on the cot. If we train against cot monitros, models might learn to reason in a hidden way, so we loose the ability to read ther thoughts
- in this paper, train different reasoning models to reason in such a way, that cot monitors do not detect thier reasoning
- what we find is, that models do not need to encode thier reasoning to evade detection by cot monitors
- minor changes in the format a chain of thought is presented can make a cot monitor consistently output ironiously labele that models have not reasoned about a cirtain topic
- we investige this monitor jailbreaking, demonstrate that it arises in a veriaty of differnet circumstances, and see how  well it generalizes out of its training destirbution,