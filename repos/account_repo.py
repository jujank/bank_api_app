#functions to get/set
import repos.customer_repo as customer_repo


def getAllAccounts():
    accounts_list = []
    for customer in customer_repo.customers_list:
        accounts_list.extend(customer.accounts)
    return accounts_list