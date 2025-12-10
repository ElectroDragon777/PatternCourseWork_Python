# A warning, I may have overdone it with the comments and the details, sorry! ID: 2504977
# -- Non-Challenge Part is on Github as well!
# Important imports!
# -- I-1. Regular Part's Imports:
from graphix import *
import math

# -- I-2. Challenge Part's Imports:
import time 
import random

# ====== 1. Global/Constant Values ======
# [Like in Clickteam Fusion, means - values that can be used anywhere,
# -- but declared either at the start of the application or, in this case - the start of the code!]

# -- 1-1. Patch-related constants:
BLANK_TILE_COLOUR = "white"
PATCH_SIZE_PX = 100
POLYGON_FRAGMENT_SIZE = 20
CIRCLE_RADIUS = 10

# -- 1-2. Animation constants:
ANIMATION_FRAME_DELAY_S = 0.005 
MOVEMENT_ANIMATION_FRAMES = 20

# ====== 2. The Core Functioning ======
# -- 2-1. (Frame I) The Main part, controlling everything! 
def main():
    # M-1. Receiving Inputs, Window Setup and determining the final position of the blank tile is fixed to the bottom-right corner: 
    patch_pattern_size, selection_of_colours = input_section() 
    window_size = patch_pattern_size * PATCH_SIZE_PX
    window = Window("Patch-y Coursework -- Sliding Puzzle Addition Version", window_size, window_size)
    blank_tile_original_position = (patch_pattern_size - 1, patch_pattern_size - 1)

    # M-2. Challenge Preparation:
    # -- After I draw the Pattern 9-7-7 (A-9, P-7, F-7):
    # ---- I save the patterns' positions, colours and indexes for the Challenge!
    # ---- Also, I calculate the winning condition based on pattern and colour! And we start the challenge after that!
    patch_grid_state = draw_patches_in_the_window(window, patch_pattern_size, selection_of_colours)      
    initial_win_key = create_full_win_key(patch_pattern_size, patch_grid_state, blank_tile_original_position)
    
    challenge_sliding_puzzle_execution(window, patch_pattern_size, PATCH_SIZE_PX, patch_grid_state, blank_tile_original_position, initial_win_key)

    # Game ends when we say "No more retries for today, have a great day"!
    print("~~ I hope you enjoyed the game (and the coursework, generally)! Goodbye! ~~")
    window.close()
    
# -- 2-2. The Challenge itself, its setup and shuffles are here! (Note: The Undraw used to be a full code, now a function!)
def challenge_sliding_puzzle_execution(window, patch_pattern_size, PATCH_SIZE_PX, patch_grid_state, blank_tile_original_position, initial_win_key):
    print("Click anywhere on the window to start the Challenge! [It removes the bottom-right patch]!")
    window.get_mouse() 

    # (2-2)-1. Extracting the blank tile's positioning and undraws the tile!
    # -- [We need the free space, would not make sense to overdraw it!] 
    blank_row_index, blank_column_index = blank_tile_original_position
    undraw_patch(blank_row_index, blank_column_index, patch_grid_state)
    
    # (2-2)-2. Drawing the empty patch with white filling! [I thought making an empty one would help with the clicking part!]
    # -- Updating the blank tile's positioning every game, not to bug out, in the while below (every time) and out (first time)!
    top_left_point = Point(blank_column_index * PATCH_SIZE_PX, blank_row_index * PATCH_SIZE_PX)
    blank_rect = draw_blank_patch(window, top_left_point, BLANK_TILE_COLOUR, PATCH_SIZE_PX, True)[0] 
    current_blank_tile_position = blank_tile_original_position 
    patch_grid_state[current_blank_tile_position] = [[blank_rect], 'BLANK', BLANK_TILE_COLOUR]
    
    is_challenge_playing = True
    while (is_challenge_playing):
        current_blank_tile_position = blank_tile_original_position 
        
        # W-1. I hereby request your amount of shuffles, please! [I need them. Then it does the shuffles and the user can play!]
        shuffle_count = input_shuffle_count()
        current_blank_tile_position = shuffle_patches(window, shuffle_count, patch_pattern_size, PATCH_SIZE_PX, patch_grid_state, current_blank_tile_position)

        # W-2. Enjoy the gameplay! When it is over, it gets the blank's position and if you want to play again, if not, stop!
        play_again, current_blank_tile_position = gameplay(window, patch_pattern_size, PATCH_SIZE_PX, patch_grid_state, current_blank_tile_position, initial_win_key)    
        if (not play_again):
            is_challenge_playing = False # End the outer loop and close the window!


# ====== 3. Inputs ======
# -- 3-1. Related to 2-1, the Main - inputs, separated in two subs, each asking for either colour or size!
def input_section():
    patch_pattern_size = input_size()
    selection_of_colours = input_colours()
    return patch_pattern_size, selection_of_colours
    
def input_size():
    list_allowed_sizes = [5,7,9]
    is_input_valid = False
    print(f' --- Allowed sizes: {list_allowed_sizes} --- ')
    
    while (not is_input_valid):
        size_input = input("What size will the patch pattern be? [Note, it is a square, if input is 5, it will be 5x5 patches!] N: ")
        if (not size_input.isdigit()):
            print(f'Sorry, but \"{size_input}\" is not a number!')
        elif (int(size_input) not in list_allowed_sizes):
            print(f'Sorry, but \"{size_input}\" is out of the allowed sizes!')
        else:   
            is_input_valid = True
            
    print("================ Keep going! ================\n")
    return int(size_input) 

def input_colours():
    permitted_colours = ["red", "blue", "green", "pink", "orange", "purple"]
    # Edit: Dictionary was too complicated. Special thanks for the realisation. My mind tends to overcomplicate at times.
    # -- It is a list now! Since we need three colours, repeats till after the counter reaches 3, and kicks us out of the loop.
    # -- Must be unique, no colour shall be repeated, we have the high ground!
    selection_of_colours = []
    colour_counter = 1
    print(f' --- Permitted colours: {permitted_colours} || Note: You can enter even ALL CAPS, the checks are done after lowercasing it! --- ')
    
    while colour_counter <= 3:
        colour_input = input(f'What colour do you want to add in for Patch {colour_counter}? C: ').lower().strip()
        
        if (colour_input.isdigit()):
            print(f'Sorry, but \"{colour_input}\" is not a word, it is either a symbol or a digit, try again!')
        elif (colour_input in selection_of_colours):
            print(f'You have already mentioned the colour \"{colour_input}\"! Try again!')
        elif (colour_input in permitted_colours):
            selection_of_colours.append(colour_input)
            colour_counter += 1
        else:
            print(f'Sorry, but \"{colour_input}\" is not one of the permitted colours, try again!')
    
    return selection_of_colours
    
# -- 3-2. The shuffling part, related to [(2-2)-2]-(W-1). [The Challenge's while loop!]
def input_shuffle_count():
    while (True):
        count = input("How many shuffles of our tiles you would like to be made? N: ")
        if (not count.isdigit()):
            print("Sorry, but it is not a number! Try again!")
        elif (int(count) < 1):
            print("Please enter a positive number of moves! (N > 0)")
        else:
            return int(count)


# ====== 4. Challenge Logic ======
# -- 4-1. Shuffling! (Returns the final blank tile position after shuffling, so it can move properly, else,
# ---- it just grips the top-left 20x20 of the 100x100 patch on the bottom right and it looks weird.) No reverse movements.
def shuffle_patches(window, shuffle_count, patch_pattern_size, PATCH_SIZE_PX, patch_grid_state, current_blank_tile_position):
    print(f"Shuffling {shuffle_count} times... Please, be patient, the project is on no budget...")
    
    # (4-1)-1. Tracks the blank's position before the previous move. Set to none to avoid the 20x20 case when it happened.
    last_blank_position = None 
    
    for _ in range(shuffle_count):
        valid_moves = get_neighbours(patch_pattern_size, current_blank_tile_position)
        
        # S-1. I had to make this because the movements cancel each other a lot, so I remove the reversal, to focus on another one.
        if ((len(valid_moves) > 1) and (last_blank_position is not None) and (last_blank_position in valid_moves)):
            valid_moves.remove(last_blank_position)
        # S-2. I managed to break my work somehow, so I made a filter check - if no moves left, re-enable the last one to keep it going.
        # -- Edit: Turns out, I subconsciously have written the wrong length earlier. Still keeping the check!
        if (not valid_moves):
            valid_moves = get_neighbours(patch_pattern_size, current_blank_tile_position)
            if not valid_moves:
                print("No valid moves found, stopping shuffle. The shuffles have somehow been broken hard enough...")
                break
        
        # S-3. Chooses a move, random.choice() is basically random.random() for lists! I (tried) wanted it simple,
        # -- rather than make random() or randint() and check, it works as a simple one-line!
        move_to_tile_pos = random.choice(valid_moves)
        
        # S-4. Update blank's position, animate movement and update
        last_blank_position = current_blank_tile_position 
        
        # Animate the move and update the state
        current_blank_tile_position = animate_and_move(window, move_to_tile_pos, current_blank_tile_position, PATCH_SIZE_PX, patch_grid_state)
        window.flush() 
        
    return current_blank_tile_position

# -- 4-2. The Main Gameplay, you click where you should, it moves where it should!
# ---- I made it return a tuple: (True (if you want to re-shuffle), final blank_tile_position).
def gameplay(window, patch_pattern_size, PATCH_SIZE_PX, patch_grid_state, current_blank_tile_position, initial_win_key):   
    is_challenge_playing = True
    while is_challenge_playing:
        print("Click a neighbouring tile to move it!")
        click_point = window.get_mouse()
        
        clicked_column_index = click_point.x // PATCH_SIZE_PX
        clicked_row_index = click_point.y // PATCH_SIZE_PX
        clicked_position = (clicked_row_index, clicked_column_index)
        
        if (clicked_position in get_neighbours(patch_pattern_size, current_blank_tile_position)):
            # I-1. Animate and update state, getting the new blank position, check for win condition:
            current_blank_tile_position = animate_and_move(window, clicked_position, current_blank_tile_position, PATCH_SIZE_PX, patch_grid_state)
            current_state = get_current_full_key(patch_pattern_size, patch_grid_state)
            
            if current_state == initial_win_key:
                print("Well done! Puzzle solved!")            
                play_again = input("Would you like to play again? (If Yes, write 'y'): ").lower().strip()
                if play_again == 'y':
                    # Return True and the final blank ID (which is the solved position)
                    return True, current_blank_tile_position 
                else:
                    return False, current_blank_tile_position # Won and wants to quit        
        elif (not ((0 <= clicked_row_index < patch_pattern_size) and (0 <= clicked_column_index < patch_pattern_size))):
            print("You have to click inside the box!")
        else:
            print(f'That tile ({clicked_row_index}, {clicked_column_index}) is not a neighbour of the blank spot! Click another tile!')
    
    return False, current_blank_tile_position

# -- 4-3. Animates the tile movement and performs the state swap, and returns the new position of the blank tile.
def animate_and_move(window, from_position, to_position, PATCH_SIZE_PX, patch_grid_state): 
    moved_tile_data = patch_grid_state[from_position]
    
    # A-1. I calculate movement_direction_x, movement_direction_y, it is said movement to be smooth;
    # -- So, should it not be animated with frames and small sleep time? Also, getting the constant values for that!
    from_row, from_column = from_position
    to_row, to_column = to_position
    movement_direction_x = (to_column - from_column) * PATCH_SIZE_PX
    movement_direction_y = (to_row - from_row) * PATCH_SIZE_PX
    num_frames = MOVEMENT_ANIMATION_FRAMES
    sleep_time = ANIMATION_FRAME_DELAY_S
    
    # -- I wanted to name obj object, but it flashed like a list would (different colour), so I had to leave it obj.
    for _ in range(num_frames):
        for obj in moved_tile_data[0]:
            obj.move(movement_direction_x // num_frames, movement_direction_y // num_frames)
        window.flush()
        time.sleep(sleep_time)

    # A-2. Move the white blank rectangle and then move it to the now-free spot!
    blank_tile_data = patch_grid_state[to_position]
    blank_obj = blank_tile_data[0][0] 
    blank_obj.move(-movement_direction_x, -movement_direction_y)

    # A-3. Update with Swapped Positions! (Important, I forgot to do it once)
    patch_grid_state[to_position] = moved_tile_data
    patch_grid_state[from_position] = blank_tile_data
    
    return from_position

# -- 4-4. Getting the neighbouring tiles, and it returns a list(row, column) positions for tiles siding to the blank tile.
def get_neighbours(patch_pattern_size, current_blank_tile_position):
    blank_row_index, blank_column_index = current_blank_tile_position
    neighbours = []
    
    # -- Note, it is (row, column), so, it is Up-Down-Left-Right!
    possible_moves = [(-1, 0), (1, 0), (0, -1), (0, 1)] 
    
    for delta_row, delta_column in possible_moves:
        neighbour_row, neighbour_column = blank_row_index + delta_row, blank_column_index + delta_column
        
        # N-1. Boundary checks (I have to prevent it from leaving the window!) If within the boundary, adds as a neighbour!
        if ((0 <= neighbour_row < patch_pattern_size) and (0 <= neighbour_column < patch_pattern_size)):
            if ((neighbour_row, neighbour_column) != current_blank_tile_position):
                neighbours.append((neighbour_row, neighbour_column))
                
    return neighbours

# -- 4-5. Undrawing all graphic objects for a patch at a given (row, col). Calling back to (2-2)-1.
def undraw_patch(row, column, patch_grid_state):
    if (row, column) in patch_grid_state:
        for obj in patch_grid_state[(row, column)][0]:
            obj.undraw()

# ====== 5. Win Condition (Depending on Pattern + Colour) ======
# -- Fun fact: Once it was only reliant on Colour, which made some ridiculous wins by doing nothing. Like Luigi.
# -- 5-1. Calculating what is the winning position/key (if a gamer, key) - a tuple(pattern_id, colour) for all positions!
def create_full_win_key(patch_pattern_size, initial_config, blank_tile_original_position):
    win_key = []
    
    for row in range(patch_pattern_size):
        for column in range(patch_pattern_size):
            pos = (row, column)
            
            if pos == blank_tile_original_position:
                # The Required state to win...
                win_key.append(('BLANK', BLANK_TILE_COLOUR))
            else:
                # data[1] is design_first_letter ('F', 'P', or 'B'), data[2] is patch_fill_colour!
                data = initial_config[pos]  
                win_key.append((data[1], data[2])) 
                
    return tuple(win_key)

# 5-2. Generates a tuple representing the current state based on the (pattern_id, colour) at each position.
def get_current_full_key(patch_pattern_size, patch_grid_state):
    current_key = []
    
    for row in range(patch_pattern_size):
        for column in range(patch_pattern_size):
            pos = (row, column)
            data = patch_grid_state[pos]
            
            # data[1] is design_first_letter, data[2] is colour
            current_key.append((data[1], data[2]))
                
    return tuple(current_key)


# ====== 6. Drawing and Other less significant functions, either used less or just, not as significant. ======
# -- 6-1. Draws all patches in the window in Pattern 9-7-7 and returns the starting patch_grid_state, used for the Challenge!
def draw_patches_in_the_window(window, patch_pattern_size, selection_of_colours):
    patch_grid_state = {}

    # -- D-1. Determining where Colour 1 ends and where Colour 3 starts!
    # ---- If 500/700/900/1100/..., it gets 250 for 500, which is set for 200 (inc.) to be the last C1 and 300 - for C2, and etc.
    colour_border_ending_top_left, colour_border_starting_bottom_right = rounding_to_lower_and_higher_hundred_for_colour_limits(window)   
    
    # Note, you will see True/False, it is for should_draw_now value - just to be stored and not immediately drawn (skips the draw() function), else I cannot move them anymore, I tried.
    # -- It draws right before storing them for the Challenge!
    # Antepenultimate Pattern (9):
    for row_index in range(patch_pattern_size):
        current_y_coordinate = row_index * PATCH_SIZE_PX
        is_top_row_or_bottom_row_group = pattern_replacement_determining(window, current_y_coordinate, PATCH_SIZE_PX)
        
        for column_index in range(patch_pattern_size):
            current_x_coordinate = column_index * PATCH_SIZE_PX
            chosen_patch_colour = colour_selector(selection_of_colours, current_x_coordinate, current_y_coordinate, colour_border_ending_top_left, colour_border_starting_bottom_right)
            
            patch_objects = []
            design_first_letter = '' 

            if (current_x_coordinate % (2 * PATCH_SIZE_PX) == 0):
                # Final Pattern (7):
                patch_objects = draw_patch_final_digit_of_ID(window, current_x_coordinate, current_y_coordinate, chosen_patch_colour, PATCH_SIZE_PX, False) 
                design_first_letter = 'F'
            elif (is_top_row_or_bottom_row_group == True):
                # Blank Pattern, replacing the Penultimate if on top/bottom even column number:
                top_left_point = Point(int(current_x_coordinate), int(current_y_coordinate))
                patch_objects = draw_blank_patch(window, top_left_point, chosen_patch_colour, PATCH_SIZE_PX, False) 
                design_first_letter = 'B'
            else:
                # Penultimate Pattern (7):
                patch_objects = draw_patch_penultimate_digit_of_ID(window, current_x_coordinate, current_y_coordinate, chosen_patch_colour, PATCH_SIZE_PX, False) 
                design_first_letter = 'P'

            # Update, since the Challenge is included, I had to move the draw() out of the patterns themselves and add it to
            # -- the patch_objects[] list, which resets every column, to ensure only one at a time is drawn, we need individual
            # -- objects, not one big object! It is obj, and not object, same reasoning as in (4-3)-(A-1).
            # Also added to the dictionary to store every position and its traits - coordinates (indexes), the object, the
            # -- first letter and its colour (they determine the win condition, you know?)
            for obj in patch_objects:
                obj.draw(window)
                
            patch_grid_state[(row_index, column_index)] = [patch_objects, design_first_letter, chosen_patch_colour]
            
    return patch_grid_state

# -- 6-2. Chooses the current pattern cycled in's colour, depending on its position! Good luck.
def colour_selector(selection_of_colours, current_x_coordinate, current_y_coordinate, colour_border_ending_top_left, colour_border_starting_bottom_right):
    is_topleft_or_bottomright_quadrant = (((current_x_coordinate < colour_border_ending_top_left) and (current_y_coordinate < colour_border_ending_top_left)) \
                                          or ((current_x_coordinate > colour_border_starting_bottom_right) and (current_y_coordinate > colour_border_starting_bottom_right)))
    is_topright_or_bottomleft_quadrant = (((current_x_coordinate > colour_border_ending_top_left) and (current_y_coordinate < colour_border_ending_top_left)) \
                                          or ((current_x_coordinate < colour_border_starting_bottom_right) and (current_y_coordinate > colour_border_starting_bottom_right)))
    
    if (is_topleft_or_bottomright_quadrant == True):
        colour_choice = selection_of_colours[0]
    elif (is_topright_or_bottomleft_quadrant == True):
        colour_choice = selection_of_colours[2]
    else:
        # The Middle Colour!
        colour_choice = selection_of_colours[1]
    
    return colour_choice
        
# -- 6-3. Flashback to (6-1)-(D-1) - The limits for top/bottom-left (max X) and top/bottom-right(min X), taking the window width!
def rounding_to_lower_and_higher_hundred_for_colour_limits(window):
    # If 500/700..., 250/350, which is rounded to 200, 300 and 300, 400, for the limits!
    # -- I had to divide by 2*PATCH_SIZE_PX and multiply by PATCH_SIZE_PX to ensure it always gets it accurate, it broke earlier!
    top_left_maximum_x_to_a_hundred = math.floor(window.width // (2 * PATCH_SIZE_PX)) * PATCH_SIZE_PX
    bottom_right_minimum_x_to_a_hundred = math.ceil(window.width // (2 * PATCH_SIZE_PX)) * PATCH_SIZE_PX
    
    return top_left_maximum_x_to_a_hundred, bottom_right_minimum_x_to_a_hundred
    
# -- 6-4. If top/bottom row, where necessary, replace Penultimate with Blank!
def pattern_replacement_determining(window, current_y_coordinate, PATCH_SIZE_PX):
    is_top_row_or_bottom_row_group = False
    if ((current_y_coordinate == 0) or (window.height - current_y_coordinate == PATCH_SIZE_PX)):
        is_top_row_or_bottom_row_group = True

    return is_top_row_or_bottom_row_group
    
# -- 6-5. Patch Drawing! (Penultimate and Final)
# -- (6-5)-1. Penultimate (P) (7):
# ---- (6-5)-(1-1). Draws the pattern; Switches between selected colour and white, there is a check for if it should be white!
def draw_patch_penultimate_digit_of_ID(window, start_x_coordinate, start_y_coordinate, colour_filling, PATCH_SIZE_PX, should_draw_now):
    patch_objects = []
    
    # Using the new constant name
    fragment_size = POLYGON_FRAGMENT_SIZE 
    
    for patch_y_position in range(start_y_coordinate + 10, start_y_coordinate + PATCH_SIZE_PX + 10, fragment_size):
        for patch_x_position in range(start_x_coordinate, start_x_coordinate + PATCH_SIZE_PX, fragment_size):
            points = establish_polygon_points(patch_x_position, patch_y_position, fragment_size)
            chevron_top = Polygon(points)
            
            is_white_patch = ((patch_x_position == start_x_coordinate + fragment_size or patch_x_position == start_x_coordinate + 3 * fragment_size) \
                              and (patch_y_position >= start_y_coordinate + PATCH_SIZE_PX + 10 and patch_y_position <= start_y_coordinate + 3 * PATCH_SIZE_PX + 10))           
            if (is_white_patch):
                chevron_top.fill_colour = 'white'
                chevron_top.outline_colour = 'white' 
            else:
                chevron_top.fill_colour = colour_filling
                chevron_top.outline_colour = colour_filling
                
            if should_draw_now:
                chevron_top.draw(window)
                
            patch_objects.append(chevron_top)
            
    return patch_objects

# ---- (6-5)-(1-2). The Chevrons are polygons, and I need the points to draw every single one. That is a sub-function
# ------ to keep the main one tidy! Returning a list of points, because Polygon uses lists to draw points!
def establish_polygon_points(patch_x_position, patch_y_position, fragment_size):
    top_left_point = Point(patch_x_position, patch_y_position)
    top_middle_point = Point(patch_x_position + fragment_size // 2, patch_y_position - fragment_size // 2)
    top_right_point = Point(patch_x_position + fragment_size, patch_y_position)
    bottom_right_point = Point(patch_x_position + fragment_size, patch_y_position + fragment_size // 2)
    bottom_middle_point = Point(patch_x_position + fragment_size // 2, patch_y_position)
    bottom_left_point = Point(patch_x_position,  patch_y_position + fragment_size // 2)
    
    return [top_left_point, top_middle_point, top_right_point, bottom_right_point, bottom_middle_point, bottom_left_point]
    

# -- (6-5)-2. Final (F) (7):
# ---- Draws the pattern; Switches between selected colour and white, there is a check for if it should be white!
def draw_patch_final_digit_of_ID(window, start_x_coordinate, start_y_coordinate, colour_filling, PATCH_SIZE_PX, should_draw_now):    
    radius = CIRCLE_RADIUS
    circle_outline_colour = colour_filling
    patch_objects = []
    
    for center_y in range(start_y_coordinate + radius, start_y_coordinate + PATCH_SIZE_PX, 2 * radius):
        # -- Fix: Every even (odd-indexed) row it would start with white and not the filling colour!
        # ---- Calculating the Y-offset from the patch's starting point will keep the colour-fill constant!
        # ---- Enhanced: Check for center_y % (4 * radius) == (3 * radius); Center is start + 10, 3rd, 7th radiuses are white.
        y_offset_from_start = center_y - start_y_coordinate
           
        if (((y_offset_from_start // radius) % 4) == 3):
            circle_fill_colour = "white"
        else:
            circle_fill_colour = circle_outline_colour
            
        for center_x in range(start_x_coordinate + radius, start_x_coordinate + PATCH_SIZE_PX, 2 * radius):
            circle_center_point = Point(center_x, center_y)
            circle = draw_circle(circle_center_point, radius, circle_fill_colour, window, circle_outline_colour, should_draw_now)
            patch_objects.append(circle)
            
    return patch_objects

# -- (6-5)-3. Blank (B): Used for the blank regulars and for the actual moving blank tile for the Challenge!
def draw_blank_patch(window, top_left_point, fill_colour, PATCH_SIZE_PX, should_draw_now):    
    bottom_right_point = Point(top_left_point.x + PATCH_SIZE_PX, top_left_point.y + PATCH_SIZE_PX)
    
    patch = Rectangle(top_left_point, bottom_right_point)
    patch.fill_colour = fill_colour
    patch.outline_colour = fill_colour
    
    if (should_draw_now):
        patch.draw(window)
        
    return [patch]
    
# -- 6-6. Back to (6-5)-2 -- What draws the circles you see!
def draw_circle(circle_center_point, starting_radius, circle_fill_colour, window, circle_outline_colour, should_draw_now):
    circle = Circle(circle_center_point, starting_radius)
    circle.fill_colour = circle_fill_colour
    circle.outline_colour = circle_outline_colour
    
    if should_draw_now:
        circle.draw(window)
        
    return circle
    
if (__name__ == "__main__"):
    main()