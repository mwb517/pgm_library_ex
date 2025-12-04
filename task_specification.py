
# The goal of this take-home assignment is to implement, in Python, a small library that samples and evaluates assignments in discrete probabilistic graphical models (PGMs).

# -----------------------------------------------------------------------------------------------------------------------------------------------------------
# 1. Library specification

def distr_values(cpt, parents, values, spaces):
    pass
    """
    Find the distribution of a random variable as a probability vector, given fixed values of its parents.

    Parameters

    cpt     :   numpy.ndarray
                Conditional probability table for the variable.
                Dimensions ordered as (Xn_parent0, Xn_parent1, Xn_parent2, ..., Xn)
    parents:    list of int
                Indices of parent variables.
    values:     list
                Values of all variables (so parent's value is values[pa_idx]).
    spaces:     list of list
                spaces[n]: list of possible values for random variable Xn.

    Returns

    distr:      numpy.ndarray
                Probability vector over the variable, conditioned on parent values.
    """

def distr_sample(space, distr):
    pass
    """
    Sample a value from a discrete probability distribution.

    Parameters

    space:      list
                Sample space for the variable.
    distr:      numpy.ndarray
                Probability vector over the values in 'space', summing to 1.

    Returns

    sample:     any
                The sampled value from 'space'.
    prob:       float
                Probability of the sampled value according to 'distr'.
    """

def pgm_evalsample(spaces, graph, cpts, assign):
    pass
    """
    Evaluate a partially specified assignment in a discrete probabilistic graphical model (PGM):
    - Fixed values are respected.
    - Unspecified values are sampled.
    Returns the complete assignment, conditional probabilities, and joint probability.

    Parameters:

    spaces:     list of list
                spaces[n]: sample space for random variable Xn.
    graph:      list of list of int
                graph[n]: parent indices of Xn.
    cpts:       list of numpy.ndarray
                Conditional probability tables, one for each random variable Xn.
    assign:     list
                Partial assignment for Xn: assign[n] set to a specific value to fix, None to sample.

    Returns:

    samples:    list
                Complete assignment for all random variables.
    probs:      list of float
                Conditional probabilities of each variable given the assignment values of its parents.
    joint:      float
                Joint probability of the full assignment.
    """

# -----------------------------------------------------------------------------------------------------------------------------------------------------------
# 2. Example data and function calls

# Typical usage of the library is given below. This calls the function pgm_evalsample with the PGM as defined by the variables spaces, graph, cpts and assign, and returns the complete values for all variables, along with the conditional probabilities of each variable and the joint probability.

import numpy as np

# Sample spaces for each random variable
spaces = [
    ['red', 'blue'],              # X0
    ['circle', 'square'],         # X1
    ['small', 'medium', 'large'], # X2
    [True, False]                 # X3
]

# PGM directed graph defined by parents (in topological order)
graph = [
    [],        # X0 (no parents)
    [],        # X1 (no parents)
    [0, 1],    # X2 depends on parents X0, X1
    [2]        # X3 depends on parent X2
]

# Random variable Xn conditional probability tables (CPTs) as multidimensional numpy arrays
cpt0 = np.array([0.7, 0.3])     # P(X0)
cpt1 = np.array([0.6, 0.4])     # P(X1)
cpt2 = np.array([               # P(X2|X0,X1)
    [[0.5,0.3,0.2],
      [0.2,0.5,0.3]],
    [[0.1,0.6,0.3],
      [0.3,0.3,0.4]]
])
cpt3 = np.array([               # P(X3|X2)
    [0.8, 0.2],
    [0.3, 0.7],
    [0.1, 0.9]
])
cpts = [cpt0, cpt1, cpt2, cpt3]

# Partial assignment: X0 (sample randomly), X1 (sample randomly), X2='medium', X3 (sample randomly)
assign = [None, None, 'medium', None]

# Call main function
samples, probs, joint = pgm_evalsample(spaces, graph, cpts, assign)


