# Rubik's Cube Solving Statistics Models
This is public repository with data taken from [The History of Rubik's Cube World Records](https://ruwix.com/the-rubiks-cube/history-of-the-world-record-evolution/). 

The goal is to use `scipy.optimize` to find a model that (a) accurately models the data, and (b) reasonably predicts future solving times. Since the data cuts off around mid 2015, current solving statistics (i.e. top 100 average today) can be used as a benchmark for how the model performs. 

So far, I'm particularly interested in the top100 average and single data, since that seems the least "noisy". 

## Layout
Models to try optimizing should go in the `util/models.py` module. Optimizers that use these models to fit to the data should go in `util/model_data.py`. 

The `analyze.py` script can then be ran to import the data, fit a model to it, and plot the results to `plot.png`. 
