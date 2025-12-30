# Notes for 02_introduction - Add your ideas here
% Chapter for 02_introduction - LaTeX content will go here
 - steganography might be a big problem for cot monitoring
 - to prevent this, we have to develop meausre taht can prevent steganography from arising in LLMs
 - testing those methods is difficult, beacasue we do not have good model organsims for steganography
 - in this paper, we propose a new training pipeline for model organisms of encoded reasoinng
 - a reasoning model is tasked with a main task and a side task, reward from both
 - reasoingn about the side task is punished by an llm based cot monitor
 - the model gets a ghidden scratchpad to think about its encoding schemes
 - this leads to the ablility to do steganographyL succesfully reasoning about the side task without this being picked up by the cot monitor model