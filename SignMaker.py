from PIL import Image, ImageDraw, ImageFont
from PIL.FontFile import WIDTH

from spritemapmanager import sprite, get_sprite_map, spritemapsmall, spritemapbig

line_count = 1
seperators = []
symbols_left = {}
symbols_right = {1:["toilet"]}
text_left = {}
text_right = {}



width = 800
height = 110*line_count
YELLOW = '#FFC200FF'
FONT_PATH = './Frutiger_bold.ttf'
FONT_SIZE = 48
font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
symbols = Image.open('./textures/ImageWork.png')

# Create new image with yellow background
background = Image.new('RGBA', (width, height), YELLOW)
backgroundDraw = ImageDraw.Draw(background)
foreground = Image.new('RGBA', (width, height), (0,0,0,0))
foregroundDraw = ImageDraw.Draw(foreground)
symbolsImage = Image.new('RGBA', (width, height), (0,0,0,0))
symbolsDraw = ImageDraw.Draw(symbolsImage)


for line, symbol_name_list in symbols_right.items():
    sr_count = 1
    for symbol_name in symbol_name_list:
        symbol = get_sprite_map(symbol_name)
        symbolsImage.paste(symbol.img(), (WIDTH-5-(sr_count*48), 48*(, symbol.img())

<
output_file = "test.png"
output_file2 = "test2.png"
output_file3 = "test3.png"
background.save(output_file)
background.paste(foreground, (0,0), foreground)
background.save(output_file2)
background.paste(symbolsImage, (0,0), symbolsImage)
background.save(output_file3)
