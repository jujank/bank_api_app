import pytest
from services.service import CustomerService
from repos.customer_repo import customers_list
from repos.account_repo import getAllAccounts
from models.account import Account

#---------SERVICE TESTS----------
def test_get_customer_by_id():
    customer = CustomerService.getCustomerByID(1)
    assert customer.id == 1 

def test_get_all_customers():
    customer = CustomerService.getAllCustomers()
    assert customer == customers_list

def test_get_all_accounts():
    accounts = CustomerService.getAllAccounts()
    assert accounts == getAllAccounts()

def test_get_accounts_by_id():
    accounts = CustomerService.getAccountsByCustomerId(1)
    assert accounts == [
        Account(
            id=101,
            type="Savings",
            balance=16000
        ),
        Account(
            id=102,
            type="Checkings",
            balance=15000
        )]