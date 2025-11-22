# Analysis and normality testing of quantitative variables.

We will test the statistical normality for three quantitative variables from `SERVICE_ORDER_BASE`. These variables were chosen because they are numeric and relevant to cost/volume analysis.

Chosen variables:

- `GRAND TOTAL` (monetary value — continuous)
- `UNIT VALUE` (monetary value per unit — continuous)
- `PRODUCT QUANTITY` (count of products — discrete)

For each variable the hypotheses are:

- **GRAND TOTAL**

  - H0: GRAND TOTAL follows a Normal distribution.
  - H1: GRAND TOTAL does not follow a Normal distribution.

- **UNIT VALUE**

  - H0: UNIT VALUE follows a Normal distribution.
  - H1: UNIT VALUE does not follow a Normal distribution.

- **PRODUCT QUANTITY**
  - H0: PRODUCT QUANTITY follows a Normal distribution.
  - H1: PRODUCT QUANTITY does not follow a Normal distribution.

At this stage of the work, our goal is to check the quantitative variables and whether they show normal distribution, which is important for deciding whether parametric statistical techniques can be applied.

Hypothesis testing is an essential part of exploratory analysis, as it allows us to test initial assumptions, guide future investigations, and structure statistical or machine learning analyses.

This is important because:

It directs data exploration to more relevant points;
It helps validate or refute assumptions that may impact decisions;
It facilitates clear communication of results to evaluators and stakeholders.
At the end of this section, we will have three well-formulated hypothesis tests that will serve as a basis for deeper investigations into the dataset.

The Jarque–Bera normality test was applied to three quantitative variables in the dataset: UNIT VALUE, GRAND TOTAL, and PRODUCT QUANTITY. The results showed that, in all cases, the test statistic was much higher than the critical reference value (χ² with 2 df = 5.991), leading to the rejection of the null hypothesis of normality.

The significance level adopted in this study was α = 0.05 (5%), a conventional threshold in statistical analysis. This value represents the maximum acceptable probability of committing a Type I error, that is, rejecting the null hypothesis (H₀) of normality when the variable is actually normally distributed.

The p-value indicates the probability of obtaining a test statistic as extreme as the observed one, assuming that the null hypothesis is true. The decision rule is therefore:

If p-value ≤ 0.05 → reject H₀ → the variable does not follow a normal distribution.

If p-value > 0.05 → fail to reject H₀ → there is not enough evidence to discard normality.

In the Jarque–Bera test, the p-value is derived from the test statistic compared to the chi-square distribution (χ²). In this case, all JB statistics were far greater than the critical value χ²(2 df; 5%) = 5.991, which corresponds to p-values practically equal to zero (p ≪ 0.05). Therefore, the null hypothesis of normality was rejected for all analyzed variables.

```
import pandas as pd
from scipy.stats import jarque_bera

df = pd.read_excel("/SERVICE_ORDER_BASE.xlsx")
```

```
variables = ["GRAND TOTAL", "UNIT VALUE", "PRODUCT QUANTITY"]
lines = []

for var in variables:
    col = df[var].astype(str)
    col = col.str.replace(r"[^\d.,-]", "", regex=True)
    col = col.str.replace(",", ".", regex=False)
    s = pd.to_numeric(col, errors="coerce").dropna()

for var in variables:
    s = pd.to_numeric(df[var], errors="coerce").dropna()
    jb_stat, p_val = jarque_bera(s)
    lines.append({
        "Variable": var,
        "n": s.size,
        "Skewness": round(s.skew(), 3),
        "Kurtosis (excess)": round(s.kurt(), 3),
        "JB Statistic": round(jb_stat, 3),
        "p-value": f"{p_val:.3e}",
        "Decision (α=0.05)": "Reject H0 (not normal)" if p_val <= 0.05 else "Fail to reject H0 (normal)"
    })

results_table = pd.DataFrame(lines)
print(results_table)
```

_Result:_

![result](result.png)

## Table with the three variables analyzed

| Variable         | JB Statistic          | p-value | Decision (α = 0.05)    | Histogram Evidence            |
| ---------------- | --------------------- | ------- | ---------------------- | ----------------------------- |
| GRAND TOTAL      | 15,027,036,654.912    | 0.00000 | Reject H₀ → Not Normal | Strong tail on the right      |
| UNIT VALUE       | 17,294,320,449.880    | 0.00000 | Reject H₀ → Not Normal | Moderate asymmetry            |
| PRODUCT QUANTITY | 1,121,034,818,520.729 | 0.00000 | Reject H₀ → Not Normal | Low concentration + long tail |

The results of the Jarque–Bera test for the three variables analyzed (GRAND TOTAL, UNIT VALUE, and PRODUCT QUANTITY) indicate that, in all cases, the statistic's values ​​were significantly higher than the critical value of the chi-square distribution with 2 degrees of freedom (χ² = 5.991 for α = 0.05).

Furthermore, the p-values ​​were practically zero (p ≪ 0.05), leading to the rejection of the null hypothesis (H₀) of normality for all variables.

```
import matplotlib.pyplot as plt

for var in variaveis:
    data = pd.to_numeric(df[var], errors="coerce").dropna()
    plt.figure(figsize=(8,4))
    plt.hist(data, bins=50, edgecolor="black")
    plt.title(f"Histogram of {var}")
    plt.xlabel(var)
    plt.ylabel("Frequency")
    plt.show()
```

The variable UNIT VALUE presented values close to symmetry, but still appeared slightly flattened, failing to meet the normality criterion. On the other hand, the variables GRAND TOTAL and PRODUCT QUANTITY exhibited extremely skewed distributions with heavy tails, showing a strong departure from normality. Therefore, it is concluded that none of the analyzed variables follow a normal distribution, making it advisable to adopt statistical techniques that do not rely on this assumption or, alternatively, apply data transformations to approximate a normal distribution.

Histograms were generated for the three variables analyzed: UNIT VALUE, GRAND TOTAL, and PRODUCT QUANTITY.

![HistogramGrandTotal](GrandTotal.png)
The histogram of GRAND TOTAL exhibits strong right skewness, with a large concentration of observations near zero and a long tail extending toward very high values. This visual evidence confirms the result of the normality test.

![HistogramMProductQuatity](ProductQuantity.png)
The histogram of PRODUCT QUANTITY is even more distorted, with most of the records clustered at very low values and a few extreme outliers pulling the distribution to the right. This also corroborates the rejection of normality.

![HistogramUnitValue](UnitValue.png)
The histogram of UNIT VALUE shows discrete values concentrated in specific years, without the continuous and symmetric bell-shaped curve expected under normality. This pattern supports the rejection of the null hypothesis of normality.

Therefore, the visual analysis of the histograms is consistent with the Jarque–Bera test results, reinforcing the decision to reject the null hypothesis of normality for all variables.

```
for var in variaveis:
    data = pd.to_numeric(df[var], errors="coerce").dropna()
    mean_val = data.mean()
    median_val = data.median()
    print(f"{var} -> Mean: {mean_val:.2f}, Median: {median_val:.2f}")
```

![Comparison](comparison.png)

The comparison between the mean and median for each variable provides strong evidence of the skewness of the distributions, corroborating the results of the normality test.

For GRAND TOTAL, the mean (535.36) is considerably higher than the median (170.00). This discrepancy (Mean and Median) indicates a strong skewness to the right, caused by very high values ​​influencing the mean. This supports the rejection of normality.

For UNIT VALUE, the pattern repeats itself. The mean (486.41) is more than three times the median (140.00), which refutes any assumption of symmetry. This is a clear indicator of positive (right) skewness and is consistent with the result of the Jarque-Bera test.

For PRODUCT QUANTITY, the difference between the mean (3.53) and the median (1.00) is equally pronounced, confirming a distribution highly concentrated in low values ​​with some large outliers.

In all three cases, the mean being significantly greater than the median is a sign of a right-skewed distribution. Therefore, this analysis is fully consistent with the results of the normality tests and histograms, reinforcing the conclusion that none of the variables follow a normal distribution.

# Scaling (Standardization or Normalization) of quantitative variables.

Data scaling is a fundamental step in preprocessing for Machine Learning algorithms, as it places all quantitative variables on a common magnitude scale.

This ensures that variables with very large values ​​do not dominate over variables with smaller values, which is critical for distance-based algorithms such as K-NN.

For the three quantitative variables (`GRAND TOTAL`, `UNIT VALUE`, and `PRODUCT QUANTITY`), the scaling method of choice is Standardization (or Z-score).

Since the previous analysis (histograms and comparison between mean and median) revealed that all three variables are extremely asymmetric and have significant outliers (values ​​very far from the majority of the data),

- **Normalization (Min-Max Scaling):** Scales the data to a fixed range, typically [0, 1]. This method is very sensitive to outliers, as a single extremely high value would cause the vast majority of other data to be compressed into a very small range near zero, losing its relative variance.

- **Standardization:** centers the data around the mean (μ = 0) and scales it by the variance (σ = 1). Because it is not limited to a fixed range, it handles outliers better, preserving useful information in the distribution without being unduly influenced by extreme values.

The transformation applied was the **Z-score**, defined as:

$$z = \frac{x - \mu}{\sigma}$$

Where:

- \(x\) = original value of the variable
- \(\mu\) = mean of the variable
- \(\sigma\) = standard deviation of the variable
- \(z\) = standardized value (dimensionless)

The specific scaling equations for each variable with the constant values ​​substituted

- **UNIT VALUE**

\[
z\*{uv} = \frac{x - 486.40}{1099.69}
\]

- **GRAND TOTAL**

\[
z\*{gt} = \frac{x - 535.35}{1118.70}
\]

- **PRODUCT QUANTITY**

\[
z\*{pq} = \frac{x - 3.53}{113.35}
\]

This transformation produces a new variable with:

- Mean = 0
- Standard deviation = 1

Thus, values represent how many standard deviations they are above or below the mean.

To reinforce the choice of the scaling method, a visual analysis was conducted to investigate the distribution of the variables. The graphs below reveal critical characteristics of the data:

_The code below generates three graphical representations (two logarithmic scale distributions and a filtered boxplot) to analyze the dispersion and presence of outliers in the variables._
![scale](scale.png)

**Logarithmic Scale Histograms** (`GRAND TOTAL`, `PRODUCT QUANTITY`): A logarithmic scale was necessary to visualize the distribution. This demonstrates that the data exhibit immense variation, with the vast majority of values ​​concentrated in a low range and some outliers reaching values ​​orders of magnitude higher.

**Filtered Boxplot** (`UNIT VALUE`): The boxplot only became informative after removing the 5% largest values. This demonstrates that the outliers are so extreme that they impede visualization of the main body of the distribution.

This strong presence of outliers and the marked asymmetry across all variables are the reason why Standardization was chosen, as it is a more robust method to extreme values ​​than Normalization (Min-Max).

Below is the code that generated the graphs above

```
plt.style.use('default')
sns.set_palette("husl")

fig, axes = plt.subplots(1, 3, figsize=(24, 7))
fig.suptitle('Visual Analysis for Scaling Choice', fontsize=18, fontweight='bold')

ax1 = axes[0]
grand_total_clean = dt['GRAND TOTAL'].dropna()
grand_total_clean = grand_total_clean[grand_total_clean > 0]
ax1.hist(np.log10(grand_total_clean), bins=50, edgecolor='black', alpha=0.7, color='green')
ax1.set_title('Distribuição de Grand Total (Escala Log)')
ax1.set_xlabel('Log10(Grand Total)')
ax1.set_ylabel('Frequência')

ax2 = axes[1]
unit_values = dt['UNIT VALUE'].dropna()
unit_values_filtered = unit_values[(unit_values > 0) & (unit_values < unit_values.quantile(0.95))]
ax2.boxplot(
    unit_values_filtered, vert=True, patch_artist=True,
    boxprops=dict(facecolor='lightblue', alpha=0.7)
)
ax2.set_title('Distribuição de Unit Value (sem outliers > 95%)')
ax2.set_ylabel('Unit Value')
ax2.set_xticklabels([''])

ax3 = axes[2]
product_quantity_clean = dt['PRODUCT QUANTITY'].dropna()
product_quantity_clean = product_quantity_clean[product_quantity_clean > 0]
ax3.hist(np.log10(product_quantity_clean), bins=30, edgecolor='black', alpha=0.7, color='purple')
ax3.set_title('Distribuição de Product Quantity (Escala Log)')
ax3.set_xlabel('Log10(Product Quantity)')
ax3.set_ylabel('Frequência')


fig.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()
```

Within this context, the first step will provide the statistical values ​​to calculate the scale in the complete dataset.

The next block calculates the minimum, maximum, average and standard deviation values ​​of the variables, which will be used in the standardization process.

```
statisticalValues = {
  'min': dt[variables].min(),
  'max': dt[variables].max(),
  'mean': dt[variables].mean(),
  'std': dt[variables].std(ddof=0),
}
df_stats = pd.DataFrame(statisticalValues)
print(df_stats)
```

![statiscalValues](statiscalValues.png)

Rewriting the scale equation for each variable (`GRAND TOTAL`, `UNIT VALUE`, and `PRODUCT QUANTITY`), substituting the constant values ​​(mean and standard deviation). We obtained the following result

![scaleGT](scaleGT.png)
![scaleUV](scaleUV.png)
![scalePQ](scalePQ.png)

The most important observation is that standardization does not change the fundamental shape of the data distribution. In the original histograms, the three variables (GRAND TOTAL, UNIT VALUE, and PRODUCT QUANTITY) exhibit a strong right-skewing. This is characterized by a large concentration of data at low values ​​(close to zero) and a long tail extending to the right, indicating the presence of outliers or very high but infrequent values.

When observing the histograms after scaling, this same asymmetry is perfectly preserved. The "shape" of the graph does not become more symmetrical nor does it resemble a bell curve (normal distribution). This is because standardization is a linear transformation; it simply subtracts the mean and divides by the standard deviation, which shifts the center of the distribution and alters its dispersion, but does not correct the intrinsic asymmetry of the data.

The most drastic change and the main purpose of standardization are visible on the scale of the horizontal axis (x-axis).

In the original histograms, the x-axis displayed values ​​in their original units of measurement. Monetary values ​​that could reach tens of thousands or even counts of units were transformed after scaling. The x-axis, for example, was transformed to the Z-score scale. In this new scale, the distribution of each variable is recentered with a mean of 0 and rescaled to have a standard deviation of 1. Visually, this means that the "center" of the histogram is now at the value 0, and most of the data is typically concentrated between -2 and +2 (standard deviations). The extreme values ​​(outliers) that previously stretched the tail to the right now appear as points far from zero on the Z-score scale.

Visual comparison of the histograms clearly demonstrates that the standardization was successful in its purpose: to place all variables on a common and comparable scale, removing the influence of their different magnitudes and units of measurement.

However, the analysis also reinforces the conclusion of the normality tests, showing that scaling is not a technique for "normalizing" the data distribution. The original skewness remains a striking feature of the data, something that must be taken into account in any subsequent analysis or model.

_Here we apply standardization (Z-score) to the variables, transforming their values ​​to mean zero and standard deviation one, and then we generate the scaled histograms._

```
variables = ["GRAND TOTAL", "UNIT VALUE", "PRODUCT QUANTITY"]

cleaned_data = {}
scaled_data = {}

for var in variables:
        col_str = dt[var].astype(str)
        col_cleaned = col_str.str.replace(r'[^\d.]', '', regex=True)
        s = pd.to_numeric(col_cleaned, errors='coerce').dropna()
        cleaned_data[var] = s.values.reshape(-1, 1)

scaler = StandardScaler()

for var in variables:
        if cleaned_data[var].shape[0] > 0:
            scaled_data[var] = scaler.fit_transform(cleaned_data[var])
        else:
            scaled_data[var] = np.array([]).reshape(-1, 1)

plt.style.use('seaborn-v0_8-whitegrid')

for var in variables:
        if scaled_data[var].size > 0:
            plt.figure(figsize=(10, 5))
            plt.hist(scaled_data[var], bins=50, edgecolor="black", alpha=0.75, color='steelblue')

            plt.title(f"Histogram of '{var}' (Standardized)", fontsize=15, fontweight='bold')
            plt.xlabel("Standardized Value (Z-score)", fontsize=12)
            plt.ylabel("Frequency", fontsize=12)

            mean_val = scaled_data[var].mean()
            std_val = scaled_data[var].std()

            plt.axvline(mean_val, color='red', linestyle='dashed', linewidth=2, label=f'Média ≈ {mean_val:.2f}')
            plt.legend()
            plt.grid(True, which='both', linestyle='--', linewidth=0.5)
            plt.show()

            print(f"Statistics for '{var}' after standardization:")
            print(f" - New Mean: {mean_val:.4f}")
            print(f" - New Standard Deviation: {std_val:.4f}\n")
```

Finally, we'll create a table showing the three quantitative variables with the first 10 records from the original dataset and another table with the first 10 records from the scaled dataset.
![recordsTable](recordsTable.png)
Note that, after standardization (Z-score), the original values ​​of different magnitudes were transformed to a common scale, with a mean of 0 and a standard deviation of 1. This allows for fair comparison between the variables in subsequent analyses, without altering the distribution shape.

_Finally, we show the code that generates the first few rows of the original and standardized data, to compare how the values ​​were transformed to a common scale._

```

cleaned_data = {}
for var in variables:
    col_str = dt[var].astype(str)
    col_cleaned = col_str.str.replace(r"[^\d.]", "", regex=True)
    s = pd.to_numeric(col_cleaned, errors="coerce").dropna()
    cleaned_data[var] = s.reset_index(drop=True)

df_original = pd.DataFrame(cleaned_data)

scaler = StandardScaler()
scaled_array = scaler.fit_transform(df_original)

df_scaled = pd.DataFrame(scaled_array, columns=[f"{v}_scaled" for v in variables])

df_original_head = df_original.head(10)
df_scaled_head = df_scaled.head(10)

print("Table with the first 10 original records:\n")
print(df_original_head)

print("\nTable with the first 10 standardized records:\n")
print(df_scaled_head)
```
