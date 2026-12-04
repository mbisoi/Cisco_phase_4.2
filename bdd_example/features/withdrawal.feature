Feature: Bank account withdrawal

  Scenario: Successful withdrawal
    Given the customer has a balance of 5000
    When the customer withdraws 2000
    Then the remaining balance should be 3000

  Scenario: Withdrawal with insufficient balance
    Given the customer has a balance of 1000
    When the customer withdraws 2000
    Then the transaction should be rejected
    And the remaining balance should be 1000
