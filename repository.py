
class CallRecordRepository:

    async def save(self, call_data: dict):
        print("Saving call record:", call_data)

    async def get_recent(self, phone: str, limit: int = 5):
        print(f"Fetching last {limit} calls for", phone)
