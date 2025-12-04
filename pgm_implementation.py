import numpy as np


def distr_values(cpt, parents, values, spaces):

    indices = []

    # Resolve the indices for the parent values
    for p_idx in parents:
        parent_val = values[p_idx]
        # Find the integer index of the parent's value in its sample space
        val_idx = spaces[p_idx].index(parent_val)
        indices.append(val_idx)

    # If there are parents, we slice the CPT using the tuple of indices.
    # If there are no parents, indices is empty, and cpt[()] returns the whole array (the prior).
    distr = cpt[tuple(indices)]
    return distr


def distr_sample(space, distr):

    # Sample a value from the space using the provided probability distribution
    sample = np.random.choice(space, p=distr)
    # add another line here for transforming output (stripping the unnecessary string)

    # Find the probability associated with the sampled value
    # We look up the index of the sampled value in the space to get the exact prob from distr
    idx = space.index(sample)
    sample = space[idx] # this line trims unnecessary info
    prob = float(distr[idx])

    return sample, prob


def pgm_evalsample(spaces, graph, cpts, assign):

    # Create a copy of the assignment to build the complete sample set
    samples = list(assign)
    probs = []
    joint = 1.0

    num_vars = len(spaces)

    # Iterate through variables in the order provided (assumed topological)
    for n in range(num_vars):
        # 1. Determine the distribution for Xn given the current values of its parents
        parents = graph[n]
        cpt = cpts[n]

        # At this point in topological order, parent values in 'samples' are already set
        # (either fixed in input or sampled in previous steps)
        distr = distr_values(cpt, parents, samples, spaces)

        # 2. Determine the value and probability for Xn
        current_val = samples[n]

        if current_val is not None:
            # Case A: Value is fixed
            # We must respect the assignment, but calculate its probability given parents
            val_idx = spaces[n].index(current_val)
            p = distr[val_idx]
            val = current_val
        else:
            # Case B: Value is missing (None), so we sample it
            val, p = distr_sample(spaces[n], distr)
            samples[n] = val

        # 3. Store results
        probs.append(float(p))
        joint *= p

    return samples, probs, joint

# np.random.seed(42)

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

print(samples, probs, joint)