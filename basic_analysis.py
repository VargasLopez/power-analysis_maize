import statsmodels.stats.power as smp

# Define parameters
effect_size = 0.5  # Medium effect size
alpha = 0.05       # Significance level
power = 0.8        # Desired power
ratio = 1          # Equal group sizes

# Perform the power analysis
analysis = smp.TTestIndPower()
sample_size = analysis.solve_power(effect_size=effect_size, alpha=alpha, power=power, ratio=ratio)

# Print the required sample size per group
print(f"Required sample size per group: {int(sample_size)}")

