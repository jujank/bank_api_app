#this file is a fake database

from models.customer import Customer
from models.account import Account, BalanceType

#customers are stored as a list of objects

customers_list =  [
    Customer(
        id=1, 
        name="Julia",
        accounts=[
        Account(
            id=101,
            type=BalanceType.SAVINGS,
            balance=16000
        ),
        Account(
            id=102,
            type=BalanceType.CHECKINGS,
            balance=15000
        )]
    ),
    Customer(
        id=2, 
        name="Ray",
        accounts=[
        Account(
            id=201,
            type=BalanceType.SAVINGS,
            balance=20000
        ),
        Account(
            id=202,
            type=BalanceType.CHECKINGS,
            balance=1000
        )]
    ),
    Customer(
        id=3, 
        name="Ana",
        accounts=[
        Account(
            id=301,
            type=BalanceType.SAVINGS,
            balance=30000
        ),
        Account(
            id=302,
            type=BalanceType.CHECKINGS,
            balance=1500
        )]
    ),
    Customer(
        id=4, 
        name="Fabi",
        accounts=[
        Account(
            id=401,
            type=BalanceType.SAVINGS,
            balance=50000
        ),
        Account(
            id=402,
            type=BalanceType.CHECKINGS,
            balance=300
        )]
    )
]
def getAllCustomers():
    return customers_list

