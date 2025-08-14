def calculate_z_score(x, mean, std_dev):
    if std_dev == 0:
        return "Standard deviation cannot be zero."
    return (x - mean) / std_dev

print("                      Z-Score Calculator                    ")
print("------------------------------------------------------------")

x = float(input("\nEnter the data point (x): "))
mean = float(input("Enter the mean (μ): "))
std_dev = float(input("Enter the standard deviation (σ): "))

z = calculate_z_score(x, mean, std_dev)
print("\nZ-Score is:", z)
