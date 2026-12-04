Feature: Lab and Room Booking
  As a student
  I want to book a room or kit
  So that I can use it for my project

  Scenario: Successfully book an available room
    Given a room with ID 1 is available on "2024-05-20"
    When I book the room from "10:00" to "12:00"
    Then the booking should be successful

  Scenario: Prevent booking overlapping times
    Given a room with ID 1 is booked on "2024-05-21" from "10:00" to "12:00"
    When I try to book the same room on "2024-05-21" from "11:00" to "13:00"
    Then the system should reject the booking with an overlap error

  Scenario: Prevent booking more than 2 hours per day
    Given I have booked 1 hour on "2024-05-22"
    And I have booked another 1 hour on "2024-05-22"
    When I try to book a room for 1 hour on "2024-05-22"
    Then the system should reject the booking with a daily limit error