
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

    # Generate years from 1880 to 2050
    years = pd.Series(range(1880, 2051))

    # Plot first line of best fit
    plt.plot(years, slope * years + intercept, 'r',
             label='Best Fit Line (1880-2050)')

    # Get data from year 2000 onwards
    recent_df = df[df['Year'] >= 2000]

    # Calculate line of best fit for recent data
    slope_recent, intercept_recent, r_value, p_value, std_err = linregress(
        recent_df['Year'], recent_df['CSIRO Adjusted Sea Level']
    )

    # Generate years from 2000 to 2050
    recent_years = pd.Series(range(2000, 2051))

    # Plot second line of best fit
    plt.plot(recent_years, slope_recent * recent_years + intercept_recent,
             'g', label='Best Fit Line (2000-2050)')

    # Set labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    # Add legend
    plt.legend()

    # Save plot and return figure
    plt.savefig('sea_level_plot.png')
    return plt.gca()
