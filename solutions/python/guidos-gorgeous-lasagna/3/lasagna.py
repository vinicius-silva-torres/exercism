"""Functions used in preparing a lasagna."""

EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


def bake_time_remaining(elapsed_bake_time):
    """Calculate the remaining baking time in minutes."""
    roasting = EXPECTED_BAKE_TIME - elapsed_bake_time
    return roasting


def preparation_time_in_minutes(number_of_layers):
    """Calculate total kitchen preparation time based on the number of layers.

    Depending on the number of layers, this may exceed the expected bake time.
    """
    return number_of_layers * PREPARATION_TIME


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate total elapsed recipe time (preparation + baking)."""
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time