"""
=============================================================================
STAGE 02: JOINT PROBABILITY & CONDITIONAL PROBABILITY
=============================================================================
Machine Learning rarely looks at just one variable in isolation. We care about
how variables interact! If X is an image and Y is a label (Dog/Cat), ML is 
entirely dedicated to finding P(Y | X).

CORE CONCEPTS:
1. Joint Probability: P(X, Y) -> "What is the probability of X AND Y happening?"
2. Marginal Probability: P(X) -> "What is the probability of X happening overall?"
3. Conditional Probability: P(X | Y) -> "Given that Y definitely happened, what is the probability of X?"
4. Law of Total Probability: Breaking a big probability into smaller, conditional chunks.

PROJECT:
Build a mathematical Spam Filter without using any ML libraries. We will use pure
Conditional Probability to calculate P(Spam | Contains 'Lottery').
"""

import pandas as pd

print("=== PART 1: THE DATASET ===")
# Let's create a tiny universe of 10 emails.
# Columns: 'Type' (Spam/Ham) and 'Contains_Lottery' (Yes/No)
data = {
    'Type': ['Spam', 'Spam', 'Spam', 'Spam', 'Ham', 'Ham', 'Ham', 'Ham', 'Ham', 'Ham'],  
    'Contains_Lottery': ['Yes', 'Yes', 'Yes', 'No', 'Yes', 'No', 'No', 'No', 'No', 'No']
}
df = pd.DataFrame(data)

# Let's build a "Contingency Table" (a grid showing counts of everything)
contingency_table = pd.crosstab(df['Type'], df['Contains_Lottery'], margins=True)
print("Contingency Table (Counts):\n", contingency_table)
print("\nWe have 10 total emails. 4 are Spam, 6 are Ham (Normal).")


print("\n=== PART 2: MARGINAL PROBABILITY P(X) ===")
# Marginal Probability is just looking at the absolute totals (the "margins" of the table).
# It ignores everything else.

# P(Spam) = Total Spam / Total Emails
p_spam = 4 / 10
# P(Lottery) = Total Emails containing 'Lottery' / Total Emails
p_lottery = 4 / 10

print(f"P(Spam): {p_spam:.2f} (40% of all emails are Spam)")
print(f"P(Lottery): {p_lottery:.2f} (40% of all emails contain the word 'Lottery')")


print("\n=== PART 3: JOINT PROBABILITY P(X, Y) ===")
# Joint Probability asks for the intersection: Both things happening at the exact same time.

# P(Spam AND Lottery) = Emails that are BOTH Spam and contain 'Lottery' / Total Emails
# Looking at the table, there are 3 emails that fit this exact description.
p_spam_and_lottery = 3 / 10

print(f"P(Spam AND Lottery): {p_spam_and_lottery:.2f} (30% of all emails are Spam AND have 'Lottery')")


print("\n=== PART 4: THE SPAM FILTER (CONDITIONAL PROBABILITY) ===")
# Conditional Probability is the absolute core of Machine Learning inference.
# The notation is P(X | Y), which reads "Probability of X GIVEN Y".
# 
# Scenario: A new email arrives. We scan it, and we see it contains the word "Lottery".
# We don't care about the whole universe of 10 emails anymore. Our universe shrinks 
# ONLY to the 4 emails that contain "Lottery". 
# 
# Question: Given that it contains "Lottery", what is the probability it is Spam?
# Math Formula: P(Spam | Lottery) = P(Spam AND Lottery) / P(Lottery)

p_spam_given_lottery = p_spam_and_lottery / p_lottery

print(f"P(Spam | Lottery) = {p_spam_and_lottery:.2f} / {p_lottery:.2f} = {p_spam_given_lottery:.2f}")
print(f"Result: If an email contains 'Lottery', there is a {p_spam_given_lottery*100:.0f}% chance it is Spam!")

# The algorithm's decision rule: 
if p_spam_given_lottery > 0.5:
    print("Algorithm Prediction: 🚨 FLAG AS SPAM 🚨")
else:
    print("Algorithm Prediction: ✅ NORMAL EMAIL ✅")


print("\n=== PART 5: THE LAW OF TOTAL PROBABILITY ===")
# The Law of Total Probability says that if you want to find the overall probability of something (like P(Lottery)),
# you can calculate it by adding up all the conditional probabilities in every scenario!
# 
# Formula: P(Lottery) = [ P(Lottery | Spam) * P(Spam) ]  +  [ P(Lottery | Ham) * P(Ham) ]
# Let's prove it with code!

# P(Lottery | Spam) = Out of the 4 Spam emails, 3 have 'Lottery'
p_lottery_given_spam = 3 / 4

# P(Lottery | Ham) = Out of the 6 Ham emails, 1 has 'Lottery'
p_lottery_given_ham = 1 / 6

# Let's calculate P(Lottery) using the Law:
calculated_p_lottery = (p_lottery_given_spam * p_spam) + (p_lottery_given_ham * (6/10))

print(f"Calculated P(Lottery) using the Law: {calculated_p_lottery:.2f}")
print("It perfectly matches our Marginal Probability from Part 2! The math is perfectly symmetric.")


# If X is an image and Y is a label (Dog/Cat), ML is entirely dedicated to finding P(Y | X).