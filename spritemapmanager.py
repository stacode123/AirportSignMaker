from PIL import Image, ImageDraw, ImageFont

spritemapsmall = {
    "toilet":[1,1],
    "toilet_disabled":[44,1],
    "mother_room":[87,1],
    "lift":[130,1],
    "exit_right":[173,1],
    "information":[1,62],
    "food":[44,62],
    "chapel":[87,62],
    "train":[130,62],
    "exit_left":[173,62],
    "parking":[1,124],
    "lost_luggage":[44,124],
    "train_fast":[87,124],
    "luggage_collection":[130,124],
    "waiting_room":[173,124],
}
spritemapbig={
    "lost_items":[216,1],
    "security_check":[284,1],
    "bus":[216,62],
    "em_exit_left":[284,62],
    "hotel":[352,62],
    "departures":[216,124],
    "em_exit_right":[284,124],
    "arrivals":[352,124],
}
class sprite:
    def __init__(self, size, x, y):
        self.size = size
        self.x = x
        self.y = y
        if size == 1:
            self.rangex = x+41
        else:
            self.rangex = x+67
        self.rangey = y+60

    def img(self):
        img= Image.open("./textures/ImageWork.png")
        print(self.x, self.y)
        print(self.rangex, self.rangey)
        img = img.crop((self.x, self.y, self.rangex, self.rangey))
        return img


def get_sprite_map(spriteName):
    if spriteName in spritemapsmall:
        return sprite(1, spritemapsmall[spriteName][0], spritemapsmall[spriteName][1])
    elif spriteName in spritemapbig:
        return sprite(2, spritemapbig[spriteName][0], spritemapbig[spriteName][1])
    else:
        return None