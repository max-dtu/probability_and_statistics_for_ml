# Bayes’ theorem
The Classic "Aha!" Example: The Medical Test
This is the only example you ever need to remember.

The Disease: Only 1% of the population has a rare disease.
The Test: A doctor gives you a test that is 99% accurate.
The Result: You test positive.
If you ask a normal person on the street: "What is the chance I actually have the disease?", they will say 99%.

Bayes' Theorem proves them completely wrong. The real answer is only 50%!

Why? Because the disease is so incredibly rare (1% Prior), that in a city of 10,000 people, 100 actually have it, but 100 healthy people will get a "False Positive". Since there are 100 real positives and 100 false positives, a positive test means it's a 50/50 coin toss!

---

### Real World Example:
Let's say you are a bank, and you are trying to write a Machine Learning algorithm to detect Credit Card Fraud based on the transaction amount.

A transaction comes in for **$5.00**. Is it Fraud or Normal?
The algorithm calculates two heights:
1.  **Height of the "Normal" PDF at $5:** `0.80`
2.  **Height of the "Fraud" PDF at $5:** `0.02`

The algorithm doesn't care what `0.80` means. It doesn't care if it's a probability or not. It just looks at the two numbers and says: *"0.80 is way taller than 0.02, therefore I am going to classify this transaction as Normal."*

---

This example highlights one of the most important ideas in probabilistic machine learning: **you often don't need actual probabilities to make a decision.** You only need to know which class makes the observation more likely.

Let's unpack it.


### Step 1. We have two possible worlds

Suppose we're trying to classify a transaction as either:

* **Normal**
* **Fraud**

From historical data, we've fit two normal distributions.

For example:

**Normal transactions**

* Mean = $50
* Standard deviation = $30

**Fraud transactions**

* Mean = $500
* Standard deviation = $200

Each distribution has its own PDF.

---

### Step 2. A new transaction arrives

Suppose someone spends

[
x = $5.
]

Now evaluate each PDF at (x=5).

Maybe we get

| Distribution | PDF at $5 |
| ------------ | --------- |
| Normal       | 0.012     |
| Fraud        | 0.00009   |

The exact numbers don't matter.

The important fact is

[
0.012 > 0.00009.
]

---

### Step 3. What does this comparison mean?

The PDF answers the question

> "If transactions really came from this distribution, how typical is observing $5?"

A higher PDF means

> "This value fits this distribution better."

So

* $5 is very common for normal customers.
* $5 is extremely unusual for fraudsters.

Therefore the classifier predicts

> **Normal.**

---

## Why don't we care that these aren't probabilities?

Imagine two mountains.

```
Normal PDF

        /\
      /    \
    /        \
___/__________\____

             x=$5
```

```
Fraud PDF

            /\
          /    \
        /        \
_______/__________\____

x=$5
```

At $5:

* the Normal mountain is tall
* the Fraud mountain is almost flat

The classifier simply asks:

> Which mountain is taller where the point landed?

It doesn't matter that the heights aren't probabilities.

---

## A more realistic example

Suppose

```text
Normal PDF at $5 = 0.015
Fraud PDF at $5 = 0.00003
```

The ratio is

[
\frac{0.015}{0.00003}=500.
]

That means

> observing $5 is about **500 times more likely under the Normal model than under the Fraud model**.

So predicting "Normal" is very reasonable.

---

## But what if the transaction is $600?

Now suppose

```text
Normal PDF at $600 = 0.0000002
Fraud PDF at $600 = 0.0015
```

Now the Fraud density is much higher.

So the classifier predicts

> Fraud.

Again, it never says

> "There is a 0.15% probability of fraud."

It simply says

> "This observation fits the Fraud distribution much better."

---

## Where does Bayes' theorem come in?

A real classifier usually doesn't compare only the PDF values.

Instead it computes

[
P(\text{Normal}),f_{\text{Normal}}(x)
]

and

[
P(\text{Fraud}),f_{\text{Fraud}}(x),
]

where (P(\text{Normal})) and (P(\text{Fraud})) are the **prior probabilities** of each class.

For example, if only **1 in 10,000** transactions is fraudulent:

```text
Prior(Normal) = 0.9999
Prior(Fraud)  = 0.0001
```

Even if a transaction's amount is somewhat more typical of fraud, the fact that fraud is so rare may still make "Normal" the more likely class overall. This is why many practical classifiers multiply the PDF value (the **likelihood**) by the prior probability before comparing the results.

So the PDF is not producing a probability of fraud. It is producing a **likelihood**: a measure of how well the observed amount matches each model. The classifier compares those likelihoods, adjusts for how common each class is, and chooses whichever explanation makes the observed data most plausible.

--- 
