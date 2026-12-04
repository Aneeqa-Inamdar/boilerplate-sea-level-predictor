
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read the data
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Calculate line of best fit using all data
    slope, intercept, r_value, p_value, std_err = linregress(
        df['Year'], df['CSIRO Adjusted Sea Level']
    )

    years = pd.Series(range(1880, 2051))

    plt.plot(years, slope * years + intercept, 'r')

    # Calculate line of best fit from year 2000 onwards
    recent_df = df[df['Year'] >= 2000]

    slope_recent, intercept_recent, r_value, p_value, std_err = linregress(
        recent_df['Year'], recent_df['CSIRO Adjusted Sea Level']
    )

    recent_years = pd.Series(range(2000, 2051))

    plt.plot(recent_years, slope_recent * recent_years + intercept_recent, 'g')

    # Set labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    # Save plot and return figure
    plt.savefig('sea_level_plot.png')
    return plt.gca()
