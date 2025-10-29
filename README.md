# 🪐 Mars Navigation

A simple Python program that simulates the movement of robots on a rectangular grid representing Mars.  
Robots receive a sequence of commands (`L`, `R`, `F`) and may get **LOST** if they move off the grid.  
A “scent” is left at the last valid position to prevent future robots from getting lost in the same place.



## ⚙️ Requirements

- Python **3.8+**
- No external libraries required (only built-in Python modules)



## 🚀 How to Run

### 1. Clone or Download the Project
```bash
git clone git@github.com:Ksimz/mars_navigation.git
cd mars_navigation

```

### 2. Create a virtual envirome

```bash

python3 -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate 
```

### 3. Navigate and run

```bash

cd mars_navigation
python3 main.py
```

## Input

The project uses sample_input.txt as the input file feel to edit this file to add new value

## Evolution Suggestions
- Add Unit Tests
- Add Proper Error Handling




