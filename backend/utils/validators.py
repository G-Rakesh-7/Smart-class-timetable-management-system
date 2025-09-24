def validate_non_empty_string(value, field_name):
    """
    Check if a string value is non-empty.
    Raises ValueError if invalid.
    """
    if not value or not value.strip():
        raise ValueError(f"{field_name} cannot be empty")


def validate_positive_integer(value, field_name):
    """
    Check if a value is a positive integer.
    Raises ValueError if invalid.
    """
    if not isinstance(value, int) or value <= 0:
        raise ValueError(f"{field_name} must be a positive integer")


def validate_list_of_strings(value, field_name):
    """
    Check if the value is a list of non-empty strings.
    Raises ValueError if invalid.
    """
    if not isinstance(value, list) or len(value) == 0:
        raise ValueError(f"{field_name} must be a non-empty list")
    for item in value:
        if not isinstance(item, str) or not item.strip():
            raise ValueError(f"All items in {field_name} must be non-empty strings")
