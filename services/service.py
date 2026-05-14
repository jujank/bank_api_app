'''
getAllCustomers
getCustomerByID(id)
getAllAccounts
getAccountsByCustomerId(int customerId)
getPremiumAccount: returns all account with balance > 10,000
'''
#this file talks to the repo and sends info to controllers

import repos.customer_repo as customer_repo
import repos.account_repo as account_repo


class CustomerService:
    def getCustomerByID(id: int):
        for customer in customer_repo.customers_list:
            if id == customer.id:
                return customer
        return "Not found"

    def getAccountsByCustomerId(customer_id: int):
        for customer in customer_repo.customers_list:
            if customer_id == customer.id:
                return customer.accounts
        return "Not found"
            
    def getPremiumAccount():
        premium_accounts = []
        for customer in customer_repo.customers_list:
            for account in customer.accounts:
                if account.balance > 10000:
                    premium_accounts.append(account)
        return premium_accounts

    def getAllAccounts():
        return account_repo.getAllAccounts()

    def getAllCustomers():
        return customer_repo.customers_list