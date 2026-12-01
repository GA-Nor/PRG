"""Example solution: Simple Taxi Fare.

Pseudocode:
START
    ASK user for distance
    ASK user if trip is at night

    CALL calculate_fare with distance and night answer

    IF fare is invalid THEN
        PRINT "Distance must be greater than zero"
    ELSE
        PRINT fare
        CALL describe_fare with fare
        PRINT result
    END IF
END

#We can also sort the psuedocode into functions, to clarify further
FUNCTION calculate_fare(distance, is_night)
    IF distance <= 0 THEN
        RETURN invalid
    END IF

    SET fare = 4 + distance * 2
    IF is_night THEN
        SET fare = fare * 1.20
    END IF
    RETURN fare
END FUNCTION

FUNCTION describe_fare(fare)
    IF fare >= 30 THEN
        RETURN "Long trip"
    ELSE
        RETURN "Short trip"
    END IF
END FUNCTION


"""


def calculate_fare(distance, is_night):
    if distance <= 0:
        return None

    fare = 4 + distance * 2
    if is_night:
        fare *= 1.20
    return fare


def describe_fare(fare):
    if fare >= 30:
        return "Long trip"
    return "Short trip"


distance = float(input("Trip distance in kilometres: "))
night_answer = input("Is this a night trip? (yes/no): ").lower()

fare = calculate_fare(distance, night_answer == "yes")

if fare is None:
    print("Distance must be greater than zero.")
else:
    print(f"Fare: ${fare:.2f}")
    print(describe_fare(fare))
