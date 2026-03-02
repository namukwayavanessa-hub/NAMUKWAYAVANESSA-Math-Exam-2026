import numpy as np                     #imported to manipluate data
import matplotlib.pyplot as plt        #imported for the plots
#Poison distribution calculates likehood of and independent event.
# Set parameters
lambda_value = 5   # average customers per day (mean)
sample_size = 1000  #random samples
#question2(a)
# Generate samples from  poisson distribution
samples = np.random.poisson(lam=lambda_value, size=sample_size)
print("The random samples are" ,samples)

 #question2(b)
#mean and variance
sample_mean = np.mean(samples)
sample_variance = np.var(samples)
print(f"The Sample mean is {sample_mean:.4f}")
print(f"The Sample variance is {sample_variance:.4f}")


# #question2(c)
# # Generate samples
samples = np.random.poisson(lam=lambda_value, size=sample_size)
# Plot histogram
plt.hist(samples, bins=range(min(samples), max(samples)+2), 
         density=True, alpha=0.7, color='pink', edgecolor='black')
plt.title("Histogram of samples visualizing Poisson Distribution (λ = 5)")
plt.xlabel("Samples")
plt.ylabel("Probability")
plt.grid(axis='y', alpha=0.3)
plt.show()