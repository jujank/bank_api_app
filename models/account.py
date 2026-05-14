#Account: id, type(Savings, Checkings), balance

from pydantic import BaseModel
from enum import Enum

class BalanceType(Enum):
    SAVINGS = "Savings"
    CHECKINGS = "Checking"

class Account(BaseModel):
    id: int
    type: BalanceType 
    balance: float