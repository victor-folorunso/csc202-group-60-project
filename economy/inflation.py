
class InflationCalculator:
    @staticmethod
    def calculate_inflation(price_then, price_now):
        return ((price_now - price_then) / price_then) * 100

    @staticmethod
    def calculate_purchasing_power(amount, inflation_rate, years):
        return amount / ((1 + inflation_rate / 100) ** years)
