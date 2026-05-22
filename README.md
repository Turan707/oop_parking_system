# Parking System

Simple parking system written in Python using Object-Oriented Programming (OOP).

## Features

- Add cars to parking spots
- Remove cars from parking
- Check free parking spots
- Calculate parking payment based on parking time
- Calculate total parking income
- Parking occupancy system

## Technologies

- Python
- OOP
- datetime

## Project Structure

```text
cars.py
parking.py
parkiing_spot.py
main.py

Classes
Car

Represents a car with:

license plate
brand
ParkingSpot

Represents a parking spot:

stores parked car
checks if the spot is free
calculates parking price
tracks entry time
Parking

Main parking system:

creates parking spots
parks cars
removes cars
shows free spots
calculates total income

Run Project
python main.py


Example Output
Car parked in spot 1
Car "11-AA-111" parked in 1

Car parked in spot 2
Car "66-GG-666" parked in 2

Spot 3 is free!
Spot 4 is free!
Spot 5 is free!

Price$ - 0.05

The car drove away

Total income: 0.05$

Author
Created as a Python OOP practice project.