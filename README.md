# Degrees Converter (degreesconv)

## Description
`degreesconv` is a lightweight console application designed to quickly convert temperatures between Celsius and Fahrenheit. It is built as a globally installable Python package and features comprehensive error handling and unit test coverage.

### Key Features:
* **c2f**: Convert Celsius to Fahrenheit.
* **f2c**: Convert Fahrenheit to Celsius.
* **Batch Processing**: Convert multiple values in a single command.
* **Global CLI**: Run it from anywhere in your terminal after installation.

## How to install the application

**Install via HTTPS (If you have access token or public access)**
```bash
pip install git+https://okd-gitlab.gomel.iba.by/python-education/hhrekau.git@subdirectory=degreesconv_proj
```

### Standard Installation
To install the application globally on your system, navigate to the root directory of the project (where the `setup.py` file is located) and run:
```bash
pip install .
```

### Developer Installation

If you plan to modify the code and want changes to apply immediately without reinstalling, run:
```bash
pip install -e .
```


## How to use the application

Once installed, the `degreesconv` command becomes available in your terminal.

**Format:**
`degreesconv [<command>] [<list of params>]`

### Commands:

* `c2f` : Convert from Celsius to Fahrenheit.
* `f2c` : Convert from Fahrenheit to Celsius.

### Examples:

**1. Convert a single value:**

```bash
$ degreesconv c2f 0
0.0 C = 32.00 F

```

**2. Convert multiple values at once:**

```bash
$ degreesconv f2c 32 50 212
32.0 F = 0.00 C
50.0 F = 10.00 C
212.0 F = 100.00 C

```

**3. View available commands and help:**
If you run the command without arguments, or with missing parameters, the app will guide you:

```bash
$ degreesconv
Available commands:
  c2f -- Convert from celsius to fahrenheit.
  f2c -- Convert from fahrenheit to celsius.

```

## Development & Testing

This project strictly follows Test-Driven Development principles and is fully covered by unit tests (100% coverage).

To run the tests and view the coverage report, ensure you have the `coverage` package installed, then run the following commands from the project root:

```bash
coverage run -m unittest discover -s tests
coverage report -m

```