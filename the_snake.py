from random import choice, randint

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 10

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


# Тут опишите все классы игры.
class GameObject:
    """Класс, описывающий обьекты игры."""

    def __init__(self, position=None, body_color=None):
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Отрисовывает объект на игровой поверхности."""
        pass


class Apple(GameObject):
    """Класс, описывающий яблоко и её позицию."""

    def __init__(self, position=(0, 0), body_color=APPLE_COLOR):
        super().__init__(position, body_color=APPLE_COLOR)
        self.position = (0, 0)
        self.randomize_position()

    # Метод draw класса Apple
    def draw(self):
        """Отрисовывает объект на игровой поверхности."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

    def randomize_position(self):
        """Возвращает рандомные координаты яблока."""
        x = randint(0, GRID_WIDTH - GRID_SIZE) * GRID_SIZE
        y = randint(0, GRID_HEIGHT - GRID_SIZE) * GRID_SIZE
        self.position = (x, y)
        return self.position


class Snake(GameObject):
    """Класс, описывающий змейку и её поведение."""

    def __init__(
            self,
            position=None,
            body_color=SNAKE_COLOR,
            length=1, direction=RIGHT,
            next_direction=None,
            last=None):
        super().__init__(position, body_color)
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.length = 1
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def get_head_position(self):
        """Возвращает координаты головы змейки."""
        return self.positions

    def move(self):
        """Обновляет координаты всех сегментов змейки."""
        res = self.get_head_position()
        x = res[0][0] + (GRID_SIZE * self.direction[0])
        y = res[0][1] + (GRID_SIZE * self.direction[1])
        if x > SCREEN_WIDTH - GRID_SIZE:
            x = 0
        if y > SCREEN_HEIGHT - GRID_SIZE:
            y = 0
        if x < 0:
            x = SCREEN_WIDTH
        if y < 0:
            y = SCREEN_HEIGHT
        a = [x, y]
        list.insert(self.positions, 0, a)
        # print(self.positions)
        if len(self.positions) > self.length:
            self.last = res[-1]
            list.pop(res, -1)

    # Метод обновления направления после нажатия на кнопку
    def update_direction(self):
        """Обновляет текущее направление движения змейки."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    # Метод draw класса Snake
    def draw(self):
        """Отрисовывает объект на игровой поверхности."""
        for position in self.positions[:-1]:
            rect = (pygame.Rect(position, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

        # Отрисовка головы змейки
        head_rect = pygame.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, head_rect)
        pygame.draw.rect(screen, BORDER_COLOR, head_rect, 1)

        # Затирание последнего сегмента
        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def reset(self):
        """Сброс змейки при столкновении."""
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = choice((UP, DOWN, LEFT, RIGHT))


# Функция обработки действий пользователя
def handle_keys(game_object):
    """Обработки ввода пользователя с клавиатуры."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """Главная фунция запуска"""
    # Инициализация PyGame:
    pygame.init()
    # Тут нужно создать экземпляры классов.
    apple = Apple()
    snake = Snake()

    pos = apple.randomize_position()

    while True:
        handle_keys(snake)
        snake.update_direction()
        snake.move()
        if list(pos) == snake.get_head_position()[0]:
            snake.length += 1
            pos = apple.randomize_position()
        if snake.get_head_position()[0] in snake.positions[1:]:
            screen.fill(BOARD_BACKGROUND_COLOR)
            snake.reset()
        apple.draw()
        snake.draw()
        pygame.display.update()
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
