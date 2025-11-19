Part (a): Handling Missing Values

First, I checked all columns to find missing values.
Mileage, Engine, Power, Seats, and New_Price had missing values.

Before imputing, I removed the units (kmpl, CC, bhp, lakh) and kept only the numeric part.
Then I replaced missing numeric values using the median, because the median is more stable when the data has extreme values.
For New_Price, I used the median as well since it had many missing values.

After imputing, there were no missing values left.

-------------------------------------------------------------------------------------

Part (b): Removing Units

The dataset had units inside the values (example: “19.6 kmpl”, “1248 CC”, “75 bhp”).
I removed all units and converted these columns into pure numeric values.
This allowed me to do calculations correctly.

-------------------------------------------------------------------------------------

Part (c): One-hot Encoding

The dataset had two categorical variables: Fuel_Type and Transmission.
I converted them into numerical dummy variables using one-hot encoding.
This helps machine learning models understand the categories.

-------------------------------------------------------------------------------------

Part (d): Creating a New Feature

I created a new feature called Age.
I calculated Age by subtracting the car’s Year from 2025.
This new variable is useful because the age of a car strongly affects its price.

-------------------------------------------------------------------------------------

Part (e): Data Operations (select, filter, rename, mutate, arrange, summarize)

Select: I selected a few columns like Name, Location, Year, Age, and Price to view basic information.

Filter: I filtered cars with price above 10 lakh.

Rename: I renamed Kilometers_Driven to KM_Driven to make it shorter.

Mutate: I created KM_per_Year by dividing kilometers driven by the age of the car.

Arrange: I sorted the cars by price from highest to lowest.

Summarize + Group By: I grouped cars by Owner_Type and calculated the mean price for each group.

These operations helped me explore and understand the dataset better.

-----------------------------------------Part 2.2--------------------------------------------

Part (a):
I set a seed to make my results reproducible. Then I selected a random sample of 25 observations from the diabetes dataset.

The mean glucose level in my sample was 116.64, while the population mean glucose was 120.89. The maximum glucose value in the sample was 183, but the population maximum was 199.

I created two bar charts to compare the sample and population values. The charts show that the sample values are a little smaller than the population values, because the sample is small and may not fully represent the whole population.

-------------------------------------------------------------------------------------

Part (b):
I calculated the 98th percentile of BMI for the sample of 25 patients and the full population.

The sample 98th percentile BMI is 40.25, but the population 98th percentile BMI is 47.53.

I used a bar chart to compare these two values. The chart shows that the population value is higher. This makes sense because the population has more people, so it is more likely to include patients with very high BMI values.

-------------------------------------------------------------------------------------

Part (c):
I used bootstrap sampling to create 500 samples from the population. Each sample had 150 observations and was taken with replacement. For each bootstrap sample, I calculated the mean, standard deviation, and the 98th percentile of BloodPressure.

Then I found the average of these 500 bootstrap statistics and compared them with the population statistics.

The bootstrap mean (69.18) was very close to the population mean (69.10). The bootstrap standard deviation (19.07) was also close to the population standard deviation (19.36). The bootstrap 98th percentile (97.90) was slightly lower than the population percentile (99.32), but still very similar.

I used bar charts to compare these results. The charts show that the bootstrap values are close to the population values. This means that bootstrap is working well and can estimate the population statistics even when we take smaller samples.

-------------------------------------------------------------------------------------

