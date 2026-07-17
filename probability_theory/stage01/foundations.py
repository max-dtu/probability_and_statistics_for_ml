"""
=============================================================================
STAGE 01: PROBABILITY FOUNDATIONS & CALCULUS
=============================================================================
Before we can build Machine Learning models, we must understand the language
of uncertainty: Probability.

CORE CONCEPTS:
1. Random Variables (Discrete vs Continuous)
2. PMF (Probability Mass Function) vs PDF (Probability Density Function) vs CDF (Cumulative)
3. Expectation (Mean) and Variance (Spread)
4. Covariance & Correlation (How two variables move together)
5. Independence vs Uncorrelated (A massive distinction in ML!)

PROJECT:
Simulate and visualize a Gaussian Mixture Model (GMM) - overlapping distributions.
"""

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

print("=== PART 1: INDEPENDENCE VS UNCORRELATED ===")
# One of the biggest traps in Machine Learning!
# Correlation ONLY measures LINEAR relationships.
# Independence means they have absolutely no relationship (linear or non-linear).

# Let's generate X from a uniform distribution (Random numbers between -10 and 10)
X = np.random.uniform(-10, 10, 1000)

# Let Y be a perfect parabola of X (Y = X^2). They are 100% DEPENDENT!
Y = X**2

# Let's calculate the Pearson Correlation Coefficient
correlation_matrix = np.corrcoef(X, Y)
correlation_xy = correlation_matrix[0, 1]

print("We defined Y = X^2. If you know X, you know Y exactly. They are perfectly dependent.")
print(f"Yet, their Correlation is: {correlation_xy:.4f}")
print("Why? Because correlation only looks for straight lines. A parabola goes down then up,")
print("canceling out the correlation to 0. \nRule: Independent variables are always uncorrelated,")
print("but uncorrelated variables are NOT always independent!\n")


print("=== PART 2: PMF vs PDF vs CDF ===")
# PMF (Probability Mass Function): For DISCRETE data (like rolling a dice). P(X=3) = 1/6.
# PDF (Probability Density Function): For CONTINUOUS data (like height). P(X=5.1234ft) = 0.
#   Wait, why 0? Because the probability of an exact, infinite decimal is zero.
#   For continuous data, we must use Calculus (Integration) over an area to get probability!
# CDF (Cumulative Density Function): The probability that X is LESS THAN or EQUAL to a value.

# Let's look at the standard Normal Distribution (Gaussian)
mean = 0
std_dev = 1

# What is the PDF at exactly 0? (The height of the bell curve)
# We calculate the height of the PDF so we can compare it to another height. Whichever height is taller is the most likely answer.

pdf_at_0 = stats.norm.pdf(0, loc=mean, scale=std_dev)
print(f"Height of the PDF bell curve at 0: {pdf_at_0:.4f}")

# What is the probability of being exactly 0? It is 0! 
# But what is the probability of being LESS THAN 0? (The CDF)
cdf_at_0 = stats.norm.cdf(0, loc=mean, scale=std_dev)
print(f"Probability of being LESS than 0 (CDF): {cdf_at_0:.4f} (Exactly 50%!)\n")


print("=== PART 3: PROJECT - SIMULATING GAUSSIAN MIXTURES ===")
"""
A single Gaussian (bell curve) is often too simple for real ML data.
What if our data comes from two different populations? (E.g., heights of men and women combined).
This creates a "Gaussian Mixture".
"""

# Let's simulate Heights (in inches)
np.random.seed(42)

# Population 1 (Women): Mean = 64 inches, Std Dev = 2.5
women_heights = np.random.normal(loc=64, scale=2.5, size=1000)

# Population 2 (Men): Mean = 69 inches, Std Dev = 3.0
men_heights = np.random.normal(loc=69, scale=3.0, size=1000)

# The "Mixture" (The entire human population in our town)
# We literally just combine the two datasets
mixed_population = np.concatenate([women_heights, men_heights])

# Let's plot it to see the shape!
plt.figure(figsize=(10, 6))

# Plot the combined mixture histogram
plt.hist(mixed_population, bins=50, density=True, alpha=0.5, color='gray', label='Mixed Population (The Data)')

# Plot the underlying theoretical PDFs using math!
x_axis = np.linspace(55, 80, 1000)
pdf_women = stats.norm.pdf(x_axis, loc=64, scale=2.5)
pdf_men = stats.norm.pdf(x_axis, loc=69, scale=3.0)

# The theoretical mixture PDF is just the average of the two PDFs (since we have 50/50 men and women)
pdf_mixture = 0.5 * pdf_women + 0.5 * pdf_men

plt.plot(x_axis, pdf_women, color='pink', linestyle='--', label='Women PDF')
plt.plot(x_axis, pdf_men, color='blue', linestyle='--', label='Men PDF')
plt.plot(x_axis, pdf_mixture, color='black', linewidth=2, label='True Mixture PDF')

plt.title("Gaussian Mixture Model (GMM) - Two Overlapping Populations")
plt.xlabel("Height (inches)")
plt.ylabel("Probability Density")
plt.legend()
plt.grid(True, alpha=0.3)

# Save the plot
plot_path = "gaussian_mixture.png"
plt.savefig(plot_path)
print(f"Generated Gaussian Mixture plot: {plot_path}")
print("Open the image to see how simple probability distributions combine to form complex data shapes!")

# The combined graph (the Gaussian Mixture Model) reveals one of the most powerful secrets in Data Science: Complex, messy data is often just simple datasets mixed together.

# Un-Mixing the Data: By looking at the math, we proved that adding two perfectly normal, simple bell curves (the blue line and the pink line) perfectly creates the messy, complicated black line.

# The Goal of Unsupervised Machine Learning: Imagine you only had the gray bars, and you didn't know who was a Man or a Woman. A Machine Learning algorithm called a GMM (Gaussian Mixture Model) can look at that bumpy shape and automatically "un-mix" the data, reverse-engineering the blue and pink lines to magically discover the two genders without you ever telling it!
