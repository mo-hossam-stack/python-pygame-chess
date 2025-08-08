import pygame
from pygame.locals import *
import sys
from pieces import PieceManager


pygame.init()

class ChessBoard:
    def __init__(self, width, height):
        # Set up the display
        self.screen = pygame.display.set_mode((width, height))
        self.width = width
        self.height = height
        self.cell_size = width // 8 

        self.WHITE = (115, 149, 82)
        self.BLACK = (235, 236, 208)

        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.current_turn = 'white' 

        
        self.game_over = False
        self.game_result = None  # 'checkmate', 'draw', or None

        # Initialize the PieceManager
        self.piece_manager = PieceManager(self.cell_size)

        # Initialize starting positions for pieces
        self.setup_pieces()

        # Track selected piece and position
        self.selected_piece = None
        self.selected_position = None

        #promotion vaaste
        self.promotion_piece = None
        self.promoting_pawn_position = None
        self.promotion_options = ['queen', 'bishop', 'rook', 'knight']

        # Initialize font for displaying game state
        self.font = pygame.font.Font(None, 36)

    def setup_pieces(self):
        for i in range(8):
            self.board[1][i] = ('pawn', 'black')  
            self.board[6][i] = ('pawn', 'white') 

        # Setup other pieces for black
        self.board[0][0] = self.board[0][7] = ('rook', 'black')
        self.board[0][1] = self.board[0][6] = ('knight', 'black')
        self.board[0][2] = self.board[0][5] = ('bishop', 'black')
        self.board[0][3] = ('queen', 'black')
        self.board[0][4] = ('king', 'black')

        # Setup other pieces for white
        self.board[7][0] = self.board[7][7] = ('rook', 'white')
        self.board[7][1] = self.board[7][6] = ('knight', 'white')
        self.board[7][2] = self.board[7][5] = ('bishop', 'white')
        self.board[7][3] = ('queen', 'white')
        self.board[7][4] = ('king', 'white')

    def get_basic_moves(self, piece, row, col):
        piece_type, piece_color = piece
        moves = []

        # Pawn movement logic
        if piece_type == 'pawn':
            direction = -1 if piece_color == 'white' else 1  # White moves up, black moves down
            start_row = 6 if piece_color == 'white' else 1
            new_row = row + direction

            if 0 <= new_row < 8 and self.board[new_row][col] is None:
                moves.append((new_row, col))

            if row == start_row and self.board[new_row][col] is None:
                new_row_two = row + 2 * direction
                if 0 <= new_row_two < 8 and self.board[new_row_two][col] is None:
                    moves.append((new_row_two, col))

            # Capture diagonally
            for dx in [-1, 1]:
                if 0 <= new_row < 8 and 0 <= col + dx < 8:
                    target = self.board[new_row][col + dx]
                    if target and target[1] != piece_color:
                        moves.append((new_row, col + dx))

        # Knight movement logic
        elif piece_type == 'knight':
            knight_moves = [
                (2, 1), (2, -1), (-2, 1), (-2, -1),  # Two squares horizontally
                (1, 2), (1, -2), (-1, 2), (-1, -2)   # Two squares vertically
            ]
            for dx, dy in knight_moves:
                new_row, new_col = row + dx, col + dy
                if 0 <= new_row < 8 and 0 <= new_col < 8:
                    if self.board[new_row][new_col] is None or self.board[new_row][new_col][1] != piece_color:
                        moves.append((new_row, new_col))

        # Rook movement logic
        elif piece_type == 'rook':
            for d in [-1, 1]:  # Check both directions
                for step in range(1, 8):  # Move up to 7 squares
                    new_row = row + d * step
                    if 0 <= new_row < 8:
                        if self.board[new_row][col] is None:
                            moves.append((new_row, col))  # Empty square
                        else:
                            if self.board[new_row][col][1] != piece_color:
                                moves.append((new_row, col))  # Capture
                            break  # Blocked by another piece
                    else:
                        break  # Out of bounds

            for d in [-1, 1]:  # Check left and right
                for step in range(1, 8):  # Move up to 7 squares
                    new_col = col + d * step
                    if 0 <= new_col < 8:
                        if self.board[row][new_col] is None:
                            moves.append((row, new_col))  # Empty square
                        else:
                            if self.board[row][new_col][1] != piece_color:
                                moves.append((row, new_col))  # Capture
                            break  # Blocked by another piece
                    else:
                        break 

        # Bishop movement logic
        elif piece_type == 'bishop':
            for d in [-1, 1]:  # Check diagonals
                for step in range(1, 8):
                    new_row = row + d * step
                    new_col = col + d * step
                    if 0 <= new_row < 8 and 0 <= new_col < 8:
                        if self.board[new_row][new_col] is None:
                            moves.append((new_row, new_col))  # Empty square
                        else:
                            if self.board[new_row][new_col][1] != piece_color:
                                moves.append((new_row, new_col))  # Capture
                            break  # Blocked by another piece
                    else:
                        break  # Out of bounds

            for d in [-1, 1]:  # Check the other diagonal
                for step in range(1, 8):
                    new_row = row + d * step
                    new_col = col - d * step
                    if 0 <= new_row < 8 and 0 <= new_col < 8:
                        if self.board[new_row][new_col] is None:
                            moves.append((new_row, new_col))  # Empty square
                        else:
                            if self.board[new_row][new_col][1] != piece_color:
                                moves.append((new_row, new_col))  # Capture
                            break  # Blocked by another piece
                    else:
                        break  # Out of bounds

        # Queen movement logic (combines rook and bishop)
        elif piece_type == 'queen':
            # Use rook logic
            for d in [-1, 1]:  # Check vertical
                for step in range(1, 8):
                    new_row = row + d * step
                    if 0 <= new_row < 8:
                        if self.board[new_row][col] is None:
                            moves.append((new_row, col))  # Empty square
                        else:
                            if self.board[new_row][col][1] != piece_color:
                                moves.append((new_row, col))  # Capture
                            break  # Blocked by another piece
                    else:
                        break  # Out of bounds

            for d in [-1, 1]:  # Check horizontal
                for step in range(1, 8):
                    new_col = col + d * step
                    if 0 <= new_col < 8:
                        if self.board[row][new_col] is None:
                            moves.append((row, new_col))  # Empty square
                        else:
                            if self.board[row][new_col][1] != piece_color:
                                moves.append((row, new_col))  # Capture
                            break  # Blocked by another piece
                    else:
                        break  

            # Use bishop logic
            for d in [-1, 1]:  # Check diagonal
                for step in range(1, 8):
                    new_row = row + d * step
                    new_col = col + d * step
                    if 0 <= new_row < 8 and 0 <= new_col < 8:
                        if self.board[new_row][new_col] is None:
                            moves.append((new_row, new_col))  # Empty square
                        else:
                            if self.board[new_row][new_col][1] != piece_color:
                                moves.append((new_row, new_col))  # Capture
                            break  # Blocked by another piece
                    else:
                        break  # Out of bounds

            for d in [-1, 1]:  # Check the other diagonal
                for step in range(1, 8):
                    new_row = row + d * step
                    new_col = col - d * step
                    if 0 <= new_row < 8 and 0 <= new_col < 8:
                        if self.board[new_row][new_col] is None:
                            moves.append((new_row, new_col))  # Empty square
                        else:
                            if self.board[new_row][new_col][1] != piece_color:
                                moves.append((new_row, new_col))  # Capture
                            break  # Blocked by another piece
                    else:
                        break  # Out of bounds

        # King movement logic
        elif piece_type == 'king':
            king_moves = [
                (1, 0), (-1, 0), (0, 1), (0, -1),
                (1, 1), (1, -1), (-1, 1), (-1, -1)
            ]
            for dx, dy in king_moves:
                new_row, new_col = row + dx, col + dy
                if 0 <= new_row < 8 and 0 <= new_col < 8:
                    if self.board[new_row][new_col] is None or self.board[new_row][new_col][1] != piece_color:
                        moves.append((new_row, new_col))

        return moves

    def highlight_moves(self, piece, row, col):
        #Calculate valid moves for the selected piece.
        # Get basic moves first
        moves = self.get_basic_moves(piece, row, col)
        
        # Filter out moves that would put own king in check
        legal_moves = []
        for move_row, move_col in moves:
            if self.is_valid_move(piece, row, col, move_row, move_col):
                legal_moves.append((move_row, move_col))

        # Add check for pawn promotion
        if piece[0] == 'pawn' and ((piece[1] == 'white' and row == 0) or (piece[1] == 'black' and row == 7)):
            self.promoting_pawn_position = (row, col)
            return []  # Temporarily disable normal moves for the pawn

        return legal_moves

    def is_valid_move(self, piece, from_row, from_col, to_row, to_col):
        """Check if a move is valid (doesn't put own king in check)."""
        # Store original state
        original_target = self.board[to_row][to_col]
        original_piece = self.board[from_row][from_col]
        
        # Make the move temporarily
        self.board[to_row][to_col] = piece
        self.board[from_row][from_col] = None
        
        # Check if this move puts own king in check
        piece_color = piece[1]
        king_in_check = self.is_king_in_check(piece_color)
        
        # Restore original state
        self.board[from_row][from_col] = original_piece
        self.board[to_row][to_col] = original_target
        
        return not king_in_check

    def get_all_legal_moves(self, color):
        """Get all legal moves for a given color."""
        legal_moves = []
        
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece[1] == color:
                    # Get all possible moves for this piece
                    possible_moves = self.get_basic_moves(piece, row, col)
                    
                    # Filter out moves that would put king in check
                    for move_row, move_col in possible_moves:
                        if self.is_valid_move(piece, row, col, move_row, move_col):
                            legal_moves.append((row, col, move_row, move_col))
        
        return legal_moves

    def is_checkmate(self, color):
        """Check if the given color is in checkmate."""
        # First check if king is in check
        if not self.is_king_in_check(color):
            return False
        
        # Then check if there are any legal moves
        legal_moves = self.get_all_legal_moves(color)
        return len(legal_moves) == 0

    def is_stalemate(self, color):
        """Check if the given color is in stalemate (no legal moves but not in check)."""
        # First check if king is NOT in check
        if self.is_king_in_check(color):
            return False
        
        # Then check if there are any legal moves
        legal_moves = self.get_all_legal_moves(color)
        return len(legal_moves) == 0

    def is_draw(self):
        """Check for various draw conditions."""
        current_color = self.current_turn
        
        # Check for stalemate
        if self.is_stalemate(current_color):
            return True
        
        # Check for insufficient material (only kings left)
        white_pieces = []
        black_pieces = []
        
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    if piece[1] == 'white':
                        white_pieces.append(piece[0])
                    else:
                        black_pieces.append(piece[0])
        
        # If only kings remain, it's a draw
        if len(white_pieces) == 1 and len(black_pieces) == 1:
            if white_pieces[0] == 'king' and black_pieces[0] == 'king':
                return True
        
        # Check for king vs king and bishop/knight
        if len(white_pieces) == 2 and len(black_pieces) == 1:
            if 'king' in white_pieces and ('bishop' in white_pieces or 'knight' in white_pieces):
                if black_pieces[0] == 'king':
                    return True
        
        if len(black_pieces) == 2 and len(white_pieces) == 1:
            if 'king' in black_pieces and ('bishop' in black_pieces or 'knight' in black_pieces):
                if white_pieces[0] == 'king':
                    return True
        
        return False

    def check_game_state(self):
        """Check the current game state and update game_over and game_result."""
        current_color = self.current_turn
        
        if self.is_checkmate(current_color):
            self.game_over = True
            self.game_result = 'checkmate'
            return
        
        if self.is_draw():
            self.game_over = True
            self.game_result = 'draw'
            return

    def draw_game_state_message(self):
        """Draw game state messages (checkmate, draw, check)."""
        if self.game_over:
            if self.game_result == 'checkmate':
                winner = 'Black' if self.current_turn == 'white' else 'White'
                text = f"{winner} wins by checkmate!"
                color = (255, 0, 0)  # Red
            elif self.game_result == 'draw':
                text = "Game is a draw!"
                color = (0, 0, 255)  # Blue
            
            # Add restart instruction
            restart_text = "Press R to restart"
            restart_surface = self.font.render(restart_text, True, (100, 100, 100))
            restart_rect = restart_surface.get_rect()
            restart_rect.center = (self.width // 2, 60)
            self.screen.blit(restart_surface, restart_rect)
        else:
            # Check if current player is in check
            if self.is_king_in_check(self.current_turn):
                text = f"{self.current_turn.capitalize()} is in check!"
                color = (255, 165, 0)  # Orange
            else:
                text = f"{self.current_turn.capitalize()}'s turn"
                color = (0, 0, 0)  # Black
        
        # Render the text
        text_surface = self.font.render(text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.center = (self.width // 2, 30)  # Position at top center
        
        # Draw background rectangle
        bg_rect = pygame.Rect(text_rect.x - 10, text_rect.y - 5, text_rect.width + 20, text_rect.height + 10)
        pygame.draw.rect(self.screen, (255, 255, 255), bg_rect)
        pygame.draw.rect(self.screen, color, bg_rect, 2)
        
        # Draw the text
        self.screen.blit(text_surface, text_rect)

    def draw_board(self):
        """Draw the chessboard and the pieces."""
        for row in range(8):
            for col in range(8):
                color = self.WHITE if (row + col) % 2 == 0 else self.BLACK
                pygame.draw.rect(self.screen, color, 
                                 (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size))

                # Highlight the square if it's a valid move
                if self.selected_piece and hasattr(self, 'selected_row') and hasattr(self, 'selected_col'):
                    if (row, col) in self.highlight_moves(self.selected_piece, self.selected_row, self.selected_col):
                        pygame.draw.rect(self.screen, (0, 255, 0, 128),
                                         (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size))

                # Draw pieces on the board
                piece = self.board[row][col]
                if piece:
                    piece_type, piece_color = piece
                    self.piece_manager.draw_piece(self.screen, piece_type, piece_color, col, row)

    def draw_promotion_popup(self, promotion_position, current_turn, white_pieces, black_pieces):
        """Draws a promotion popup for white and black pawns, positioning options and handling clicks."""
        row, col = promotion_position
        cell_size = self.cell_size
        popup_piece_size = int(cell_size * 0.8)  # Size of the piece images
        padding = int(cell_size * 0.1)  # Padding

        # Determine the pieces available for promotion based on the current turn
        pieces = white_pieces if current_turn == 'white' else black_pieces

        # Store the positions of the promotion options
        self.promotion_option_rects = []

        # Adjust position based on the current turn
        if current_turn == 'white':
            start_row = row + 1  # Place options below the promotion row
            if start_row + 4 > 7:  # Ensure it stays within the board bounds
                start_row = 7 - 4  # Adjust to fit options
        else:
            start_row = row - 4  # Place options above the promotion row
            if start_row < 0:  # Adjust if it goes out of bounds
                start_row = 0

        # Draw the promotion options on different blocks (cells)
        for i, piece_image in enumerate(pieces):
            option_row = start_row + i
            popup_x = col * cell_size + padding  # X position (same for all pieces in this column)
            popup_y = option_row * cell_size + padding  # Y position (adjusted by row for each piece)

            # Draw the piece option in the popup
            self.screen.blit(pygame.transform.scale(piece_image, (popup_piece_size, popup_piece_size)), (popup_x, popup_y))

            # Store the position (rect) for each promotion option for click detection
            rect = pygame.Rect(popup_x, popup_y, popup_piece_size, popup_piece_size)
            self.promotion_option_rects.append(rect)

    def is_in_promotion_popup(self, mouse_x, mouse_y, promotion_position, current_turn):
        """Check if the mouse is within the bounds of the promotion popup."""
        row, col = promotion_position
        tile_size = self.cell_size

        if current_turn == 'white':
            popup_x = col * tile_size + tile_size // 2  # Center the popup relative to the column
            popup_y = (row + 1) * tile_size  # Position for white dropdown
        else:
            popup_x = col * tile_size + tile_size // 2  # Center the popup relative to the column
            popup_y = (row - 4) * tile_size  # Position for black dropup
        
        popup_width = tile_size
        popup_height = tile_size * 4  # Space for 4 pieces

        return popup_x <= mouse_x < popup_x + popup_width and popup_y <= mouse_y < popup_y + popup_height

    def handle_promotion_selection(self, mouse_x, mouse_y, promotion_position, current_turn):
        """Handle the promotion piece selection based on mouse click."""
        tile_size = self.cell_size

        # Adjust index based on current turn
        if current_turn == 'white':
            index = (mouse_y - ((promotion_position[0] + 1) * tile_size)) // tile_size
        else:
            index = (mouse_y - ((promotion_position[0] - 4) * tile_size)) // tile_size

        if 0 <= index < 4:  # Ensure the index is within the valid range
            if current_turn == 'white':
                return ('queen', 'white') if index == 0 else ('rook', 'white') if index == 1 else ('knight', 'white') if index == 2 else ('bishop', 'white')
            else:
                return ('queen', 'black') if index == 0 else ('rook', 'black') if index == 1 else ('knight', 'black') if index == 2 else ('bishop', 'black')
        return None  # Return None if index is out of bounds

    def is_king_in_check(self, color):
        """Check if the king of the specified color is in check."""
        # Find the king's position
        king_pos = None
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece[0] == 'king' and piece[1] == color:
                    king_pos = (row, col)
                    break
            if king_pos:
                break

        # Check for threats from opponent's pieces
        opponent_color = 'black' if color == 'white' else 'white'
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece[1] == opponent_color:
                    moves = self.get_basic_moves(piece, row, col)  # Get potential moves for opponent piece
                    if king_pos in moves:  # If any opponent piece can move to the king's position
                        return True  # The king is in check

        return False  # The king is safe

    def run(self):
        """Main game loop."""
        selected_piece = None
        selected_row = None
        selected_col = None
        self.current_turn = 'white'  # White starts first
        promoting_pawn = False
        promotion_position = None

        # Load images for promotion options for both white and black
        white_pieces = [
            pygame.image.load('images/white_queen.png'), 
            pygame.image.load('images/white_rook.png'), 
            pygame.image.load('images/white_knight.png'), 
            pygame.image.load('images/white_bishop.png')
        ]
        black_pieces = [
            pygame.image.load('images/black_queen.png'), 
            pygame.image.load('images/black_rook.png'), 
            pygame.image.load('images/black_knight.png'), 
            pygame.image.load('images/black_bishop.png')
        ]

        while True:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()

                # Handle restart with R key
                if event.type == KEYDOWN:
                    if event.key == K_r:
                        # Reset the game
                        self.__init__(self.width, self.height)
                        return

                # Only handle moves if game is not over
                if not self.game_over:
                    if event.type == MOUSEBUTTONDOWN:
                        mouse_x, mouse_y = event.pos
                        col = mouse_x // self.cell_size
                        row = mouse_y // self.cell_size

                        # Handle pawn promotion selection
                        if promoting_pawn:
                            if self.is_in_promotion_popup(mouse_x, mouse_y, promotion_position, self.current_turn):
                                promoted_piece = self.handle_promotion_selection(mouse_x, mouse_y, promotion_position, self.current_turn)
                                if promoted_piece:
                                    # Replace the pawn with the promoted piece
                                    self.board[promotion_position[0]][promotion_position[1]] = promoted_piece
                                    promoting_pawn = False  # Reset promotion state
                                    self.current_turn = 'black' if self.current_turn == 'white' else 'white'  # Switch turn
                                    # Check game state after promotion
                                    self.check_game_state()
                            continue  # Skip other logic if promoting

                        # If a piece is already selected
                        if selected_piece is not None:
                            if (row, col) in self.highlight_moves(selected_piece, selected_row, selected_col):  # Move piece
                                # Move the piece
                                self.board[row][col] = selected_piece  # Place the piece in the new position
                                self.board[selected_row][selected_col] = None  # Remove it from the old position

                                # Check for pawn promotion
                                if selected_piece[0] == 'pawn' and (row == 0 or row == 7):
                                    promoting_pawn = True
                                    promotion_position = (row, col)
                                    selected_piece = None  # Deselect to handle promotion properly
                                else:
                                    # Switch turn after a move if not in promotion
                                    selected_piece = None  # Clear the selection after move
                                    self.selected_piece = None  # Clear instance variable
                                    self.current_turn = 'black' if self.current_turn == 'white' else 'white'
                                    # Check game state after move
                                    self.check_game_state()
                            else:
                                # Deselect the piece if the click is not a valid move
                                selected_piece = None  # Deselect if it's not a valid move
                                self.selected_piece = None  # Clear instance variable

                        # If no piece is selected, try to select a piece
                        else:
                            piece = self.board[row][col]
                            if piece and piece[1] == self.current_turn:  # Check if it's the current player's piece
                                selected_piece = piece
                                selected_row, selected_col = row, col
                                # Update instance variables for highlighting
                                self.selected_piece = piece
                                self.selected_row = row
                                self.selected_col = col

            # Fill the screen with white color
            self.screen.fill(self.WHITE)

            # Draw the chess board
            self.draw_board()

            # Highlight valid moves if a piece is selected
            if selected_piece:
                moves = self.highlight_moves(selected_piece, selected_row, selected_col)
                for move in moves:
                    pygame.draw.rect(self.screen, (0, 255, 0), (move[1] * self.cell_size, move[0] * self.cell_size, self.cell_size, self.cell_size), 3)

            # Draw promotion popup if a pawn is being promoted
            if promoting_pawn:
                self.draw_promotion_popup(promotion_position, self.current_turn, white_pieces, black_pieces)

            # Draw game state message
            self.draw_game_state_message()

            # Update the display
            pygame.display.update()





# Create a ChessBoard instance and run the game
if __name__ == "__main__":
    chess_board = ChessBoard(640, 640)

    chess_board.run()