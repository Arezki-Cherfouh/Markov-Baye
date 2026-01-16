Markov Chains and Bayesian Networks – Probabilistic Graphical Models

This project is a comprehensive demonstration of probabilistic graphical models using Python and pgmpy. It covers both Markov Chains and Bayesian Networks, showing how probability can be used to model uncertainty, temporal processes, and complex dependencies between variables.

The project includes several self-contained examples:

1. Markov Chain – Weather Prediction
   A simple Markov Chain models weather transitions (Sunny/Rainy) over time. It demonstrates transition matrices, sequence simulation, manual probability calculation, and stochastic sampling.

2. Markov Chain – Text Generation
   A character-level Markov Chain learns transition probabilities from a short text and generates new text sequences, illustrating how Markov models can be applied to language modeling.

3. Bayesian Network – Medical Diagnosis
   A Bayesian Network models a disease, medical test results, and symptoms. It demonstrates conditional probability tables (CPDs), probabilistic inference, and how evidence updates beliefs using Variable Elimination.

4. Bayesian Network – Alarm System
   A classic probabilistic reasoning example involving burglary, earthquake, alarm activation, and phone calls. Multiple inference queries show causal reasoning and explaining-away effects.

5. Bayesian Network – Sampling
   Forward sampling is used to generate data from a Bayesian Network and estimate probabilities empirically, reinforcing the connection between theory and simulation.

6. Bayesian Network – Preference-Based Decision Model
   A custom Bayesian Network models a decision outcome (Marriage) based on multiple traits and weighted preferences. The marriage probability is computed automatically from priorities, and posterior inference is performed given evidence.

Key concepts demonstrated:

Markov property and state transitions
Probabilistic sequence generation
Bayesian Network structure and CPDs
Exact inference with Variable Elimination
Forward sampling and empirical estimation
Modeling subjective preferences with probabilities

Technologies used:
Python, NumPy, pgmpy

Purpose:
Educational and practical exploration of probabilistic reasoning, uncertainty modeling, and decision-making using Markov Chains and Bayesian Networks.
