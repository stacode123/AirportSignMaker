from PIL import Image, ImageDraw, ImageFont
from spritemapmanager import get_sprite_map


def CreateSign(
    line_count,
    separators,
    symbols_left,
    symbols_right,
    text_left,
    text_right,
    arrows_enabled,
    arrows,
    width=800
):
    offset_symbols = [[0, 0] for _ in range(line_count)]
    # Group lines based on separators
    line_groups = []
    current_group = []
    for line in range(1, line_count + 1):
        current_group.append(line)
        if line in separators:
            line_groups.append(current_group)
            current_group = []
    if current_group:
        line_groups.append(current_group)

    height = (110 * line_count) + len(separators)
    YELLOW = '#FFC200FF'
    FONT_PATH = './Frutiger_bold.ttf'
    FONT_SIZE = 48
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)

    # Load all circle images
    circle_images = {
        'single': Image.open('./textures/circleSingle.png'),
        'up': Image.open('./textures/circleUp.png'),
        'down': Image.open('./textures/circleDown.png'),
        'full': Image.open('./textures/circleFull.png')
    }

    arrow_path = {
        0: "./textures/arrow0.png", 45: "./textures/arrow45.png", 90: "./textures/arrow90.png",
        135: "./textures/arrow135.png", 180: "./textures/arrow180.png", 225: "./textures/arrow225.png",
        270: "./textures/arrow270.png", 315: "./textures/arrow315.png"
    }

    # Helper function to get the group that contains a specific line
    def get_line_group(line_num):
        for group in line_groups:
            if line_num in group:
                return group
        return []

    # Helper function to determine which circle to use
    def get_circle_type(line_num, symbol_index, symbols_dict):
        group = get_line_group(line_num)
        has_above = False
        has_below = False

        # Check for symbol above in the same group
        above_line = line_num - 1
        if above_line in group and above_line in symbols_dict:
            if len(symbols_dict[above_line]) > symbol_index:
                has_above = True

        # Check for symbol below in the same group
        below_line = line_num + 1
        if below_line in group and below_line in symbols_dict:
            if len(symbols_dict[below_line]) > symbol_index:
                has_below = True

        # Return appropriate circle type
        if has_above and has_below:
            return 'full'
        elif has_above and not has_below:
            return 'up'
        elif not has_above and has_below:
            return 'down'
        else:
            return 'single'

    # Create new image with yellow background
    background = Image.new('RGBA', (width, height), YELLOW)
    backgroundDraw = ImageDraw.Draw(background)
    foreground = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    foregroundDraw = ImageDraw.Draw(foreground)
    symbolsImage = Image.new('RGBA', (width, height), (0, 0, 0, 0))

    # Draw separators
    for sep in separators:
        y = (sep * 110) + offset_symbols[sep - 1][1]
        backgroundDraw.line([(0, y), (width, y)], fill='black', width=1)
        for offset in range(sep, len(offset_symbols)):
            offset_symbols[offset][1] += 1

    # Draw arrows on the right side
    for line, enabled_arrow_list in arrows_enabled.items():
        if enabled_arrow_list[1]:
            arrow = Image.open(arrow_path[arrows[line][1]])
            foreground.paste(arrow, (width - 72, 20 + (line - 1) * 110), arrow)
            # Offset lines with the arrow
            for group in line_groups:
                if line in group:
                    for gline in group:
                        offset_symbols[gline - 1][0] -= 72

    # Draw Symbols and Text on the right side
    for line in range(1, line_count + 1):
        line_index = line - 1
        sr_count = 1
        if line in symbols_right:
            for symbol_index, symbol_name in enumerate(symbols_right[line]):
                symbol = get_sprite_map(symbol_name)

                # Get the appropriate circle type
                circle_type = get_circle_type(line, symbol_index, symbols_right)
                circle = circle_images[circle_type]

                # Draw black filler between connected symbols
                if circle_type in ['full', 'down']:
                    # There's a symbol above, draw black filler to connect
                    filler_x = width - (sr_count * 65) + offset_symbols[line_index][0]
                    filler_y = (line_index * 110) + offset_symbols[line_index][1]+64
                    filler_height = 68
                    foregroundDraw.rectangle(
                        [(filler_x, filler_y), (filler_x + 63, filler_y + filler_height)],
                        fill='black'
                    )

                foreground.paste(
                    circle,
                    (width - (sr_count * 65) + offset_symbols[line_index][0], 23 + (line_index * 110) + offset_symbols[line_index][1]),
                    circle
                )
                if symbol.size == 1:
                    symbolsImage.paste(
                        symbol.img(),
                        (width - (sr_count * 65) + 11 + offset_symbols[line_index][0], 25 + (line_index * 110) + offset_symbols[line_index][1]),
                        symbol.img()
                    )
                elif symbol.size == 2:
                    symbolsImage.paste(
                        symbol.img(),
                        (width - (sr_count * 65) - 2 + offset_symbols[line_index][0], 25 + (line_index * 110) + offset_symbols[line_index][1]),
                        symbol.img()
                    )
                sr_count += 1
        # Draw Text on the right side
        if line in text_right:
            l = font.getlength(text_right[line])
            if sr_count > 1:
                foregroundDraw.text(
                    (width - ((sr_count - 1) * 65) - 10 - l + offset_symbols[line_index][0], 35 + (line_index * 110) + offset_symbols[line_index][1]),
                    text_right[line], font=font, fill='black'
                )
            else:
                foregroundDraw.text(
                    (width - 10 - l + offset_symbols[line_index][0], 35 + (line_index * 110) + offset_symbols[line_index][1]),
                    text_right[line], font=font, fill='black'
                )

    for offset in offset_symbols:
        offset[0] = 0

    # Draw arrows on the left side
    for line, enabled_arrow_list in arrows_enabled.items():
        if enabled_arrow_list[0]:
            arrow = Image.open(arrow_path[arrows[line][0]])
            foreground.paste(arrow, (0, 20 + (line - 1) * 110), arrow)
            # Offset lines with the arrow
            for group in line_groups:
                if line in group:
                    for gline in group:
                        offset_symbols[gline - 1][0] += 72

    # Draw Symbols and Text on the left side
    for line in range(1, line_count + 1):
        line_index = line - 1
        sl_count = 1
        if line in symbols_left:
            for symbol_index, symbol_name in enumerate(symbols_left[line]):
                symbol = get_sprite_map(symbol_name)

                # Get the appropriate circle type
                circle_type = get_circle_type(line, symbol_index, symbols_left)
                circle = circle_images[circle_type]

                # Draw black filler between connected symbols
                if circle_type in ['full', 'down']:
                    # There's a symbol above, draw black filler to connect
                    filler_x = (sl_count - 1) * 65 + offset_symbols[line_index][0]
                    filler_y = (line_index * 110) + offset_symbols[line_index][1]+64
                    filler_height = 68
                    foregroundDraw.rectangle(
                        [(filler_x, filler_y), (filler_x + 63, filler_y + filler_height)],
                        fill='black'
                    )

                foreground.paste(
                    circle,
                    ((sl_count - 1) * 65 + offset_symbols[line_index][0], 23 + (line_index * 110) + offset_symbols[line_index][1]),
                    circle
                )
                if symbol.size == 1:
                    symbolsImage.paste(
                        symbol.img(),
                        ((sl_count - 1) * 65 + 11 + offset_symbols[line_index][0], 25 + (line_index * 110) + offset_symbols[line_index][1]),
                        symbol.img()
                    )
                elif symbol.size == 2:
                    symbolsImage.paste(
                        symbol.img(),
                        ((sl_count - 1) * 65 + offset_symbols[line_index][0], 25 + (line_index * 110) + offset_symbols[line_index][1]),
                        symbol.img()
                    )
                sl_count += 1
        # Draw Text on the left side
        if line in text_left:
            l = font.getlength(text_left[line])
            if sl_count > 1:
                foregroundDraw.text(
                    (11 + offset_symbols[line_index][0] + (sl_count - 1) * 65, 35 + (line_index * 110) + offset_symbols[line_index][1]),
                    text_left[line], font=font, fill='black'
                )
            else:
                foregroundDraw.text(
                    (11 + offset_symbols[line_index][0], 35 + (line_index * 110) + offset_symbols[line_index][1]),
                    text_left[line], font=font, fill='black'
                )

    output_file = "output.png"
    background.paste(foreground, (0, 0), foreground)
    background.paste(symbolsImage, (0, 0), symbolsImage)
    background.save(output_file)

# Example usage (remove or comment out in production):
CreateSign(
    2, [],
    {1: ["toilet", "mother_room"], 2: ["lost_luggage", "train_fast", "waiting_room"]},
    {1: ["toilet", "train", "food", "lift"], 2: ["train"]},
    {1: "Departures"}, {2: "Arrivals"},
    {1: [True, False], 2: [True, True]},
    {1: [0, 0], 2: [0, 45]}
)
