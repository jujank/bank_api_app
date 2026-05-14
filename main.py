#this file is the routes for the API

#from models import customer,account
#from repos import customer_repo,account_repo
from fastapi import FastAPI
from services.service import CustomerService

app = FastAPI()

#Initial path
@app.get("/")
def helloPage():
    return "Welcome to Bank App"

#Customers Path
@app.get("/customers")
def getAllCustomers():
    return CustomerService.getAllCustomers()

@app.get("/customers/{id}")
def getCustomerByID(id: int):
    return CustomerService.getCustomerByID(id)


#Accounts path
@app.get("/accounts")
def getAllAccounts():
    return CustomerService.getAllAccounts()

@app.get("/accounts/{id}")
def getAccountsByCustomerId(id: int):
    return CustomerService.getAccountsByCustomerId(id)

#Premium account path
@app.get("/premium")
def getPremiumAccount():
    return CustomerService.getPremiumAccount()

