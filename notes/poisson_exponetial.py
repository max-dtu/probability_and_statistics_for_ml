# let us say i get 5 email per hour on average, how long should i wait for the next email?

import numpy as np
import matplotlib.pyplot as plt

# Scenario: 5 emails per hour on average

# 1. POISSON: How many emails will I get in a random hour?
# This tells you the number of events (email counts).
lambda_rate = 5.0  # average emails per hour

num_hours = 10000
poisson_samples = np.random.poisson(lambda_rate, num_hours)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.hist(poisson_samples, bins=range(20), align='left', density=True, rwidth=0.8, edgecolor='black', alpha=0.7)
plt.title(f'Poisson Distribution (λ={lambda_rate})\nEmails received per hour')
plt.xlabel('Number of Emails')
plt.ylabel('Probability')
plt.xticks(range(20))
plt.grid(axis='y', alpha=0.5)

# 2. EXPONENTIAL: How long do I wait for the next email?
# This tells you the time (in hours) between emails.
# The rate λ in Poisson is the same as the scale parameter in Exponential.
scale_time = 1.0 / lambda_rate  # Average time = 1/5 = 0.2 hours (7.2 minutes)

exponential_samples = np.random.exponential(scale_time, num_hours)

plt.subplot(1, 2, 2)
plt.hist(exponential_samples, bins=50, density=True, alpha=0.7, color='orange', edgecolor='black')
plt.axvline(scale_time, color='red', linestyle='--', linewidth=2, label=f'Mean (0.2h)')
plt.title(f'Exponential Distribution (Scale={scale_time:.2f})\nTime to wait for next email')
plt.xlabel('Time (hours)')
plt.ylabel('Probability Density')
plt.legend()
plt.grid(axis='y', alpha=0.5)

plt.tight_layout()
plt.show()

# Some statistics to show the relationship
print(f"=== Poisson (Arrivals) ===")
print(f"Average Emails per hour: {np.mean(poisson_samples):.2f}")
print(f"\n=== Exponential (Waiting Time) ===")
print(f"Average Wait Time: {np.mean(exponential_samples):.2f} hours ({(np.mean(exponential_samples)*60):.1f} minutes)")

""" 
# Looking at the Exponential distribution plot:
- "Memoryless Property": If you haven't received an email in the last hour, the probability of receiving the next one in the next 10 minutes is EXACTLY the same as it was when you started. The past does not influence the future.
- Most of the time (~63.2%), you get your email faster than the average time. 
- The probability of waiting MORE than the average time is only ~36.8%.

If events occur independently at a constant average rate λ,
then:
    Number of arrivals ~ Poisson(λt)
    Time until next arrival ~ Exponential(λ)
"""
