import pandas as pd

def demographic_data_analyzer():
    # Column headers
    column_names = [
        "age", "workclass", "fnlwgt", "education", "education-num",
        "marital-status", "occupation", "relationship", "race", "sex",
        "capital-gain", "capital-loss", "hours-per-week", "native-country", "income"
    ]

    # Load dataset
    df = pd.read_csv("adult.data.csv", names=column_names, sep=",", skipinitialspace=True)

    # 1. Race count
    race_count = df['race'].value_counts()

    # 2. Average age of men
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. % with Bachelors
    percentage_bachelors = round((df['education'].value_counts(normalize=True)['Bachelors'] * 100), 1)

    # 4. Advanced education filter
    higher_education = df[df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
    lower_education = df[~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]

    # 5. % >50K with advanced ed
    higher_education_rich = round((higher_education[higher_education['income'] == '>50K'].shape[0] /
                                   higher_education.shape[0]) * 100, 1)

    # 6. % >50K without advanced ed
    lower_education_rich = round((lower_education[lower_education['income'] == '>50K'].shape[0] /
                                  lower_education.shape[0]) * 100, 1)

    # 7. Min hours per week
    min_work_hours = df['hours-per-week'].min()

    # 8. % of min-hour workers making >50K
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round((num_min_workers[num_min_workers['income'] == '>50K'].shape[0] /
                             num_min_workers.shape[0]) * 100, 1)

    # 9. Country with highest % of >50K
    country_earning = df[df['income'] == '>50K']['native-country'].value_counts()
    country_total = df['native-country'].value_counts()
    highest_earning_country_percentage = round((country_earning / country_total * 100).max(), 1)
    highest_earning_country = (country_earning / country_total * 100).idxmax()

    # 10. Most popular occupation for >50K in India
    top_IN_occupation = df[(df['native-country'] == 'India') & (df['income'] == '>50K')]['occupation'].mode()[0]

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }


if __name__ == "__main__":
    results = demographic_data_analyzer()
    for key, value in results.items():
        print(f"{key}: {value}\n")
