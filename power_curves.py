import numpy as np
import matplotlib.pyplot as plt
import statsmodels.stats.power as smp

# Define parameters
effect_sizes = [0.2, 0.3, 0.4, 0.5]  # Specific effect sizes of interest
sample_sizes = np.arange(50, 700, 50)  # Sample sizes from 50 to 450

# Significance levels
alpha_levels = [0.05, 0.01]

# Create a plot
plt.figure(figsize=(10, 6))

# Loop over significance levels and effect sizes
for alpha in alpha_levels:
    for es in effect_sizes:
        powers = []
        for n in sample_sizes:
            power_analysis = smp.TTestIndPower()
            power = power_analysis.power(effect_size=es, nobs1=n, alpha=alpha, ratio=1.0)
            powers.append(power)

        # Plot the power curve
        plt.plot(sample_sizes, powers, label=f'Effect size: {es}, alpha: {alpha}')

# Add labels and legend
plt.xlabel('Sample Size')
plt.ylabel('Power')
plt.title('Power Curves for Varying Effect Sizes and Significance Levels')
plt.legend(loc='lower right', fontsize='small')
plt.grid(True)
plt.show()



