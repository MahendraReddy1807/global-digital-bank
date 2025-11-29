#!/usr/bin/env python3
"""
Global Digital Bank (GDB) - Complete Banking System with 30 Features
© 2025 Talenciaglobal

A comprehensive digital banking platform with all base and extended features.
"""

import csv
import os
import json
from datetime import datetime, date
from typing import List, Optional, Dict
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px


class Account:
    """Account class representing a bank account with all necessary attributes."""
    
    _next_account_number = 1001  # Starting account number
    
    def __init__(self, name: str, age: int, account_type: str, initial_deposit: float, pin: Optional[int] = None):
        """Initialize a new account."""
        self.account_number = Account._next_account_number
        Account._next_account_number += 1
        self.name = name
        self.age = age
        self.balance = initial_deposit
        self.account_type = account_type
        self.status = "Active"
        self.pin = pin
    
    def __str__(self):
        """String representation of the account."""
        return f"Account {self.account_number}: {self.name} ({self.account_type}) - Balance: ₹{self.balance:.2f} [{self.status}]"


class BankingSystem:
    """Main banking system class handling all 30 features."""
    
    def __init__(self):
        """Initialize the banking system."""
        self.accounts: List[Account] = []
        self.accounts_file = "accounts.csv"
        self.transactions_file = "transactions.log"
        self.daily_limits_file = "daily_limits.json"
        self.daily_limits: Dict[str, Dict[int, float]] = {}
        self.load_accounts()
        self.load_daily_limits()
    
    def log_transaction(self, account_number: int, operation: str, amount: float = 0, new_balance: float = 0):
        """Log transaction to file."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.transactions_file, "a", encoding="utf-8") as f:
            f.write(f"{timestamp},{account_number},{operation},{amount:.2f},{new_balance:.2f}\n")
    
    def find_account(self, account_number: int) -> Optional[Account]:
        """Find account by account number."""
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None
    
    def check_daily_limit(self, account_number: int, amount: float) -> bool:
        """Check if transaction exceeds daily limit."""
        today = str(date.today())
        if today not in self.daily_limits:
            self.daily_limits[today] = {}
        
        current_limit = self.daily_limits[today].get(account_number, 0)
        return current_limit + amount <= 50000
    
    def update_daily_limit(self, account_number: int, amount: float):
        """Update daily transaction limit."""
        today = str(date.today())
        if today not in self.daily_limits:
            self.daily_limits[today] = {}
        
        if account_number not in self.daily_limits[today]:
            self.daily_limits[today][account_number] = 0
        
        self.daily_limits[today][account_number] += amount
    
    def load_daily_limits(self):
        """Load daily limits from file."""
        if os.path.exists(self.daily_limits_file):
            try:
                with open(self.daily_limits_file, "r") as f:
                    self.daily_limits = json.load(f)
            except:
                self.daily_limits = {}
    
    def save_daily_limits(self):
        """Save daily limits to file."""
        try:
            with open(self.daily_limits_file, "w") as f:
                json.dump(self.daily_limits, f)
        except Exception as e:
            print(f"Error saving daily limits: {e}")
    
    def verify_pin(self, account: Account) -> bool:
        """Verify PIN for account if set."""
        if account.pin is None:
            return True
        
        try:
            entered_pin = int(input("Enter 4-digit PIN: "))
            return entered_pin == account.pin
        except ValueError:
            print("Invalid PIN format.")
            return False
    
    # BASE FEATURES (B1-B6)
    
    def create_account(self):
        """B1: Create a new account."""
        print("\n--- Create New Account ---")
        
        try:
            name = input("Enter account holder name: ").strip()
            if not name:
                print("Error: Name cannot be empty.")
                return
            
            age = int(input("Enter age: "))
            if age < 18:
                print("Error: Account holder must be at least 18 years old.")
                return
            
            print("Account Types:")
            print("1. Savings (Minimum ₹500)")
            print("2. Current (Minimum ₹1,000)")
            type_choice = input("Enter account type (Savings/Current): ").strip().title()
            
            if type_choice not in ["Savings", "Current"]:
                print("Error: Invalid account type. Choose Savings or Current.")
                return
            
            min_balance = 500 if type_choice == "Savings" else 1000
            initial_deposit = float(input(f"Enter initial deposit (minimum ₹{min_balance}): "))
            
            if initial_deposit < min_balance:
                print(f"Error: Minimum initial deposit for {type_choice} account is ₹{min_balance}.")
                return
            
            # Optional PIN
            pin_choice = input("Set a 4-digit PIN? (y/n): ").lower()
            pin = None
            if pin_choice == 'y':
                pin = int(input("Enter 4-digit PIN: "))
                if pin < 1000 or pin > 9999:
                    print("Error: PIN must be 4 digits.")
                    return
            
            # Create account
            account = Account(name, age, type_choice, initial_deposit, pin)
            self.accounts.append(account)
            
            # Log transaction
            self.log_transaction(account.account_number, "Create", initial_deposit, initial_deposit)
            
            print(f"\nAccount created successfully!")
            print(f"Account Number: {account.account_number}")
            print(f"Account Holder: {account.name}")
            print(f"Initial Balance: ₹{account.balance:.2f}")
            
        except ValueError:
            print("Error: Please enter valid numeric values.")
        except Exception as e:
            print(f"Error creating account: {e}")
    
    def deposit(self):
        """B2: Deposit funds to an account."""
        print("\n--- Deposit Funds ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            if account.status != "Active":
                print("Error: Cannot deposit to inactive account.")
                return
            
            amount = float(input("Enter deposit amount: "))
            
            if amount <= 0:
                print("Error: Deposit amount must be positive.")
                return
            
            if amount > 100000:
                print("Error: Maximum deposit limit is ₹100,000.")
                return
            
            # Check daily limit
            if not self.check_daily_limit(account_number, amount):
                print("Error: Daily transaction limit of ₹50,000 exceeded.")
                return
            
            # Process deposit
            account.balance += amount
            self.update_daily_limit(account_number, amount)
            self.log_transaction(account.account_number, "Deposit", amount, account.balance)
            
            print(f"\nDeposit successful!")
            print(f"Amount deposited: ₹{amount:.2f}")
            print(f"New balance: ₹{account.balance:.2f}")
            
        except ValueError:
            print("Error: Please enter valid numeric values.")
        except Exception as e:
            print(f"Error processing deposit: {e}")
    
    def withdraw(self):
        """B3: Withdraw funds from an account."""
        print("\n--- Withdraw Funds ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            if account.status != "Active":
                print("Error: Cannot withdraw from inactive account.")
                return
            
            # PIN verification for withdrawal
            if not self.verify_pin(account):
                print("Error: Incorrect PIN.")
                return
            
            amount = float(input("Enter withdrawal amount: "))
            
            if amount <= 0:
                print("Error: Withdrawal amount must be positive.")
                return
            
            # Check minimum balance requirements
            min_balance = 500 if account.account_type == "Savings" else 1000
            if account.balance - amount < min_balance:
                print(f"Error: Insufficient funds. Minimum balance of ₹{min_balance} must be maintained.")
                return
            
            # Check daily limit
            if not self.check_daily_limit(account_number, amount):
                print("Error: Daily transaction limit of ₹50,000 exceeded.")
                return
            
            # Process withdrawal
            account.balance -= amount
            self.update_daily_limit(account_number, amount)
            self.log_transaction(account.account_number, "Withdraw", amount, account.balance)
            
            print(f"\nWithdrawal successful!")
            print(f"Amount withdrawn: ₹{amount:.2f}")
            print(f"Remaining balance: ₹{account.balance:.2f}")
            
        except ValueError:
            print("Error: Please enter valid numeric values.")
        except Exception as e:
            print(f"Error processing withdrawal: {e}")
    
    def balance_inquiry(self):
        """B4: Display account balance and details."""
        print("\n--- Balance Inquiry ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            print(f"\n--- Account Details ---")
            print(f"Account Number: {account.account_number}")
            print(f"Account Holder: {account.name}")
            print(f"Age: {account.age}")
            print(f"Account Type: {account.account_type}")
            print(f"Current Balance: ₹{account.balance:.2f}")
            print(f"Account Status: {account.status}")
            print(f"PIN Protected: {'Yes' if account.pin else 'No'}")
            
        except ValueError:
            print("Error: Please enter a valid account number.")
        except Exception as e:
            print(f"Error retrieving account details: {e}")
    
    def close_account(self):
        """B5: Close an account."""
        print("\n--- Close Account ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            if account.status != "Active":
                print("Error: Account is already closed.")
                return
            
            # PIN verification for closing
            if not self.verify_pin(account):
                print("Error: Incorrect PIN.")
                return
            
            confirm = input(f"Are you sure you want to close account {account_number}? (yes/no): ").lower()
            if confirm != "yes":
                print("Account closure cancelled.")
                return
            
            # Close account
            account.status = "Inactive"
            self.log_transaction(account.account_number, "Close", 0, account.balance)
            
            print(f"\nAccount {account_number} has been closed successfully.")
            print(f"Final balance: ₹{account.balance:.2f}")
            
        except ValueError:
            print("Error: Please enter a valid account number.")
        except Exception as e:
            print(f"Error closing account: {e}")
    
    def save_accounts(self):
        """B6: Save all accounts to CSV file."""
        try:
            with open(self.accounts_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["account_number", "name", "age", "balance", "type", "status", "pin"])
                
                for account in self.accounts:
                    writer.writerow([
                        account.account_number,
                        account.name,
                        account.age,
                        account.balance,
                        account.account_type,
                        account.status,
                        account.pin or ""
                    ])
            
            self.save_daily_limits()
            
        except Exception as e:
            print(f"Error saving accounts: {e}")
    
    def load_accounts(self):
        """B6: Load accounts from CSV file."""
        if not os.path.exists(self.accounts_file):
            return
        
        try:
            with open(self.accounts_file, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                max_account_num = 1000
                
                for row in reader:
                    account = Account(
                        row["name"],
                        int(row["age"]),
                        row["type"],
                        float(row["balance"])
                    )
                    account.account_number = int(row["account_number"])
                    account.status = row["status"]
                    account.pin = int(row["pin"]) if row["pin"] else None
                    
                    self.accounts.append(account)
                    max_account_num = max(max_account_num, account.account_number)
                
                # Update next account number
                Account._next_account_number = max_account_num + 1
                
        except Exception as e:
            print(f"Error loading accounts: {e}")
    
    # EXTENDED FEATURES (F1-F24)
    
    def search_by_name(self):
        """F1: Search accounts by name."""
        print("\n--- Search by Name ---")
        name = input("Enter account holder name: ").strip().lower()
        
        if not name:
            print("Error: Name cannot be empty.")
            return
        
        matching_accounts = [acc for acc in self.accounts if name in acc.name.lower()]
        
        if matching_accounts:
            print(f"\nFound {len(matching_accounts)} matching account(s):")
            for account in matching_accounts:
                print(account)
        else:
            print("No accounts found with that name.")
    
    def list_active_accounts(self):
        """F2: List all active accounts."""
        print("\n--- Active Accounts ---")
        active_accounts = [acc for acc in self.accounts if acc.status == "Active"]
        
        if not active_accounts:
            print("No active accounts found.")
            return
        
        print(f"Total Active Accounts: {len(active_accounts)}")
        print("-" * 80)
        for account in active_accounts:
            print(account)
    
    def list_closed_accounts(self):
        """F3: List all closed accounts."""
        print("\n--- Closed Accounts ---")
        closed_accounts = [acc for acc in self.accounts if acc.status == "Inactive"]
        
        if not closed_accounts:
            print("No closed accounts found.")
            return
        
        print(f"Total Closed Accounts: {len(closed_accounts)}")
        print("-" * 80)
        for account in closed_accounts:
            print(account)
    
    def account_type_upgrade(self):
        """F4: Change account type."""
        print("\n--- Account Type Upgrade ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            if account.status != "Active":
                print("Error: Cannot upgrade inactive account.")
                return
            
            print(f"Current account type: {account.account_type}")
            new_type = "Current" if account.account_type == "Savings" else "Savings"
            
            # Check minimum balance for new type
            min_balance = 1000 if new_type == "Current" else 500
            if account.balance < min_balance:
                print(f"Error: Minimum balance of ₹{min_balance} required for {new_type} account.")
                return
            
            confirm = input(f"Upgrade to {new_type} account? (yes/no): ").lower()
            if confirm == "yes":
                account.account_type = new_type
                self.log_transaction(account.account_number, f"Upgrade to {new_type}", 0, account.balance)
                print(f"Account upgraded to {new_type} successfully!")
            
        except ValueError:
            print("Error: Please enter a valid account number.")
        except Exception as e:
            print(f"Error upgrading account: {e}")
    
    def reopen_closed_account(self):
        """F5: Reopen a closed account."""
        print("\n--- Reopen Closed Account ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            if account.status == "Active":
                print("Error: Account is already active.")
                return
            
            confirm = input(f"Reopen account {account_number}? (yes/no): ").lower()
            if confirm == "yes":
                account.status = "Active"
                self.log_transaction(account.account_number, "Reopen", 0, account.balance)
                print(f"Account {account_number} has been reopened successfully!")
            
        except ValueError:
            print("Error: Please enter a valid account number.")
        except Exception as e:
            print(f"Error reopening account: {e}")
    
    def transaction_log_file(self):
        """F6: View transaction log file."""
        print("\n--- Transaction Log File ---")
        
        if not os.path.exists(self.transactions_file):
            print("No transaction log file found.")
            return
        
        try:
            with open(self.transactions_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            if not lines:
                print("Transaction log is empty.")
                return
            
            print(f"Total transactions: {len(lines)}")
            print("-" * 80)
            print(f"{'Timestamp':<20} {'Account':<8} {'Operation':<15} {'Amount':<12} {'Balance':<12}")
            print("-" * 80)
            
            # Show last 20 transactions
            for line in lines[-20:]:
                parts = line.strip().split(",")
                if len(parts) >= 5:
                    timestamp, acc_num, operation, amount, balance = parts[:5]
                    print(f"{timestamp:<20} {acc_num:<8} {operation:<15} ₹{float(amount):<11.2f} ₹{float(balance):<11.2f}")
            
            if len(lines) > 20:
                print(f"\n... showing last 20 of {len(lines)} transactions")
                
        except Exception as e:
            print(f"Error reading transaction log: {e}")
    
    def search_by_account_number(self):
        """F7: Search account by account number."""
        print("\n--- Search by Account Number ---")
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if account:
                print(f"\nAccount found:")
                print(account)
                print(f"PIN Protected: {'Yes' if account.pin else 'No'}")
            else:
                print("Account not found.")
                
        except ValueError:
            print("Error: Please enter a valid account number.")
    
    def minimum_balance_check(self):
        """F8: Check accounts below minimum balance."""
        print("\n--- Minimum Balance Check ---")
        
        below_min = []
        for account in self.accounts:
            if account.status == "Active":
                min_balance = 500 if account.account_type == "Savings" else 1000
                if account.balance < min_balance:
                    below_min.append((account, min_balance))
        
        if not below_min:
            print("All active accounts meet minimum balance requirements.")
            return
        
        print(f"Found {len(below_min)} account(s) below minimum balance:")
        print("-" * 80)
        for account, min_bal in below_min:
            shortage = min_bal - account.balance
            print(f"{account} - Shortage: ₹{shortage:.2f}")
    
    def simple_interest_calculator(self):
        """F9: Calculate simple interest."""
        print("\n--- Simple Interest Calculator ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            rate = float(input("Enter interest rate (% per annum): "))
            time = float(input("Enter time period (years): "))
            
            principal = account.balance
            interest = (principal * rate * time) / 100
            final_amount = principal + interest
            
            print(f"\n--- Interest Calculation ---")
            print(f"Principal Amount: ₹{principal:.2f}")
            print(f"Interest Rate: {rate}% per annum")
            print(f"Time Period: {time} years")
            print(f"Simple Interest: ₹{interest:.2f}")
            print(f"Final Amount: ₹{final_amount:.2f}")
            
        except ValueError:
            print("Error: Please enter valid numeric values.")
        except Exception as e:
            print(f"Error calculating interest: {e}")
    
    def daily_transaction_limit(self):
        """F10: View daily transaction limits."""
        print("\n--- Daily Transaction Limits ---")
        
        today = str(date.today())
        if today not in self.daily_limits or not self.daily_limits[today]:
            print("No transactions recorded today.")
            return
        
        print(f"Daily limit: ₹50,000 per account")
        print(f"Transactions for {today}:")
        print("-" * 50)
        
        for acc_num, amount in self.daily_limits[today].items():
            account = self.find_account(acc_num)
            name = account.name if account else "Unknown"
            remaining = 50000 - amount
            print(f"Account {acc_num} ({name}): ₹{amount:.2f} used, ₹{remaining:.2f} remaining")
    
    def transfer_funds(self):
        """F11: Transfer funds between accounts."""
        print("\n--- Transfer Funds ---")
        
        try:
            from_account_num = int(input("Enter source account number: "))
            to_account_num = int(input("Enter destination account number: "))
            
            if from_account_num == to_account_num:
                print("Error: Cannot transfer to the same account.")
                return
            
            from_account = self.find_account(from_account_num)
            to_account = self.find_account(to_account_num)
            
            if not from_account:
                print("Error: Source account not found.")
                return
            
            if not to_account:
                print("Error: Destination account not found.")
                return
            
            if from_account.status != "Active" or to_account.status != "Active":
                print("Error: Both accounts must be active for transfer.")
                return
            
            # PIN verification for source account
            if not self.verify_pin(from_account):
                print("Error: Incorrect PIN for source account.")
                return
            
            amount = float(input("Enter transfer amount: "))
            
            if amount <= 0:
                print("Error: Transfer amount must be positive.")
                return
            
            # Check minimum balance for source account
            min_balance = 500 if from_account.account_type == "Savings" else 1000
            if from_account.balance - amount < min_balance:
                print(f"Error: Insufficient funds. Minimum balance of ₹{min_balance} must be maintained.")
                return
            
            # Check daily limit for source account
            if not self.check_daily_limit(from_account_num, amount):
                print("Error: Daily transaction limit exceeded for source account.")
                return
            
            # Process transfer
            from_account.balance -= amount
            to_account.balance += amount
            
            # Update daily limits
            self.update_daily_limit(from_account_num, amount)
            
            # Log transactions
            self.log_transaction(from_account.account_number, "Transfer Out", amount, from_account.balance)
            self.log_transaction(to_account.account_number, "Transfer In", amount, to_account.balance)
            
            print(f"\nTransfer successful!")
            print(f"Amount transferred: ₹{amount:.2f}")
            print(f"From Account {from_account_num}: ₹{from_account.balance:.2f}")
            print(f"To Account {to_account_num}: ₹{to_account.balance:.2f}")
            
        except ValueError:
            print("Error: Please enter valid numeric values.")
        except Exception as e:
            print(f"Error processing transfer: {e}")
    
    def transaction_history_viewer(self):
        """F12: View transaction history for an account."""
        print("\n--- Transaction History Viewer ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            if not os.path.exists(self.transactions_file):
                print("No transaction history found.")
                return
            
            print(f"\nTransaction History for Account {account_number} ({account.name}):")
            print("-" * 80)
            print(f"{'Timestamp':<20} {'Operation':<15} {'Amount':<12} {'Balance':<12}")
            print("-" * 80)
            
            found_transactions = False
            with open(self.transactions_file, "r", encoding="utf-8") as f:
                for line in f:
                    parts = line.strip().split(",")
                    if len(parts) >= 5 and int(parts[1]) == account_number:
                        timestamp, _, operation, amount, balance = parts[:5]
                        print(f"{timestamp:<20} {operation:<15} ₹{float(amount):<11.2f} ₹{float(balance):<11.2f}")
                        found_transactions = True
            
            if not found_transactions:
                print("No transactions found for this account.")
                
        except ValueError:
            print("Error: Please enter a valid account number.")
        except Exception as e:
            print(f"Error retrieving transaction history: {e}")
    
    def average_balance_calculator(self):
        """F13: Calculate average balance across all accounts."""
        print("\n--- Average Balance Calculator ---")
        
        active_accounts = [acc for acc in self.accounts if acc.status == "Active"]
        
        if not active_accounts:
            print("No active accounts found.")
            return
        
        total_balance = sum(acc.balance for acc in active_accounts)
        average_balance = total_balance / len(active_accounts)
        
        print(f"Total Active Accounts: {len(active_accounts)}")
        print(f"Total Balance: ₹{total_balance:.2f}")
        print(f"Average Balance: ₹{average_balance:.2f}")
        
        # Show accounts above and below average
        above_avg = [acc for acc in active_accounts if acc.balance > average_balance]
        below_avg = [acc for acc in active_accounts if acc.balance < average_balance]
        
        print(f"\nAccounts above average: {len(above_avg)}")
        print(f"Accounts below average: {len(below_avg)}")
    
    def youngest_account_holder(self):
        """F14: Find youngest account holder."""
        print("\n--- Youngest Account Holder ---")
        
        if not self.accounts:
            print("No accounts found.")
            return
        
        youngest = min(self.accounts, key=lambda acc: acc.age)
        
        print(f"Youngest Account Holder:")
        print(f"Name: {youngest.name}")
        print(f"Age: {youngest.age}")
        print(f"Account Number: {youngest.account_number}")
        print(f"Account Type: {youngest.account_type}")
        print(f"Balance: ₹{youngest.balance:.2f}")
        print(f"Status: {youngest.status}")
    
    def oldest_account_holder(self):
        """F15: Find oldest account holder."""
        print("\n--- Oldest Account Holder ---")
        
        if not self.accounts:
            print("No accounts found.")
            return
        
        oldest = max(self.accounts, key=lambda acc: acc.age)
        
        print(f"Oldest Account Holder:")
        print(f"Name: {oldest.name}")
        print(f"Age: {oldest.age}")
        print(f"Account Number: {oldest.account_number}")
        print(f"Account Type: {oldest.account_type}")
        print(f"Balance: ₹{oldest.balance:.2f}")
        print(f"Status: {oldest.status}")
    
    def top_n_accounts_by_balance(self):
        """F16: Display top N accounts by balance."""
        print("\n--- Top N Accounts by Balance ---")
        
        if not self.accounts:
            print("No accounts found.")
            return
        
        try:
            n = int(input("Enter number of top accounts to display: "))
            if n <= 0:
                print("Error: Number must be positive.")
                return
            
            # Sort accounts by balance in descending order
            sorted_accounts = sorted(self.accounts, key=lambda acc: acc.balance, reverse=True)
            top_accounts = sorted_accounts[:n]
            
            print(f"\nTop {min(n, len(self.accounts))} Accounts by Balance:")
            print("-" * 80)
            for i, account in enumerate(top_accounts, 1):
                print(f"{i}. {account}")
                
        except ValueError:
            print("Error: Please enter a valid number.")
        except Exception as e:
            print(f"Error displaying top accounts: {e}")
    
    def pin_password_protection(self):
        """F17: Manage PIN protection."""
        print("\n--- PIN/Password Protection ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            if account.status != "Active":
                print("Error: Cannot modify PIN for inactive account.")
                return
            
            print("1. Set/Change PIN")
            print("2. Remove PIN")
            print("3. Check PIN Status")
            
            choice = input("Enter choice (1-3): ")
            
            if choice == "1":
                if account.pin:
                    if not self.verify_pin(account):
                        print("Error: Incorrect current PIN.")
                        return
                
                new_pin = int(input("Enter new 4-digit PIN: "))
                if new_pin < 1000 or new_pin > 9999:
                    print("Error: PIN must be 4 digits.")
                    return
                
                account.pin = new_pin
                self.log_transaction(account.account_number, "PIN Set", 0, account.balance)
                print("PIN set successfully!")
                
            elif choice == "2":
                if not account.pin:
                    print("No PIN is currently set.")
                    return
                
                if not self.verify_pin(account):
                    print("Error: Incorrect PIN.")
                    return
                
                account.pin = None
                self.log_transaction(account.account_number, "PIN Removed", 0, account.balance)
                print("PIN removed successfully!")
                
            elif choice == "3":
                status = "Set" if account.pin else "Not Set"
                print(f"PIN Status: {status}")
            
            else:
                print("Invalid choice.")
                
        except ValueError:
            print("Error: Please enter valid numeric values.")
        except Exception as e:
            print(f"Error managing PIN: {e}")
    
    def export_accounts_to_file(self):
        """F18: Export accounts to report file."""
        print("\n--- Export Accounts to File ---")
        
        try:
            filename = input("Enter filename (default: account_report.csv): ").strip()
            if not filename:
                filename = "account_report.csv"
            
            if not filename.endswith('.csv'):
                filename += '.csv'
            
            with open(filename, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([
                    "Account Number", "Name", "Age", "Account Type", 
                    "Balance", "Status", "PIN Protected", "Created Date"
                ])
                
                for account in self.accounts:
                    writer.writerow([
                        account.account_number,
                        account.name,
                        account.age,
                        account.account_type,
                        f"₹{account.balance:.2f}",
                        account.status,
                        "Yes" if account.pin else "No",
                        datetime.now().strftime("%Y-%m-%d")
                    ])
            
            print(f"Account data exported to {filename} successfully!")
            print(f"Total accounts exported: {len(self.accounts)}")
            
        except Exception as e:
            print(f"Error exporting accounts: {e}")
    
    def age_verification_at_creation(self):
        """F19: Enhanced age verification (already implemented in create_account)."""
        print("\n--- Age Verification Information ---")
        print("Age verification is automatically performed during account creation.")
        print("Requirements:")
        print("- Minimum age: 18 years")
        print("- Age must be a positive integer")
        print("- Accounts for minors are automatically rejected")
        
        # Show age statistics
        if self.accounts:
            ages = [acc.age for acc in self.accounts]
            print(f"\nCurrent Account Holders:")
            print(f"Youngest: {min(ages)} years")
            print(f"Oldest: {max(ages)} years")
            print(f"Average age: {sum(ages)/len(ages):.1f} years")
    
    def rename_account_holder(self):
        """F20: Change account holder's name."""
        print("\n--- Rename Account Holder ---")
        
        try:
            account_number = int(input("Enter account number: "))
            account = self.find_account(account_number)
            
            if not account:
                print("Error: Account not found.")
                return
            
            if account.status != "Active":
                print("Error: Cannot rename inactive account holder.")
                return
            
            # PIN verification
            if not self.verify_pin(account):
                print("Error: Incorrect PIN.")
                return
            
            print(f"Current name: {account.name}")
            new_name = input("Enter new name: ").strip()
            
            if not new_name:
                print("Error: Name cannot be empty.")
                return
            
            old_name = account.name
            account.name = new_name
            self.log_transaction(account.account_number, "Name Change", 0, account.balance)
            
            print(f"Name changed successfully!")
            print(f"Old name: {old_name}")
            print(f"New name: {new_name}")
            
        except ValueError:
            print("Error: Please enter a valid account number.")
        except Exception as e:
            print(f"Error renaming account holder: {e}")
    
    def count_active_accounts(self):
        """F21: Count and display active accounts."""
        print("\n--- Count Active Accounts ---")
        
        active_accounts = [acc for acc in self.accounts if acc.status == "Active"]
        inactive_accounts = [acc for acc in self.accounts if acc.status == "Inactive"]
        
        print(f"Total Accounts: {len(self.accounts)}")
        print(f"Active Accounts: {len(active_accounts)}")
        print(f"Inactive Accounts: {len(inactive_accounts)}")
        
        if active_accounts:
            savings_count = len([acc for acc in active_accounts if acc.account_type == "Savings"])
            current_count = len([acc for acc in active_accounts if acc.account_type == "Current"])
            
            print(f"\nActive Account Breakdown:")
            print(f"Savings Accounts: {savings_count}")
            print(f"Current Accounts: {current_count}")
            
            total_balance = sum(acc.balance for acc in active_accounts)
            print(f"Total Balance in Active Accounts: ₹{total_balance:.2f}")
    
    def delete_all_accounts(self):
        """F22: Admin function to delete all accounts."""
        print("\n--- Delete All Accounts (ADMIN ONLY) ---")
        print("⚠️  WARNING: This will permanently delete ALL account data!")
        
        admin_password = input("Enter admin password: ")
        if admin_password != "admin123":  # Simple admin password
            print("Error: Incorrect admin password.")
            return
        
        if not self.accounts:
            print("No accounts to delete.")
            return
        
        print(f"Current accounts: {len(self.accounts)}")
        confirm1 = input("Type 'DELETE ALL' to confirm: ")
        if confirm1 != "DELETE ALL":
            print("Operation cancelled.")
            return
        
        confirm2 = input("Are you absolutely sure? (yes/no): ").lower()
        if confirm2 != "yes":
            print("Operation cancelled.")
            return
        
        # Backup before deletion
        backup_file = f"accounts_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        try:
            with open(backup_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["account_number", "name", "age", "balance", "type", "status", "pin"])
                for account in self.accounts:
                    writer.writerow([
                        account.account_number, account.name, account.age,
                        account.balance, account.account_type, account.status, account.pin or ""
                    ])
            print(f"Backup created: {backup_file}")
        except:
            print("Warning: Could not create backup file.")
        
        # Delete all accounts
        deleted_count = len(self.accounts)
        self.accounts.clear()
        Account._next_account_number = 1001
        
        # Log the deletion
        with open(self.transactions_file, "a", encoding="utf-8") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{timestamp},SYSTEM,DELETE ALL,{deleted_count},0\n")
        
        print(f"All {deleted_count} accounts have been deleted.")
        print("Account numbering reset to 1001.")
    
    def system_exit_with_autosave(self):
        """F23: Graceful system exit with autosave."""
        print("\n--- System Exit ---")
        print("Saving all data before exit...")
        
        try:
            # Save accounts
            self.save_accounts()
            print("✓ Account data saved")
            
            # Save daily limits
            self.save_daily_limits()
            print("✓ Daily limits saved")
            
            # Log system exit
            with open(self.transactions_file, "a", encoding="utf-8") as f:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"{timestamp},SYSTEM,EXIT,0,0\n")
            print("✓ System exit logged")
            
            print("\nAll data saved successfully!")
            print("Thank you for using Global Digital Bank!")
            print("Goodbye! 👋")
            
            return True
            
        except Exception as e:
            print(f"Error during save: {e}")
            print("Some data may not have been saved properly.")
            return False
    
    def import_accounts_from_file(self):
        """F24: Import accounts from CSV file."""
        print("\n--- Import Accounts from File ---")
        
        filename = input("Enter filename to import from: ").strip()
        if not filename:
            print("Error: Filename cannot be empty.")
            return
        
        if not os.path.exists(filename):
            print(f"Error: File '{filename}' not found.")
            return
        
        try:
            imported_count = 0
            skipped_count = 0
            
            with open(filename, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                
                for row in reader:
                    try:
                        # Validate required fields
                        name = row.get("name", "").strip()
                        age = int(row.get("age", 0))
                        account_type = row.get("type", "").strip().title()
                        balance = float(row.get("balance", 0))
                        
                        # Validate data
                        if not name or age < 18 or account_type not in ["Savings", "Current"] or balance < 0:
                            skipped_count += 1
                            continue
                        
                        # Check minimum balance
                        min_balance = 500 if account_type == "Savings" else 1000
                        if balance < min_balance:
                            skipped_count += 1
                            continue
                        
                        # Create account
                        account = Account(name, age, account_type, balance)
                        
                        # Set optional fields
                        if "pin" in row and row["pin"]:
                            try:
                                pin = int(row["pin"])
                                if 1000 <= pin <= 9999:
                                    account.pin = pin
                            except:
                                pass
                        
                        if "status" in row and row["status"] in ["Active", "Inactive"]:
                            account.status = row["status"]
                        
                        self.accounts.append(account)
                        self.log_transaction(account.account_number, "Import", balance, balance)
                        imported_count += 1
                        
                    except (ValueError, KeyError):
                        skipped_count += 1
                        continue
            
            print(f"\nImport completed!")
            print(f"Accounts imported: {imported_count}")
            print(f"Accounts skipped: {skipped_count}")
            
            if imported_count > 0:
                print("New accounts have been added to the system.")
            
        except Exception as e:
            print(f"Error importing accounts: {e}")
    
    def create_account_streamlit(self, name, age, account_type, initial_deposit, pin):
        """Create a new account (Streamlit version)."""
        if not name:
            return {"success": False, "message": "Name cannot be empty."}
        if age < 18:
            return {"success": False, "message": "Age must be at least 18."}
        if account_type not in ["Savings", "Current"]:
            return {"success": False, "message": "Invalid account type."}
        min_balance = 500 if account_type == "Savings" else 1000
        if initial_deposit < min_balance:
            return {"success": False, "message": f"Minimum deposit for {account_type} is ₹{min_balance}."}
        account = Account(name, age, account_type, initial_deposit, pin)
        self.accounts.append(account)
        self.log_transaction(account.account_number, "Create", initial_deposit, initial_deposit)
        return {"success": True, "account_number": account.account_number}
    
    def deposit_streamlit(self, account_number, amount):
        """Deposit funds to an account (Streamlit version)."""
        account = self.find_account(account_number)
        if not account:
            return {"success": False, "message": "Account not found."}
        if account.status != "Active":
            return {"success": False, "message": "Account is not active."}
        if amount <= 0:
            return {"success": False, "message": "Amount must be positive."}
        if amount > 100000:
            return {"success": False, "message": "Maximum deposit is ₹100,000."}
        account.balance += amount
        self.log_transaction(account.account_number, "Deposit", amount, account.balance)
        return {"success": True, "balance": account.balance}
    
    def withdraw_streamlit(self, account_number, amount):
        """Withdraw funds from an account (Streamlit version)."""
        account = self.find_account(account_number)
        if not account:
            return {"success": False, "message": "Account not found."}
        if account.status != "Active":
            return {"success": False, "message": "Account is not active."}
        if amount <= 0:
            return {"success": False, "message": "Amount must be positive."}
        min_balance = 500 if account.account_type == "Savings" else 1000
        if account.balance - amount < min_balance:
            return {"success": False, "message": f"Insufficient funds. Minimum balance for {account.account_type} is ₹{min_balance}."}
        account.balance -= amount
        self.log_transaction(account.account_number, "Withdraw", amount, account.balance)
        return {"success": True, "balance": account.balance}
    
    def balance_inquiry_streamlit(self, account_number):
        account = self.find_account(account_number)
        if not account:
            return {"success": False, "message": "Account not found."}
        return {
            "success": True,
            "account_number": account.account_number,
            "name": account.name,
            "age": account.age,
            "account_type": account.account_type,
            "balance": account.balance,
            "status": account.status,
            "pin_protected": bool(account.pin)
        }

    def close_account_streamlit(self, account_number, pin=None):
        account = self.find_account(account_number)
        if not account:
            return {"success": False, "message": "Account not found."}
        if account.status != "Active":
            return {"success": False, "message": "Account is already closed."}
        # PIN verification if set
        if account.pin is not None and (pin is None or int(pin) != account.pin):
            return {"success": False, "message": "Incorrect PIN."}
        account.status = "Inactive"
        self.log_transaction(account.account_number, "Close", 0, account.balance)
        return {
            "success": True,
            "message": f"Account {account_number} closed.",
            "final_balance": account.balance
        }
    
    def display_menu(self):
        """Display the comprehensive main menu."""
        print("\n" + "="*60)
        print("           Welcome to Global Digital Bank")
        print("="*60)
        print("BASE FEATURES:")
        print(" 1) Create Account              2) Deposit")
        print(" 3) Withdraw                    4) Balance Inquiry")
        print(" 5) Close Account               6) File Operations")
        print()
        print("ACCOUNT MANAGEMENT:")
        print(" 7) Search by Name              8) Search by Account Number")
        print(" 9) List Active Accounts       10) List Closed Accounts")
        print("11) Account Type Upgrade       12) Reopen Closed Account")
        print("13) Rename Account Holder      14) Count Active Accounts")
        print()
        print("TRANSACTIONS & ANALYTICS:")
        print("15) Transfer Funds             16) Transaction History")
        print("17) Transaction Log File       18) Daily Transaction Limits")
        print("19) Minimum Balance Check      20) Average Balance Calculator")
        print("21) Simple Interest Calculator 22) Top N Accounts by Balance")
        print("23) Youngest Account Holder    24) Oldest Account Holder")
        print()
        print("SECURITY & SYSTEM:")
        print("25) PIN/Password Protection    26) Export Accounts to File")
        print("27) Import Accounts from File  28) Age Verification Info")
        print("29) Delete All Accounts        30) System Exit with Autosave")
        print("="*60)
    
    def run(self):
        """Main program loop with all 30 features."""
        print("🏦 Loading Global Digital Bank System...")
        print("✓ All 30 features loaded successfully!")
        
        while True:
            try:
                self.display_menu()
                choice = input("\nEnter your choice (1-30): ").strip()
                
                # Base Features (B1-B6)
                if choice == "1":
                    self.create_account()
                elif choice == "2":
                    self.deposit()
                elif choice == "3":
                    self.withdraw()
                elif choice == "4":
                    self.balance_inquiry()
                elif choice == "5":
                    self.close_account()
                elif choice == "6":
                    print("\n--- File Operations ---")
                    print("Account data is automatically saved.")
                    print(f"Accounts file: {self.accounts_file}")
                    print(f"Transactions file: {self.transactions_file}")
                    self.save_accounts()
                
                # Extended Features (F1-F24)
                elif choice == "7":
                    self.search_by_name()
                elif choice == "8":
                    self.search_by_account_number()
                elif choice == "9":
                    self.list_active_accounts()
                elif choice == "10":
                    self.list_closed_accounts()
                elif choice == "11":
                    self.account_type_upgrade()
                elif choice == "12":
                    self.reopen_closed_account()
                elif choice == "13":
                    self.rename_account_holder()
                elif choice == "14":
                    self.count_active_accounts()
                elif choice == "15":
                    self.transfer_funds()
                elif choice == "16":
                    self.transaction_history_viewer()
                elif choice == "17":
                    self.transaction_log_file()
                elif choice == "18":
                    self.daily_transaction_limit()
                elif choice == "19":
                    self.minimum_balance_check()
                elif choice == "20":
                    self.average_balance_calculator()
                elif choice == "21":
                    self.simple_interest_calculator()
                elif choice == "22":
                    self.top_n_accounts_by_balance()
                elif choice == "23":
                    self.youngest_account_holder()
                elif choice == "24":
                    self.oldest_account_holder()
                elif choice == "25":
                    self.pin_password_protection()
                elif choice == "26":
                    self.export_accounts_to_file()
                elif choice == "27":
                    self.import_accounts_from_file()
                elif choice == "28":
                    self.age_verification_at_creation()
                elif choice == "29":
                    self.delete_all_accounts()
                elif choice == "30":
                    if self.system_exit_with_autosave():
                        break
                elif choice == "Analytics & Reports":
                    st.header("📊 Advanced Analytics & Reports")
                    accounts = bank.accounts

                    if accounts:
                        df = pd.DataFrame([{
                            "Account Number": acc.account_number,
                            "Name": acc.name,
                            "Type": acc.account_type,
                            "Balance": acc.balance,
                            "Status": acc.status,
                            "Age": acc.age
                        } for acc in accounts])

                        st.subheader("Top 5 Accounts by Balance")
                        st.dataframe(df.sort_values("Balance", ascending=False).head(5), use_container_width=True)

                        st.subheader("Average Account Balance")
                        avg_balance = df["Balance"].mean()
                        st.info(f"Average Balance: ₹{avg_balance:.2f}")

                        st.subheader("Account Type Distribution (Pie Chart)")
                        fig1, ax1 = plt.subplots()
                        df_type = df["Type"].value_counts()
                        ax1.pie(df_type, labels=df_type.index, autopct='%1.1f%%', startangle=90, colors=['#00BFFF', '#00FF99'])
                        ax1.axis('equal')
                        st.pyplot(fig1)

                        st.subheader("Active vs Inactive Accounts (Bar Chart)")
                        fig2, ax2 = plt.subplots()
                        df_status = df["Status"].value_counts()
                        ax2.bar(df_status.index, df_status.values, color=['#00BFFF', '#FF5733'])
                        ax2.set_ylabel("Number of Accounts")
                        st.pyplot(fig2)

                        st.subheader("Age Distribution of Account Holders (Histogram)")
                        fig3, ax3 = plt.subplots()
                        ax3.hist(df["Age"], bins=10, color='#00BFFF', edgecolor='black')
                        ax3.set_xlabel("Age")
                        ax3.set_ylabel("Number of Accounts")
                        st.pyplot(fig3)

                        st.subheader("Balance Distribution (Interactive Plot)")
                        fig4 = px.box(df, y="Balance", points="all", title="Balance Distribution")
                        st.plotly_chart(fig4, use_container_width=True)

                        st.subheader("Account Balance Over Time (Line Chart)")
                        # If you have a 'Created Date' field, use it. Otherwise, show sorted balances.
                        fig5 = px.line(df.sort_values("Balance"), y="Balance", title="Account Balances (Sorted)")
                        st.plotly_chart(fig5, use_container_width=True)

                        st.subheader("Download All Accounts Data")
                        csv = df.to_csv(index=False).encode('utf-8')
                        st.download_button(
                            label="Download Accounts CSV",
                            data=csv,
                            file_name="all_accounts.csv",
                            mime="text/csv"
                        )

                        st.subheader("Transaction History Viewer")
                        selected_acc = st.selectbox(
                            "Select Account for Transaction History",
                            df["Account Number"].tolist()
                        )
                        transactions = bank.get_transaction_history(selected_acc)
                        if transactions:
                            tx_df = pd.DataFrame(transactions)
                            st.dataframe(tx_df, use_container_width=True)
                            csv_tx = tx_df.to_csv(index=False).encode('utf-8')
                            st.download_button(
                                label="Download Statement (CSV)",
                                data=csv_tx,
                                file_name=f"statement_{selected_acc}.csv",
                                mime="text/csv"
                            )
                        else:
                            st.info("No transactions found for this account.")

                    else:
                        st.warning("No accounts found for analytics.")
                
                elif choice == "Dashboard":
                    st.header("📊 Banking Dashboard")
                    accounts = bank.accounts

                    if accounts:
                        import pandas as pd
                        import plotly.express as px

                        df = pd.DataFrame([{
                            "Account Number": acc.account_number,
                            "Name": acc.name,
                            "Type": acc.account_type,
                            "Balance": acc.balance,
                            "Status": acc.status,
                            "Age": acc.age
                        } for acc in accounts])

                        # Key Metrics
                        col1, col2, col3, col4 = st.columns(4)
                        col1.metric("Total Accounts", len(df))
                        col2.metric("Active Accounts", df[df["Status"] == "Active"].shape[0])
                        col3.metric("Total Balance", f"₹{df['Balance'].sum():,.2f}")
                        col4.metric("Average Balance", f"₹{df['Balance'].mean():,.2f}")

                        st.markdown("---")

                        # Pie Chart: Account Type Distribution
                        st.subheader("Account Type Distribution")
                        fig_type = px.pie(df, names="Type", title="Account Types")
                        st.plotly_chart(fig_type, use_container_width=True)

                        # Bar Chart: Status Distribution
                        st.subheader("Account Status")
                        fig_status = px.bar(df["Status"].value_counts().reset_index(), x="index", y="Status", labels={"index": "Status", "Status": "Count"})
                        st.plotly_chart(fig_status, use_container_width=True)

                        # Line Chart: Top 10 Balances
                        st.subheader("Top 10 Account Balances")
                        top_balances = df.sort_values("Balance", ascending=False).head(10)
                        fig_bal = px.line(top_balances, x="Name", y="Balance", markers=True, title="Top 10 Balances")
                        st.plotly_chart(fig_bal, use_container_width=True)

                        # Age Distribution
                        st.subheader("Age Distribution")
                        fig_age = px.histogram(df, x="Age", nbins=10, title="Account Holder Age Distribution")
                        st.plotly_chart(fig_age, use_container_width=True)

                        st.markdown("---")
                        st.info("Use the Analytics & Reports section for more detailed analysis and downloads.")

                    else:
                        st.warning("No accounts found for dashboard.")
                
                else:
                    print("❌ Invalid choice. Please select 1-30.")
                
                input("\nPress Enter to continue...")
                
            except KeyboardInterrupt:
                print("\n\n🔄 Saving data before exit...")
                self.system_exit_with_autosave()
                break
            except Exception as e:
                print(f"❌ An error occurred: {e}")


def main():
    """Main function to run the complete banking system."""
    print("🚀 Starting Global Digital Bank with all 30 features...")
    bank = BankingSystem()
    bank.run()


if __name__ == "__main__":
    # Custom CSS for Streamlit
    st.markdown(
        """
        <style>
        html, body, [class*="css"]  {
            font-size: 18px !important;
        }
        h1, h2, h3, h4, h5, h6 {
            font-size: 1.5em !important;
            font-weight: bold !important;
        }
        label, .stRadio label, .stSidebar .stRadio label {
            font-size: 1.1em !important;
        }
        .stTextInput>div>input, .stNumberInput>div>input, .stSelectbox>div>div>div {
            font-size: 1.1em !important;
            height: 2.5em !important;
        }
        .stButton>button {
            font-size: 1.1em !important;
            padding: 0.7em 2em !important;
            border-radius: 8px !important;
        }
        .stMarkdown, .stSuccess, .stError, .stWarning, .stInfo {
            font-size: 1.1em !important;
        }
        </style>
        """, unsafe_allow_html=True
    )
    main()