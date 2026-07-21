# distributions

## discrete distributions 
### Bernoulli: 
- x = np.random.choice([0, 1], p=[0.5, 0.5])
- Shape = 2 bars

### Binomial: 
- x = np.random.binomial(n, p)
- Shape = n bars forming a bell curve 

### Poisson: 
- x = np.random.poisson(lam), lam is the mean and variance of the distribution
- Shape = n bars forming a right-skewed bell curve for small lambda, and bell curve for large lambda (over 10)

### Multinomial (Categorical):
- x = np.random.multinomial(n, [p1, p2, p3...])
- What is it: It is the exact same thing as a Binomial distribution, except instead of flipping a coin (2 possible outcomes: Heads/Tails), you are rolling a rigged dice (3+ possible outcomes: Cat, Dog, Bird – Multi-Class Classification).
- Why ML needs it: This is the mathematical foundation for "Softmax" cross-entropy, which is how ChatGPT chooses the next word out of 50,000 possible words!

## continuous distributions 
### Exponential: 
- x = np.random.exponential(scale), scale is the mean of the distribution
- Most of the time you get your email faster than the average time. commonly used to model waiting times between events in a poisson process.

### Uniform: 
- x = np.random.uniform(a, b), a is the minimum value, b is the maximum value
- Shape: flat line. Every number between a and b is equally likely

### Normal: 
- x = np.random.normal(mu, sigma), mu is the mean, sigma is the standard deviation
- The classic Bell Curve



