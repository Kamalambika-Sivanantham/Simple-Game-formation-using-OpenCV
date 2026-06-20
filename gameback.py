import cv2
import numpy as np
import random

# Window Size
WIDTH = 500
HEIGHT = 500

# Ball
ball_radius = 10
ball_position = [random.randint(ball_radius, WIDTH - ball_radius), 0]
ball_velocity = [0, random.uniform(3, 7)]

# Box
box_width = 120
box_height = 20
box_x = (WIDTH - box_width) // 2
box_y = HEIGHT - 30

# Score
score = 0

# Mouse Position
mouse_x = WIDTH // 2 

# Clouds
cloud1_x = 50
cloud2_x = 220
cloud3_x = 380

# Mouse Callback
def mouse_move(event, x, y, flags, param):
    global mouse_x

    if event == cv2.EVENT_MOUSEMOVE:
        mouse_x = x


cv2.namedWindow("Catch The Ball")
cv2.setMouseCallback("Catch The Ball", mouse_move)

while True:

    # ==========================
    # Move Clouds
    # ==========================

    cloud1_x += 1
    cloud2_x += 1
    cloud3_x += 1

    if cloud1_x > WIDTH + 40:
        cloud1_x = -40

    if cloud2_x > WIDTH + 40:
        cloud2_x = -40

    if cloud3_x > WIDTH + 40:
        cloud3_x = -40

    # ==========================
    # Ball Movement
    # ==========================

    ball_position[1] += ball_velocity[1]

    # Ball Caught
    if (
        ball_position[1] + ball_radius >= box_y
        and ball_position[0] >= box_x
        and ball_position[0] <= box_x + box_width
    ):
        score += 1

        ball_position = [
            random.randint(ball_radius, WIDTH - ball_radius),
            0
        ]

        ball_velocity = [0, random.uniform(3, 7)]

    # Ball Missed
    elif ball_position[1] >= HEIGHT:

        ball_position = [
            random.randint(ball_radius, WIDTH - ball_radius),
            0
        ]

        ball_velocity = [0, random.uniform(3, 7)]

    # ==========================
    # Box follows Mouse
    # ==========================

    box_x = mouse_x - box_width // 2

    if box_x < 0:
        box_x = 0

    if box_x > WIDTH - box_width:
        box_x = WIDTH - box_width

    # ==========================
    # Create Forest Background
    # ==========================

    game_window = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

    # Sky
    game_window[:] = (255, 220, 120)

    # Sun
    cv2.circle(game_window, (430, 70), 35, (0, 255, 255), -1)

    # Clouds
    for cloud_x in [cloud1_x, cloud2_x, cloud3_x]:

        cv2.circle(game_window, (int(cloud_x), 80), 18, (255, 255, 255), -1)
        cv2.circle(game_window, (int(cloud_x + 20), 70), 20, (255, 255, 255), -1)
        cv2.circle(game_window, (int(cloud_x + 40), 80), 18, (255, 255, 255), -1)

    # Grass
    cv2.rectangle(
        game_window,
        (0, HEIGHT - 100),
        (WIDTH, HEIGHT),
        (0, 180, 0),
        -1
    )

    # Trees
    tree_positions = [60, 160, 280, 400]

    for tx in tree_positions:

        # Tree Trunk
        cv2.rectangle(
            game_window,
            (tx, HEIGHT - 170),
            (tx + 20, HEIGHT - 100),
            (60, 40, 120),
            -1
        )

        # Leaves
        cv2.circle(
            game_window,
            (tx + 10, HEIGHT - 190),
            30,
            (0, 120, 0),
            -1
        )

    # ==========================
    # Draw Ball
    # ==========================

    cv2.circle(
        game_window,
        (int(ball_position[0]), int(ball_position[1])),
        ball_radius,
        (0, 0, 255),
        -1
    )

    # ==========================
    # Draw Catch Box
    # ==========================

    cv2.rectangle(
        game_window,
        (box_x, box_y),
        (box_x + box_width, box_y + box_height),
        (42, 42, 165),
        -1
    )

    # ==========================
    # Score
    # ==========================

    cv2.putText(
        game_window,
        f"Score: {score}",
        (10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    # ==========================
    # Show Window
    # ==========================

    cv2.imshow("Catch The Ball", game_window)

    if cv2.waitKey(20) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()