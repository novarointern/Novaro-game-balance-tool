# NOVARO Game Balance Calculator

A small, beginner-friendly Python tool for indie game developers.

It estimates how many purchases or actions a player needs to reach a target amount of in-game currency. You can use it when prototyping shop prices, rewards, upgrades, and progression.

## Features
- Calculates the number of actions needed to reach a target
- Estimates total time based on seconds per action
- Shows the remaining amount after the final action
- Includes input validation and example tests

## Requirements
- Python 3.10 or newer
- No external packages required

## Run
Open a terminal in this folder and run:

```bash
python balance_calculator.py
```

## Run tests
```bash
python -m unittest
```

## Example
If an upgrade costs 750 coins and a player earns 85 coins per action, the tool calculates how many actions are needed and how much time that may take.

## Project status
This is an initial open-source utility prototype by NOVARO. Contributions, suggestions, and bug reports are welcome.

## License
MIT
