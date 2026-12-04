from behave import given, when, then
from bank import BankAccount


@given("the customer has a balance of {balance:d}")
def step_initial_balance(context, balance):
    context.account = BankAccount(balance)


@when("the customer withdraws {amount:d}")
def step_withdraw(context, amount):
    context.result = context.account.withdraw(amount)


@then("the remaining balance should be {balance:d}")
def step_verify_balance(context, balance):
    assert context.account.balance == balance


@then("the transaction should be rejected")
def step_transaction_rejected(context):
    assert context.result is False
