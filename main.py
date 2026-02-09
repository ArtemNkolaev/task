import os
import sys
import requests
import arcade

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 450
WINDOW_TITLE = "MAP"
MAP_FILE = "map.png"


class GameView(arcade.Window):
    def setup(self):
        self.z = 10
        self.get_image()

    def on_draw(self):
        self.clear()

        arcade.draw_texture_rect(
            self.background,
            arcade.LBWH(
                (self.width - self.background.width) // 2,
                (self.height - self.background.height) // 2,
                self.background.width,
                self.background.height
            ),
        )

    def on_key_press(self, key, modifiers):
        if key == arcade.key.PAGEUP:
            if 0 <= self.z + 1 < 21:
                self.z += 1
            elif self.z + 1 > 21:
                self.z = 21
            elif self.z + 1 < 0:
                self.z = 0

            self.get_image()

        elif key == arcade.key.PAGEDOWN:
            if 0 <= self.z - 1 < 21:
                self.z -= 1
            elif self.z - 1 > 21:
                self.z = 21
            elif self.z + 1 < 0:
                self.z = 0

            self.get_image()

    def get_image(self):
        l1 = '37.530887'
        l2 = '55.703118'
        server_address = 'https://static-maps.yandex.ru/v1?'
        params = {
            'apikey': "f3a0fe3a-b07e-4840-a1da-06f18b2ddf13",
            'll': f'{l1},{l2}',
            'z': self.z
        }

        response = requests.get(server_address, params=params)

        if not response:
            print("Ошибка выполнения запроса:")

            print("Http статус:", response.status_code, "(", response.reason, ")")
            sys.exit(1)

        # Запишем полученное изображение в файл.
        with open(MAP_FILE, "wb") as file:
            file.write(response.content)

        self.background = arcade.load_texture(MAP_FILE)


def main():
    gameview = GameView(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
    gameview.setup()
    arcade.run()
    # Удаляем за собой файл с изображением.
    os.remove(MAP_FILE)


if __name__ == "__main__":
    main()
