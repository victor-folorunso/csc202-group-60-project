
class GDPIndicator:
    @staticmethod
    def is_recession(gdp_data):
        gdp_data = sorted(gdp_data, key=lambda x: x['year'])
        count = 0
        for i in range(1, len(gdp_data)):
            if gdp_data[i]['value'] < gdp_data[i - 1]['value']:
                count += 1
                if count >= 2:
                    return True
            else:
                count = 0
        return False
