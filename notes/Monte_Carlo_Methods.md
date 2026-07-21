**Monte Carlo methods** are a family of computational techniques that use **random sampling** to estimate quantities that are difficult to calculate exactly.

The basic idea is surprisingly simple:

> **If you can't solve a problem analytically, simulate it many times and use the results to estimate the answer.**

Humans, naturally, invented a way to make randomness do the math.

### Where Monte Carlo methods are used

* **Finance:** pricing options and estimating risk
* **Physics:** particle systems and statistical mechanics
* **Engineering:** reliability and failure analysis
* **Machine learning:** probabilistic inference
* **Computer graphics:** realistic lighting and rendering
* **Optimization:** searching large or complicated solution spaces
* **Operations research:** simulating queues, logistics, and supply chains

### The general pattern

```text
1. Define the problem
2. Generate random samples
3. Simulate the system for each sample
4. Collect the results
5. Average or analyze the results
6. Repeat with more samples for greater accuracy
```

A key property is the **law of large numbers**: as the number of independent samples increases, the estimate generally converges toward the true value.

The catch is that convergence is often **slow**. In many basic Monte Carlo methods, the error decreases roughly as:

$$
O\left(\frac{1}{\sqrt{N}}\right)
$$

where (N) is the number of samples. So getting **100× less error** may require around **10,000× more samples**. Computers are fast, but apparently even they cannot negotiate with statistics.

**In one sentence:** Monte Carlo methods trade exact calculation for repeated random simulation, making otherwise difficult problems tractable.

---

The mountain range was a complicated probability space. We generated random "samples" (taking random steps), simulated the system (accepting/rejecting based on the height ratio), and then averaged the results (the histogram of footsteps) to map the invisible mountain.

The **Law of Large Numbers** is also perfectly demonstrated in those notebooks. If you change `total_steps = 100` in the Drunk Explorer notebook, the graph looks like garbage. But when we used `total_steps = 10,000`, it magically converged on the exact shape of the mountain!