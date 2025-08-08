# 🏆 Chess Game

A fully functional chess game built with Python and Pygame, featuring complete chess rules, checkmate detection, draw conditions, and an intuitive graphical interface.

## 🎮 Features

### Core Gameplay
- **Complete Chess Rules**: All standard chess piece movements and rules implemented
- **Turn-based Gameplay**: Alternating white and black turns
- **Piece Movement Validation**: Prevents illegal moves and enforces chess rules
- **Capture Mechanics**: Pieces can capture opponent pieces
- **Pawn Promotion**: Pawns automatically promote when reaching the opposite end

### Advanced Chess Logic
- **Check Detection**: Identifies when a king is under attack
- **Checkmate Detection**: Detects when a player has no legal moves and is in check
- **Stalemate Detection**: Identifies when a player has no legal moves but isn't in check
- **Draw Conditions**: 
  - Insufficient material (only kings remaining)
  - King vs King + Bishop/Knight scenarios
- **Move Validation**: Prevents moves that would put your own king in check

### User Interface
- **Visual Board**: Clean, modern chess board with alternating colors
- **Piece Selection**: Click to select pieces with visual feedback
- **Move Highlighting**: Valid moves are highlighted in green
- **Game State Messages**: Clear indicators for check, checkmate, and draw
- **Pawn Promotion UI**: Interactive popup for choosing promotion pieces
- **Restart Functionality**: Press 'R' to restart the game at any time

## 🛠️ Technologies Used

### Core Technologies
- **Python 3.x**: Primary programming language
- **Pygame 2.6.1**: Game development library for graphics and input handling
- **SDL 2.28.4**: Multimedia library (used by Pygame)

### Libraries and Dependencies
```python
import pygame          # Game development framework
from pygame.locals import *  # Pygame constants
import sys             # System-specific parameters
```

### File Structure
```
chess/
├── board.py          # Main game logic and board management
├── pieces.py         # Piece rendering and image management
├── images/           # Chess piece graphics
│   ├── white_*.png   # White piece images
│   └── black_*.png   # Black piece images
└── README.md         # This documentation
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Pygame library

### Installation Steps

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd chess
   ```

2. **Install Pygame** (if not already installed)
   ```bash
   pip install pygame
   ```

3. **Run the game**
   ```bash
   python board.py
   ```

## 🎯 How to Play

### Basic Controls
- **Mouse Click**: Select and move pieces
- **R Key**: Restart the game
- **Close Window**: Exit the game

### Game Rules
1. **White moves first**
2. **Click on a piece** to select it (valid moves will be highlighted)
3. **Click on a highlighted square** to move the piece
4. **Pawn promotion**: When a pawn reaches the opposite end, click on the desired promotion piece
5. **Game ends** when checkmate or draw occurs

### Visual Indicators
- **Green squares**: Valid moves for selected piece
- **Orange text**: Player is in check
- **Red text**: Checkmate - game over
- **Blue text**: Draw - game over
- **Gray text**: Restart instruction

## 🏗️ Architecture

### Main Classes

#### `ChessBoard` (board.py)
- **Purpose**: Main game controller and board management
- **Key Methods**:
  - `setup_pieces()`: Initialize starting position
  - `get_basic_moves()`: Calculate piece movements
  - `highlight_moves()`: Get legal moves with validation
  - `is_king_in_check()`: Check detection logic
  - `is_checkmate()`: Checkmate detection
  - `is_stalemate()`: Stalemate detection
  - `is_draw()`: Draw condition checking
  - `check_game_state()`: Game state management
  - `run()`: Main game loop

#### `PieceManager` (pieces.py)
- **Purpose**: Handle piece rendering and image management
- **Key Methods**:
  - `load_piece_images()`: Load chess piece graphics
  - `draw_piece()`: Render pieces on the board

### Key Algorithms

#### Move Validation
```python
def is_valid_move(self, piece, from_row, from_col, to_row, to_col):
    # Temporarily make the move
    # Check if it puts own king in check
    # Restore original position
    # Return True if move is legal
```

#### Check Detection
```python
def is_king_in_check(self, color):
    # Find king's position
    # Check if any opponent piece can attack it
    # Return True if king is in check
```

#### Checkmate Detection
```python
def is_checkmate(self, color):
    # Check if king is in check
    # Check if any legal moves exist
    # Return True if no escape possible
```

## 🎨 Graphics & Assets

### Board Design
- **Colors**: Green and cream alternating squares
- **Size**: 640x640 pixels (80px per square)
- **Style**: Modern, clean aesthetic

### Piece Graphics
- **Format**: PNG images with transparency
- **Style**: Traditional chess piece designs
- **Scaling**: Automatic scaling to fit board squares

### UI Elements
- **Font**: Pygame default font (36px)
- **Colors**: 
  - Red: Checkmate
  - Blue: Draw
  - Orange: Check
  - Green: Valid moves
  - Gray: Instructions

## 🔧 Technical Implementation

### Game State Management
- **Board Representation**: 2D array (8x8) with piece tuples
- **Turn Tracking**: Boolean flag for current player
- **Game Over Detection**: Automatic after each move
- **State Persistence**: Maintains game state throughout session

### Performance Optimizations
- **Move Caching**: Basic moves calculated once per piece
- **Efficient Validation**: Only validates moves when necessary
- **Minimal Redraws**: Only updates changed areas

### Error Handling
- **Boundary Checking**: Prevents out-of-bounds moves
- **Invalid Move Prevention**: Blocks illegal chess moves
- **Graceful Degradation**: Handles missing assets gracefully

## 🧪 Testing Scenarios

### Checkmate Tests
1. **Fool's Mate**: Quickest possible checkmate
2. **Scholar's Mate**: Common opening trap
3. **Back Rank Mate**: King trapped on back rank

### Draw Tests
1. **Stalemate**: No legal moves but not in check
2. **Insufficient Material**: Only kings remaining
3. **King vs King + Bishop**: Impossible checkmate

### Edge Cases
1. **Pawn Promotion**: All promotion pieces work correctly
2. **Check Escape**: Multiple escape options
3. **Blocked Pieces**: Pieces properly blocked by others

## 🚀 Future Enhancements

### Potential Features
- **Move History**: Track and display move history
- **Save/Load Games**: Persist game states
- **AI Opponent**: Computer player with different difficulty levels
- **Network Play**: Multiplayer over network
- **Sound Effects**: Audio feedback for moves
- **Animations**: Smooth piece movement animations
- **Timer**: Chess clock functionality
- **Analysis Mode**: Move suggestion and analysis

### Technical Improvements
- **Performance**: Optimize move calculation algorithms
- **Code Structure**: Modularize into separate files
- **Testing**: Add unit tests for game logic
- **Documentation**: Add inline code documentation

## 📝 License

This project is open source.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section
2. Review the code comments
3. Open an issue on the repository

---

**Enjoy playing chess! ♟️**