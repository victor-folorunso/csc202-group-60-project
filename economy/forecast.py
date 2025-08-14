
import statistics

class EconomicForecaster:
    @staticmethod
    def forecast(data_list):
        if not data_list or len(data_list) < 2:
            raise ValueError("Insufficient data to forecast.")
        values = [d['value'] for d in data_list]
        years = list(range(len(values)))
        slope, intercept = statistics.linear_regression(years, values)
        next_year = len(values)
        return slope * next_year + intercept
