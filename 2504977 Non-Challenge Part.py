# A warning, I may have overdone it with the comments and the details, sorry! ID: 2504977
# Important imports!
from graphix import *
import math

# ====== 1. Main Part - saving thee inputs and using them to draw the patches! ======
def main():
    patch_pattern_size, selection_of_colours = input_section()
    draw_patches_in_the_window(patch_pattern_size, selection_of_colours)

# ====== 2. Inputs ======
# -- 2-1. Combined:
def input_section():
    patch_pattern_size = input_size()
    selection_of_colours = input_colours()
    return patch_pattern_size, selection_of_colours

# -- (2-1)-1. Size
def input_size():
    list_allowed_sizes = [5,7,9]
    reenter_value = True
    print(f' --- Allowed sizes: {list_allowed_sizes} --- ')
    while reenter_value:
        size = input("What size will the patch pattern be? [Note, it is a square, if input is 5, it will be 5x5 patches!] N: ")
        if (not size.isdigit()):
            print("Sorry, but it is not a number!")
        elif (not(int(size) in list_allowed_sizes)):
            print("Sorry, but it is out of the allowed sizes!")
        else:   
            # How to flip a state of a Boolean. In C#, it was a = !a, but since we have NOT in Python, it is not a now!
            reenter_value = not reenter_value 
    print("================ Keep going! ================")
    return int(size)

# -- (2-1)-2. Colour
def input_colours():
    permitted_colours = ["red", "blue", "green", "pink", "orange", "purple"]
    # Must be unique, no colour shall be repeated, we have the high ground!
    selection_of_colours = {}
    reenter_value = True
    counter = 1
    print(f' --- Permitted colours: {permitted_colours} || Note: You can enter even ALL CAPS, the checks are done after lowercasing it! --- ')
    # Older logic:
    while reenter_value:
        colour = input(f'What colour do you want to add in for Patch {counter}? C: ').lower()
        if (colour.isdigit()):
            print("Sorry, but it is not a word!")
        elif ((colour in permitted_colours) and not (colour in selection_of_colours)):
            counter += 1
            selection_of_colours[colour] = True
        elif (colour in selection_of_colours):
            print("You have already mentioned it!")
        else:
            print("It is not a permitted colour!")
        if (counter >= 4):
            # How to flip a state of a Boolean. In C#, it was a = !a, but since we have NOT in Python, it is not a now!
            reenter_value = not reenter_value 
    print("================ Printing... ================")
    return list(selection_of_colours.keys())
    
# ====== 3. Drawing! ======
def draw_patches_in_the_window(patch_pattern_size, selection_of_colours):
    size_unit_or_patch_size = 100
    flag_replace_penultimate_with_blank = False
    
    window = Window("Patch-y Patchouli", patch_pattern_size * size_unit_or_patch_size, patch_pattern_size * size_unit_or_patch_size)
    
    colour_border_ending_top_left, colour_border_starting_bottom_right = rounding_to_lower_and_higher_hundred_for_colour_limits(window)   
    
    for current_y_coordinate in range (0, window.height, size_unit_or_patch_size):
        flag_replace_penultimate_with_blank = pattern_replacement_determining(window, current_y_coordinate, size_unit_or_patch_size)
        
        for current_x_coordinate in range (0, window.width, size_unit_or_patch_size):
            # Colour Picker:
            chosen_colour = colour_selector(selection_of_colours, current_x_coordinate, current_y_coordinate, colour_border_ending_top_left, colour_border_starting_bottom_right)
            
            if (current_x_coordinate % (2 * size_unit_or_patch_size) == 0):
                draw_patch_final_digit_of_ID(window, current_x_coordinate, current_y_coordinate, chosen_colour, size_unit_or_patch_size)
            elif (flag_replace_penultimate_with_blank == True):
                top_left_point = Point(int(current_x_coordinate), int(current_y_coordinate))
                draw_blank_patch(window, top_left_point, chosen_colour, size_unit_or_patch_size)
            else:
                draw_patch_penultimate_digit_of_ID(window, current_x_coordinate, current_y_coordinate, chosen_colour, size_unit_or_patch_size)
          
    # Handler to not freeze the window. Else it is like your personal "Task Manager froze" moment.
    window.get_mouse()
    window.close()

# -- 3-1. Choosing the colour, depending on the position!
def colour_selector(selection_of_colours, current_x_coordinate, current_y_coordinate, colour_border_ending_top_left, colour_border_starting_bottom_right):
    flag_is_in_topleft_or_bottomright = ((current_x_coordinate < colour_border_ending_top_left) and (current_y_coordinate < colour_border_ending_top_left)) or ((current_x_coordinate > colour_border_starting_bottom_right) and (current_y_coordinate > colour_border_starting_bottom_right))
    flag_is_in_topright_or_bottomleft =((current_x_coordinate > colour_border_ending_top_left) and (current_y_coordinate < colour_border_ending_top_left)) or ((current_x_coordinate < colour_border_starting_bottom_right) and (current_y_coordinate > colour_border_starting_bottom_right))
    
    if (flag_is_in_topleft_or_bottomright == True):
        colour_choice = selection_of_colours[0]
    elif (flag_is_in_topright_or_bottomleft == True):
        colour_choice = selection_of_colours[2]
    else:
        colour_choice = selection_of_colours[1]
    return colour_choice
        
# -- 3-2. The limits for top/bottom-left (max X) and top/bottom-right(min X), taking the window width!
def rounding_to_lower_and_higher_hundred_for_colour_limits(window):
    top_left_maximum_x_to_a_hundred = math.floor(window.width // (2 * 100)) * 100
    bottom_right_minimum_x_to_a_hundred = math.ceil(window.width // (2 * 100)) * 100
    return top_left_maximum_x_to_a_hundred, bottom_right_minimum_x_to_a_hundred

# -- 3-3. If top/bottom row, where necessary, replace Penultimate with Blank!
def pattern_replacement_determining(window, current_y_coordinate, size_unit_or_patch_size):
    flag_replace_penultimate_with_blank = False
    if ((current_y_coordinate == 0) or (window.height - current_y_coordinate == size_unit_or_patch_size)):
        flag_replace_penultimate_with_blank = True        
    return flag_replace_penultimate_with_blank

# -- 3-4. Penultimate:
def draw_patch_penultimate_digit_of_ID(window, start_x_coordinate, start_y_coordinate, colour_filling, size_unit_or_patch_size):
    # Patch 7:
    patch_fragment_size = 20
    for patch_y_position in range(start_y_coordinate + 10, start_y_coordinate + size_unit_or_patch_size + 10, patch_fragment_size):
        for patch_x_position in range(start_x_coordinate, start_x_coordinate + size_unit_or_patch_size, patch_fragment_size):
            points = establish_polygon_points(patch_x_position, patch_y_position, patch_fragment_size)
            chevron_top = Polygon(points)
            is_white_patch = (patch_x_position == start_x_coordinate + patch_fragment_size or patch_x_position == start_x_coordinate + 3 * patch_fragment_size) and (patch_y_position >= start_y_coordinate + size_unit_or_patch_size + 10 and patch_y_position <= start_y_coordinate + 3 * size_unit_or_patch_size + 10)
            if is_white_patch:
                chevron_top.fill_colour = 'white'
            else:
                chevron_top.fill_colour = colour_filling
            chevron_top.outline_colour = colour_filling
            chevron_top.draw(window)
# -- (3-4)-1. Polygon Setting for 3-4:
def establish_polygon_points(patch_x_position, patch_y_position, patch_fragment_size):
    top_left_point = Point(patch_x_position, patch_y_position)
    top_middle_point = Point(patch_x_position + patch_fragment_size // 2, patch_y_position - patch_fragment_size // 2)
    top_right_point = Point(patch_x_position + patch_fragment_size, patch_y_position)
    bottom_right_point = Point(patch_x_position + patch_fragment_size, patch_y_position + patch_fragment_size // 2)
    bottom_middle_point = Point(patch_x_position + patch_fragment_size // 2, patch_y_position)
    bottom_left_point = Point(patch_x_position,  patch_y_position + patch_fragment_size // 2)
    return [top_left_point, top_middle_point, top_right_point, bottom_right_point, bottom_middle_point, bottom_left_point]
    
# -- 3-5. Final Pattern:
def draw_patch_final_digit_of_ID(window, start_x_coordinate, start_y_coordinate, colour_filling, size_unit_or_patch_size):    
    # Patch 7:
    radius = 10
    circle_outline_colour = colour_filling
    for center_y in range(start_y_coordinate + radius, start_y_coordinate + size_unit_or_patch_size, 2 * radius):
        y_offset_from_start = center_y - start_y_coordinate
        if (((y_offset_from_start // radius) % 4) == 3):
            circle_fill_colour = "white"
        else:
            circle_fill_colour = circle_outline_colour
        for center_x in range(start_x_coordinate + radius, start_x_coordinate + size_unit_or_patch_size, 2 * radius):
            circle_center_point = Point(center_x, center_y)
            draw_circle(circle_center_point, radius, circle_fill_colour, window, circle_outline_colour)

# -- 3-6. Blank Patch:
def draw_blank_patch(window, top_left_point, fill_colour, size_unit_or_patch_size):    
    # Patch:
    bottom_right_point = Point(top_left_point.x + size_unit_or_patch_size, top_left_point.y + size_unit_or_patch_size)
    patch = Rectangle(top_left_point, bottom_right_point)
    patch.fill_colour = fill_colour
    patch.outline_colour = fill_colour
    patch.draw(window)
    
# -- 3-7. Sub-function for Final! >w<
def draw_circle(circle_center_point, starting_radius, circle_fill_colour, window, circle_outline_colour):
    circle = Circle(circle_center_point, starting_radius)
    circle.fill_colour = circle_fill_colour
    circle.outline_colour = circle_outline_colour
    circle.draw(window)
    
if (__name__ == "__main__"):
    main()