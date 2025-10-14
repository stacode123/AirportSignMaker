from PIL import Image,ImageDraw,ImageFont
from spritemapmanagerAirport import get_sprite_map

def CreateDBSign(width=400,line_count=1):
    height = line_count * 100
    Background = Image.new("RGBA", (width, height), (255, 255, 255, 255))


