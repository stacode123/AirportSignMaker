from PIL import Image, ImageDraw, ImageFont

from spritemapmanager import sprite, get_sprite_map, spritemapsmall, spritemapbig

line_count = 2
seperators = [1]
symbols_left = {}
symbols_right = {1:["toilet","train","food","lift"],2:["train"]}
text_left = {}
text_right = {}
offset_symbols = [[0, 0] for i in range(line_count)]


width = 800
height = (110*line_count)+len(seperators)
YELLOW = '#FFC200FF'
FONT_PATH = './Frutiger_bold.ttf'
FONT_SIZE = 48
font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
symbols = Image.open('./textures/ImageWork.png')
circle = Image.open('./textures/circleSingle.png')

# Create new image with yellow background
background = Image.new('RGBA', (width, height), YELLOW)
backgroundDraw = ImageDraw.Draw(background)
foreground = Image.new('RGBA', (width, height), (0,0,0,0))
foregroundDraw = ImageDraw.Draw(foreground)
symbolsImage = Image.new('RGBA', (width, height), (0,0,0,0))
symbolsDraw = ImageDraw.Draw(symbolsImage)

# Draw separators
for sep in seperators:
    y = (sep * 110) + offset_symbols[sep-1][1]
    backgroundDraw.line([(0, y), (width, y)], fill='black', width=1)
    for offset in range(sep,len(offset_symbols)):
        print(offset)
        offset_symbols[offset][1] += 1
print(offset_symbols)


# Draw Symbols on the right side
for line, symbol_name_list in symbols_right.items():
    line_index = line-1
    sr_count = 1
    for symbol_name in symbol_name_list:
        symbol = get_sprite_map(symbol_name)
        foreground.paste(circle, (width-(sr_count*65)+offset_symbols[line_index][0], 23+((line_index)*110)+offset_symbols[line_index][1]), circle)
        symbolsImage.paste(symbol.img(), (width-(sr_count*65)+11+offset_symbols[line_index][0], 25+((line_index)*110)+offset_symbols[line_index][1]), symbol.img())
        sr_count += 1


output_file = "test.png"
output_file2 = "test2.png"
output_file3 = "test3.png"
background.save(output_file)
background.paste(foreground, (0,0), foreground)
background.save(output_file2)
background.paste(symbolsImage, (0,0), symbolsImage)
background.save(output_file3)
