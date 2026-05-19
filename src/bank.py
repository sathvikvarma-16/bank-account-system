from src.file_handler import load_accounts, save_accounts
from src.logger import get_logger
logger = get_logger()

def create_account():
    accounts = load_accounts()
    name = input("enter the name of the account holder : ")
    account_number = input("enter the account number : ")
    
    # Check if account number already exists
    for account in accounts:
        if account['account_number'] == account_number:
            print(f"Error: Account number {account_number} already exists!")
            logger.warning(f"Attempted to create duplicate account number {account_number}")
            return
    
    balance = float(input("enter the initial balance for the account : "))
    new_account = {
        "name": name,
        "account_number": account_number,
        "balance": balance
    }
    accounts.append(new_account)
    save_accounts(accounts)
    print("account created successfully!")
    logger.info(f"Created new account with account number {account_number}")


def view_accounts():
    accounts = load_accounts()
    if not accounts:
        print("no accounts found!")
        logger.info("Viewed accounts - no accounts found")
        return
    else:
        print("list of all accounts : ")
        for index, account in enumerate(accounts, start=1):
            print(f"\nAccount {index}")
            print(f"account holder name : {account['name']}, account number : {account['account_number']}, balance : {account['balance']}")
        logger.info("Viewed all accounts")


def deposit_money():
    accounts = load_accounts()
    id = input("enter the account number to deposit money : ")
    amount = float(input("enter the amount to deposit in your account : "))
    found = False
    for account in accounts:
        if account['account_number'] == id:
            account['balance'] += amount
            save_accounts(accounts)
            found = True
            print(f"Deposited {amount} to account number {id} successfully!")
            logger.info(f"Deposited {amount} to account number {id}")
            break
    if not found:
        print(f"account can't find with the given account number : {id}")
        logger.warning(f"Failed to deposit money to account number {id} - account not found")


def withdraw_money():
    accounts = load_accounts()
    id = input("enter the account number to withdraw money : ")
    amount = float(input("enter the money to withdraw from your account : "))
    found = False
    for account in accounts:
        if account['account_number'] == id:
            found = True
            if account['balance'] >= amount:
                account['balance'] -= amount
                save_accounts(accounts)
                print("money withdrawn successfully!")
                logger.info(f"withdrawn money : {amount} from account number {id}")
            else:
                print("insufficient balance in your account!")
                logger.warning(f"Failed to withdraw money from account number {id} - insufficient balance")
            break

    if not found:
        print(f"account can't find with the given account number : {id}")
        logger.warning(f"Failed to withdraw money from account number {id} - account not found")



def check_balance():
    accounts = load_accounts()
    id = input("enter the account number to check the balance : ")
    found = False
    for account in accounts:
        if account['account_number'] == id:
            print("the balance in your account is : ", account['balance'])
            found = True
            logger.info(f"Checked balance for account number {id}")
            found = True
            break
    if not found:    
        print(f"account can't find with the given account number : {id}")
        logger.warning(f"Failed to check balance for account number {id} - account not found")


def delete_account():
    accounts = load_accounts()
    id = input("enter the account number to delete the account : ")
    found = False
    updated_accounts = []
    for account in accounts:
        if account['account_number'] != id:
            updated_accounts.append(account)
        else:
            found = True
            logger.info(f"Deleted account number {id}")
    if found:
        save_accounts(updated_accounts)
        print("account deleted successfully!")
    else:
        print(f"account can't find with the given account number : {id}")
        logger.warning(f"Failed to delete account number {id} - account not found")
    

