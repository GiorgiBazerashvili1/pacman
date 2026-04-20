import math
import tkinter as tk

# NOTE
# Important
# there's a swap_places function to get done without it we have error because I don't do anything
# with the logic of food swapping it's what I saw
# also if there's time create food eating logic
# get everything back to tkinter so it will show up on the actual game table good luck man!!
# from Giorgi

game_map = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 2, 2, 2, 2, 2, 2, 0, 2, 2, 2, 2, 2, 2, 0],
    [0, 2, 0, 0, 2, 0, 2, 0, 2, 0, 2, 0, 0, 2, 0],
    [0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0],
    [0, 2, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 2, 0],
    [0, 2, 2, 2, 2, 2, 2, 0, 2, 2, 2, 2, 2, 2, 0],
    [0, 0, 0, 0, 2, 0, 1, 0, 1, 0, 2, 0, 0, 0, 0],
    [0, 1, 1, 0, 2, 0, 1, 3, 1, 0, 2, 0, 1, 1, 0],
    [0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0],
    [0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0],
    [0, 2, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 2, 0],
    [0, 2, 2, 0, 2, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0],
    [0, 0, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 0, 0],
    [0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]


root = tk.Tk()
root.attributes("-type", "dialog")

root.title("giorgi's pacman")
height = root.winfo_height()
width = root.winfo_width()

canvas = tk.Canvas(root, width=900, height=900, bg="black")
canvas.config(highlightthickness=5, highlightbackground="#1919A6", relief="flat")

canvas.pack()
multiplicator = 900 / 15

root.geometry(f"900x900+{width//2}+{height//2}")

can_move = True
pacman_coordinates = {"x": 2, "y": 5}
ghost_coordinates = [
    {"x": 7, "y": 7, "next_coords": {}},
    {"x": 4, "y": 3, "next_coords": {}},
    {"x": 8, "y": 10, "next_coords": {}},
]

for ghost in ghost_coordinates:
    game_map[ghost["y"]][ghost["x"]] = 3
    ghost["last_visited"] = {}
    ghost["last_visited"]["x"] = ghost["x"]
    ghost["last_visited"]["y"] = ghost["y"]

    ghost["id"] = canvas.create_rectangle(
        ghost["x"] * multiplicator,
        ghost["y"] * multiplicator,
        (ghost["x"] + 1) * multiplicator,
        (ghost["y"] + 1) * multiplicator,
        fill="red",
        outline="orange",
        width=2,
    )


game_map[pacman_coordinates["y"]][pacman_coordinates["x"]] = 4

for i in range(len(game_map)):
    for j in range(len(game_map[0])):
        if game_map[i][j] == 0:
            canvas.create_rectangle(
                j * multiplicator,
                i * multiplicator,
                (j + 1) * multiplicator,
                (i + 1) * multiplicator,
                fill="blue",
                outline="red",
                width=2,
            )

print(game_map)
print(ghost_coordinates)

px = pacman_coordinates["x"]
py = pacman_coordinates["y"]

pacman_coordinates["id"] = canvas.create_rectangle(
    px * multiplicator,
    py * multiplicator,
    (px + 1) * multiplicator,
    (py + 1) * multiplicator,
    fill="yellow",
    outline="blue",
    width=2,
)


def pacman_movement():
    global multiplicator

    canvas.coords(
        pacman_coordinates["id"],
        pacman_coordinates["x"] * multiplicator,
        pacman_coordinates["y"] * multiplicator,
        (pacman_coordinates["x"] + 1) * multiplicator,
        (pacman_coordinates["y"] + 1) * multiplicator,
    )
    global can_move
    can_move = True
    root.after(400, pacman_movement)


pacman_movement()


def calculate_distance(pacman_x, pacman_y, ghost_x, ghost_y):
    return math.sqrt((pacman_x - ghost_x) ** 2 + (pacman_y - ghost_y) ** 2)


def swap_places(x, y, direction, role, ghost, food_to_place):
    if direction == "up" and game_map[y - 1][x] != 1:
        temp = game_map[y][x]
        game_map[y][x] = game_map[y - 1][x]
        game_map[y - 1][x] = temp
    elif direction == "down" and game_map[y + 1][x] == 1:
        temp = game_map[y][x]
        game_map[y][x] = game_map[y + 1][x]
        game_map[y + 1][x] = temp
    elif direction == "left" and game_map[y][x - 1] == 1:
        temp = game_map[y][x]
        game_map[y][x] = game_map[y][x - 1]
        game_map[y][x - 1] = temp
    elif direction == "right" and game_map[y][x + 1] == 1:
        temp = game_map[y][x]
        game_map[y][x] = game_map[y][x + 1]
        game_map[y][x + 1] = temp

    if direction == "up" and game_map[y - 1][x] == 2:
        temp = game_map[y][x]
        if role == "pacman":
            game_map[y][x] = 1
        elif role == "ghost":
            food_to_place["x"] = x
            food_to_place["y"] = y - 1
            game_map[y][x] = 1

        game_map[y - 1][x] = temp

    if food_to_place == ghost["last_visited"] and pacman_coordinates != food_to_place:
        game_map[food_to_place["x"]][food_to_place["y"]] = 2


def ghosts_movement():
    pacman_x = pacman_coordinates["x"]
    pacman_y = pacman_coordinates["y"]

    global multiplicator
    global ghost_coordinates

    for ghost in ghost_coordinates:
        current_closest_distance = 1000
        next_direction = ""

        last_visited = {
            "x": ghost["last_visited"]["x"],
            "y": ghost["last_visited"]["y"],
        }

        if (
            game_map[ghost["y"] + 1][ghost["x"]] != 0
            and {"x": ghost["x"], "y": ghost["y"] + 1} != last_visited
        ):
            distance = calculate_distance(
                pacman_x, pacman_y, ghost["x"], ghost["y"] + 1
            )

            if distance < current_closest_distance:
                next_direction = "down"
                current_closest_distance = distance
                ghost["next_coords"]["x"] = ghost["x"]
                ghost["next_coords"]["y"] = ghost["y"] + 1

        if (
            game_map[ghost["y"] - 1][ghost["x"]] != 0
            and {"x": ghost["x"], "y": ghost["y"] - 1} != last_visited
        ):
            distance = calculate_distance(
                pacman_x, pacman_y, ghost["x"], ghost["y"] - 1
            )

            if distance < current_closest_distance:
                next_direction = "up"
                current_closest_distance = distance
                ghost["next_coords"]["x"] = ghost["x"]
                ghost["next_coords"]["y"] = ghost["y"] - 1

        if (
            game_map[ghost["y"]][ghost["x"] + 1] != 0
            and {"x": ghost["x"] + 1, "y": ghost["y"]} != last_visited
        ):
            distance = calculate_distance(
                pacman_x, pacman_y, ghost["x"] + 1, ghost["y"]
            )

            if distance < current_closest_distance:
                next_direction = "right"
                current_closest_distance = distance
                ghost["next_coords"]["x"] = ghost["x"] + 1
                ghost["next_coords"]["y"] = ghost["y"]

        if (
            game_map[ghost["y"]][ghost["x"] - 1] != 0
            and {"x": ghost["x"] - 1, "y": ghost["y"]} != last_visited
        ):

            distance = calculate_distance(
                pacman_x, pacman_y, ghost["x"] - 1, ghost["y"]
            )

            if distance < current_closest_distance:
                next_direction = "left"
                current_closest_distance = distance
                ghost["next_coords"]["x"] = ghost["x"] - 1
                ghost["next_coords"]["y"] = ghost["y"]

        ghost["last_visited"]["x"] = ghost["x"]
        ghost["last_visited"]["y"] = ghost["y"]

        print(game_map)
        if (
            ghost["next_coords"]["x"] == pacman_coordinates["x"]
            and ghost["next_coords"]["y"] == pacman_coordinates["y"]
        ):
            print("game ova!!!")
            return

        swap_places(ghost["x"], ghost["y"], next_direction)

        canvas.coords(
            ghost["id"],
            ghost["x"] * multiplicator,
            ghost["y"] * multiplicator,
            (ghost["x"] + 1) * multiplicator,
            (ghost["y"] + 1) * multiplicator,
        )

        ghost["x"] = ghost["next_coords"]["x"]
        ghost["y"] = ghost["next_coords"]["y"]

    root.after(800, ghosts_movement)


ghosts_movement()


def key_down_event(event):
    y = pacman_coordinates["y"]
    x = pacman_coordinates["x"]

    global can_move

    match event.keysym.lower():
        case "d":
            if game_map[y][x + 1] != 0 and can_move:
                swap_places(x, y, "right")

                x += 1
        case "a":
            if game_map[y][x - 1] != 0 and can_move:
                swap_places(x, y, "left")

                x -= 1
        case "w":
            if game_map[y - 1][x] != 0 and can_move:
                swap_places(x, y, "up")

                y -= 1
        case "s":
            if game_map[y + 1][x] != 0 and can_move:
                swap_places(x, y, "down")

                y += 1

    pacman_coordinates["x"], pacman_coordinates["y"] = x, y
    can_move = False
    print(game_map)


def key_up_event(event):
    print("stop bitch")


root.bind("<KeyPress>", key_down_event)
root.bind("<KeyRelease>", key_up_event)

root.mainloop()
