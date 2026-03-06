
import asyncio, random, time
from dataclasses import dataclass

@dataclass
class CustomerContext:
    crm_data: dict
    billing_data: dict
    tickets: list
    data_complete: bool
    fetch_time_ms: float

async def fetch_crm(phone):
    await asyncio.sleep(random.uniform(0.2,0.4))
    return {"name":"John","phone":phone}

async def fetch_billing(phone):
    await asyncio.sleep(random.uniform(0.15,0.35))
    if random.random() < 0.1:
        raise TimeoutError("Billing API timeout")
    return {"balance":20}

async def fetch_tickets(phone):
    await asyncio.sleep(random.uniform(0.1,0.3))
    return [{"id":1,"issue":"network"}]

async def fetch_parallel(phone):
    start=time.time()
    results = await asyncio.gather(
        fetch_crm(phone),
        fetch_billing(phone),
        fetch_tickets(phone),
        return_exceptions=True
    )
    end=time.time()

    crm,billing,tickets=results
    return CustomerContext(crm,billing,tickets,True,(end-start)*1000)

if __name__=="__main__":
    ctx=asyncio.run(fetch_parallel("9999999999"))
    print(ctx)
