# Monty Hall Problem Simulator

An interactive simulation of the famous Monty Hall problem, built with Python and Streamlit. Watch in real-time as the statistics prove that switching doors gives you better odds!

## What is the Monty Hall Problem?

The Monty Hall problem is a famous probability puzzle based on a game show scenario:

1. You're presented with three doors. Behind one door is a car (prize), behind the other two are goats.
2. You pick a door.
3. The host, who knows what's behind each door, opens one of the remaining doors to reveal a goat.
4. You're then given a choice: stick with your original door or switch to the other unopened door.

**The counterintuitive result:** Switching doors gives you a **2/3 chance** of winning, while staying with your original choice only gives you a **1/3 chance**. This simulation demonstrates this mathematically proven phenomenon through repeated trials.

## Features

- 🎮 Interactive simulation with adjustable number of games (1-100,000)
- 📊 Real-time visualization of win percentages
- 📈 Side-by-side comparison of switching vs. not switching strategies
- ⚡ Live updating charts that converge to theoretical probabilities

## Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/monty-hall-simulator.git
cd monty-hall-simulator
```

2. Install required dependencies:
```bash
pip install streamlit
```

## Usage

Run the Streamlit application:

```bash
streamlit run src/app.py
```

The app will open in your default web browser. Enter the number of games you want to simulate and watch as the statistics unfold in real-time!

## Project Structure

```
monty-hall-simulator/
├── src/
│   ├── app.py          # Main Streamlit application
│   └── monty_hall.py   # Core simulation logic
├── image/
│   └── banner.png      # Application banner
└── README.md           # Project documentation
```

## How It Works

### Core Logic (`monty_hall.py`)

- **`monty_hall_game(switch_doors)`**: Simulates a single game with or without switching
- **`simulate_game(num_game)`**: Runs multiple games and returns win counts for both strategies

### Visualization (`app.py`)

- Uses Streamlit to create an interactive interface
- Updates line charts in real-time to show convergence to theoretical probabilities
- Displays results side-by-side for easy comparison

## Expected Results

As the number of simulations increases, the win percentages should converge to:
- **Without switching**: ~33.3% (1/3)
- **With switching**: ~66.7% (2/3)

## Why Does Switching Work?

When you initially pick a door, you have a 1/3 chance of being correct. That means there's a 2/3 chance the car is behind one of the other two doors. When the host reveals a goat, they're giving you information—the 2/3 probability collapses onto the remaining unopened door, making switching the optimal strategy.

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

Inspired by the classic probability puzzle named after Monty Hall, the original host of the television game show "Let's Make a Deal."

---

**Try it yourself and see the math in action!** 🎲