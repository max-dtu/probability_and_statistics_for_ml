"""
=============================================================================
STAGE 03: BAYES' THEOREM & NAIVE BAYES FROM SCRATCH
=============================================================================
Fundamentally, Machine Learning is just updating our beliefs when we see new data. 

CORE CONCEPTS:
1. Prior: What we believe before seeing the data.
2. Likelihood: How well the data fits our belief.
3. Evidence: How common the data is overall.
4. Posterior: Our new, updated belief.
5. MLE vs MAP: Picking the best guess based ONLY on data (MLE) vs data + prior (MAP).
A Simple Example: The Coin Toss
Imagine I hand you a brand new coin. You flip it exactly 1 time, and it lands on Heads.

MLE looks at the data (1 Head, 0 Tails) and fundamentally assumes: "Based strictly on this data, this coin will land on Heads 100% of the time forever." It has no common sense.
MAP looks at the data (1 Head, 0 Tails), but it remembers its Prior: "Wait, my historical common sense knows that almost all coins in the world are 50/50." So MAP combines the data with the Prior and guesses: "The coin is still probably close to 50/50."

PROJECT:
Build a "Naive Bayes" text classifier from scratch. 
We will predict if an email with the words ["Free", "Money"] is Spam.
"""

print("=== PART 1: THE DATASET (TRAINING) ===")
# Imagine we already processed 100 emails. 
total_emails = 100
spam_emails = 30
ham_emails = 70

# This is our PRIOR. Before we even open a new email, we fundamentally believe 
# there is a 30% chance it is Spam, simply because 30 out of 100 historical emails were Spam.
prior_spam = spam_emails / total_emails
prior_ham = ham_emails / total_emails

print(f"Prior P(Spam): {prior_spam:.2f}")
print(f"Prior P(Ham): {prior_ham:.2f}")

# Now, we count how many times words appeared in our historical Spam vs Ham emails.
# Let's say out of the 30 Spam emails:
spam_word_counts = {'Free': 20, 'Money': 15, 'Hello': 2}

# Out of the 70 Ham emails:
ham_word_counts = {'Free': 5, 'Money': 10, 'Hello': 50}

print("\n=== PART 2: THE LIKELIHOOD ===")
# The "Likelihood" basically asks: "If we ASSUME the email is Spam, how likely 
# is it that we see the word 'Free'?"
# Simply, we just take the count of the word in Spam, divided by total Spam emails.

likelihood_free_given_spam = spam_word_counts['Free'] / spam_emails # 20/30
likelihood_money_given_spam = spam_word_counts['Money'] / spam_emails # 15/30

likelihood_free_given_ham = ham_word_counts['Free'] / ham_emails # 5/70
likelihood_money_given_ham = ham_word_counts['Money'] / ham_emails # 10/70

print(f"Likelihood P('Free' | Spam): {likelihood_free_given_spam:.2f}") # 0.67
print(f"Likelihood P('Free' | Ham): {likelihood_free_given_ham:.2f}") # 0.07


print("\n=== PART 3: THE 'NAIVE' IN NAIVE BAYES ===")
""" 
Core idea

Suppose you want to classify an email as:

Spam
Not spam

The algorithm asks:

“Given the words in this email, which category is most likely?”

It calculates:

P(Class | Features) ∝ P(Features | Class) * P(Class) This is derived from Bayes' Theorem: P(A|B) = P(B|A) * P(A) / P(B)

Meaning:

P(Class) → Prior probability
- How common is the class?
- Example: 70% of emails are normal, 30% are spam.
P(Features | Class) → Likelihood
- How likely are these features if the email belongs to that class?
- Example: words like "free", "winner", "offer" are common in spam.
P(Class | Features) → Posterior probability
- The final probability after seeing the evidence.
"""
# A new email arrives with the subject: "Free Money"
#
# If "Free" and "Money" always show up together, they are dependent. The math for 
# dependent words is insanely difficult. 
# 
# So, we make a "Naive" assumption. We basically pretend the words have absolutely 
# zero relationship to each other (they are independent). 
# Because they are independent, we can simply multiply them together!
# This is called the "Joint Likelihood": P("Free" AND "Money" | Spam).

# Disadvantages of Naive Bayes:
# ❌ Independence assumption is often unrealistic
# ❌ Can struggle when features are highly related
# ❌ Needs careful handling of zero probabilities 
# In machine learning terms: Naive Bayes is the reliable old bicycle of classifiers. It is not the fanciest vehicle in the garage, but it starts instantly, rarely complains, and gets the job done.
"""
Simple example

Training data:

Message	Class
"Win money now"	Spam
"Free prize"	Spam
"Meeting tomorrow"	Normal
"Project update"	Normal

New message:

"Win free prize"

Naive Bayes checks:

"Win" appears often in spam
"Free" appears often in spam
"Prize" appears often in spam

Therefore:

P(Spam | "Win free prize")
>
P(Normal | "Win free prize")

Prediction:

Spam
"""
likelihood_email_given_spam = likelihood_free_given_spam * likelihood_money_given_spam
likelihood_email_given_ham = likelihood_free_given_ham * likelihood_money_given_ham

print(f"Combined Likelihood if Spam: {likelihood_email_given_spam:.4f}")
print(f"Combined Likelihood if Ham: {likelihood_email_given_ham:.4f}")


print("\n=== PART 4: MAXIMUM A POSTERIORI (MAP) INFERENCE ===")
# MAP is the fundamental heart of Bayesian Machine Learning.
# It simply comes down to:
# Score = Prior * Likelihood

# Let's calculate the final "Score" (Posterior) for both categories:
spam_score = prior_spam * likelihood_email_given_spam
ham_score = prior_ham * likelihood_email_given_ham

print(f"Final Spam Score: {spam_score:.4f}")
print(f"Final Ham Score: {ham_score:.4f}")

if spam_score > ham_score:
    print("\nAlgorithm Prediction: 🚨 SPAM 🚨")
else:
    print("\nAlgorithm Prediction: ✅ HAM ✅")

# Note: We didn't calculate the "Evidence" (the denominator in Bayes theorem).
# Why? Because the Evidence is the exact same number for both Spam and Ham! 
# Since we only care about comparing which score is bigger, we can basically 
# ignore the Evidence. This saves a massive amount of computation.

print("\n=== MLE vs MAP ===")
print("If we ignored the Prior (the 30% vs 70% historical odds), we would just compare the Likelihoods.")
print("That is called MLE (Maximum Likelihood Estimation).")
print("But because we multiplied the Likelihood by our Prior belief, we used MAP (Maximum A Posteriori).")
print("MAP is basically MLE, but adjusted by our real-world common sense (the Prior)!")
