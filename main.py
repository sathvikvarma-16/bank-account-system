from src.bank import (create_account, view_accounts, deposit_money, withdraw_money, check_balance, delete_account)
from src.file_handler import load_accounts, save_accounts
from src.utils import display_menu
from src.logger import get_logger
logger = get_logger()
def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ")
        if choice == '1':
            create_account()
        elif choice == '2':
            view_accounts()
        elif choice == '3':
            deposit_money()
        elif choice == '4':
            withdraw_money()
        elif choice == '5':
            check_balance()
        elif choice == '6':
            delete_account()
        elif choice == '7':
            print("Thank you for using the Banking System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
main()
