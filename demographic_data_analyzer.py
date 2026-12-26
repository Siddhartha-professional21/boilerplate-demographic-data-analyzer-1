
import pandas as pd


def calculate_demographic_data(print_data=True):

    # Read data from file
    columns = [
        'age', 'workclass', 'fnlwgt', 'education',
        'education-num', 'marital-status', 'occupation',
        'relationship', 'race', 'sex', 'capital-gain',
        'capital-loss', 'hours-per-week', 'native-country',
        'salary'
    ]

    df = pd.read_csv(
        'adult.data.csv',
        header=0,
        names=columns,
        skipinitialspace=True
    )

    # Convert numeric columns to numbers
    df['age'] = pd.to_numeric(df['age'], errors='coerce')
    df['hours-per-week'] = pd.to_numeric(
        df['hours-per-week'], errors='coerce'
    )

    # 1. Count people of each race
    race_count = df['race'].value_counts()

    # 2. Average age of men
    average_age_men = round(
        df[df['sex'] == 'Male']['age'].mean(), 1
    )

    # 3. Percentage of people with Bachelor's degree
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').mean() * 100, 1
    )

    # 4. People with advanced education
    higher_education = df[
        df['education'].isin(
            ['Bachelors', 'Masters', 'Doctorate']
        )
    ]

    # 5. People without advanced education
    lower_education = df[
        ~df['education'].isin(
            ['Bachelors', 'Masters', 'Doctorate']
        )
    ]

    # 6. Percentage with higher education earning >50K
    higher_education_rich = round(
        (higher_education['salary'] == '>50K').mean() * 100, 1
    )

    # 7. Percentage without higher education earning >50K
    lower_education_rich = round(
        (lower_education['salary'] == '>50K').mean() * 100, 1
    )

    # 8. Minimum hours worked per week
    min_work_hours = df['hours-per-week'].min()

    # 9. People working minimum hours
    num_min_workers = df[
        df['hours-per-week'] == min_work_hours
    ]

    # 10. Percentage of minimum-hour workers earning >50K
    rich_percentage = round(
        (num_min_workers['salary'] == '>50K').mean() * 100, 1
    )

    # 11. Country with highest percentage earning >50K
    country_earning = df[df['salary'] == '>50K'][
        'native-country'
    ].value_counts()

    country_total = df['native-country'].value_counts()

    country_percentage = (
        country_earning / country_total * 100
    )

    highest_earning_country = country_percentage.idxmax()

    highest_earning_country_percentage = round(
        country_percentage.max(), 1
    )

    # 12. Most popular occupation in India earning >50K
    top_IN_occupation = df[
        (df['native-country'] == 'India') &
        (df['salary'] == '>50K')
    ]['occupation'].value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
            highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
