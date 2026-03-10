class FinOpsStrategy:
    @staticmethod
    def get_best_route(prices: dict) -> str:
        # Simple logic for now: return the key of the lower price
        aws_price = prices.get("aws_us_east_1", 999)
        azure_price = prices.get("azure_west_us", 999)

        if aws_price <= azure_price:
            return "aws"
        return "azure"