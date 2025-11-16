# Data Model: Basic Calculator

## Entity: Calculation

Represents a single arithmetic operation within the calculator.

### Attributes:

- **Operand 1**:
  - **Type**: Floating-point number (e.g., `float` in Python).
  - **Description**: The first number involved in the calculation.
  - **Validation**: Up to 12 significant digits.

- **Operator**:
  - **Type**: String or Enum.
  - **Description**: The arithmetic operation to be performed.
  - **Allowed Values**: `+` (addition), `-` (subtraction), `*` (multiplication), `/` (division).

- **Operand 2**:
  - **Type**: Floating-point number (e.g., `float` in Python).
  - **Description**: The second number involved in the calculation.
  - **Validation**: Up to 12 significant digits.

- **Result**:
  - **Type**: Floating-point number or String (for error states).
  - **Description**: The outcome of the calculation.
  - **Possible Values**:
    - A floating-point number if the calculation is successful.
    - The string "Error" if a division by zero occurs or if the result exceeds 12 significant digits and cannot be represented in scientific notation.
  - **Validation**: Up to 12 significant digits or scientific notation for larger numbers.

### Relationships:

- None (Calculation is a self-contained entity for this basic calculator).