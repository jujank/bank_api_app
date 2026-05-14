#Customer: id, name, List<Account>

from models.account import Account
from typing import List
from pydantic import BaseModel


class Customer(BaseModel): 
    id: int
    name: str
    accounts: List[Account]




