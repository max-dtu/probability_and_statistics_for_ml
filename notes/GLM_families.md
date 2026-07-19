# GLM families

The most commonly used GLM families in `statsmodels` and the famous algorithms they correspond to! 

By simply changing the `family=` argument, you completely change the type of regression the model performs:

## 1. `sm.families.Gaussian()` -> Standard Linear Regression (OLS)
*   **What it predicts:** Regular, continuous numbers that can technically be negative or positive (e.g., Temperature, House Price, Height).
*   **How it works:** It draws a straight line through the data.

## 2. `sm.families.Binomial()` -> Logistic Regression
*   **What it predicts:** Binary outcomes (Yes/No, 1/0, Sick/Healthy). 
*   **How it works:** It predicts the *probability* of an event happening. It bends the straight line into an 'S' shape (a sigmoid curve) so the prediction is always locked perfectly between 0% and 100%.

## 3. `sm.families.Poisson()` -> Poisson Regression
*   **What it predicts:** Count data (Whole numbers: 0, 1, 2, 3...). Used for things like "Number of website visitors per hour" or "Number of car crashes on a street".
*   **How it works:** It bends the line into an exponential curve so that it can **never predict a negative number** (since you can't have -5 car crashes). 

## 4. `sm.families.NegativeBinomial()` -> Negative Binomial Regression
*   **What it predicts:** Count data (just like Poisson), but it is used when the data has "overdispersion" (meaning there are wild, extreme spikes in the counts that Poisson can't handle well).
*   **How it works:** It is essentially an upgraded, more flexible version of Poisson Regression.

## 5. `sm.families.Gamma()` -> Gamma Regression
*   **What it predicts:** Strictly positive, continuous numbers that are heavily skewed. Often used for "Time until an event happens" (Wait times in a hospital) or "Insurance Claim Amounts" (most claims are small, but a few are massively expensive).
*   **How it works:** It expects the data to be positive (no negative wait times) and shapes itself to handle those extreme long tails in the data.
