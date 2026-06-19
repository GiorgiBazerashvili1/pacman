import math
import tkinter as tk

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
pacman_coordinates = {"x": 2, "y": 5, "game_ova": False}
ghost_coordinates = [
    {"x": 7, "y": 7, "next_coords": {}, "next_direction": ""},
    {"x": 4, "y": 3, "next_coords": {}, "next_direction": ""},
    {"x": 8, "y": 10, "next_coords": {}, "next_direction": ""},
]
occupied_squares = []

# generating ghosts on the map and giving them their respective ids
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

        if game_map[i][j] == 2:
            canvas.create_oval(
                j * multiplicator,
                i * multiplicator,
                (j + 1) * multiplicator,
                (i + 1) * multiplicator,
                fill="orange",
                outline="red",
                width=2,
                tags=f"coin{j}{i}",
            )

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
    global can_move

    if pacman_coordinates["game_ova"]:
        return

    can_move = True
    canvas.coords(
        pacman_coordinates["id"],
        pacman_coordinates["x"] * multiplicator,
        pacman_coordinates["y"] * multiplicator,
        (pacman_coordinates["x"] + 1) * multiplicator,
        (pacman_coordinates["y"] + 1) * multiplicator,
    )

    root.after(300, pacman_movement)


pacman_movement()


def calculate_distance(pacman_x, pacman_y, ghost_x, ghost_y):
    return math.sqrt((pacman_x - ghost_x) ** 2 + (pacman_y - ghost_y) ** 2)


def choose_next_direction(ghost, last_visited, pacman_x, pacman_y):
    current_closest_distance = float("inf")
    ghost["next_direction"] = None

    if (
        game_map[ghost["y"] + 1][ghost["x"]] not in (0, 3)
        and {"x": ghost["x"], "y": ghost["y"] + 1} not in occupied_squares
    ) and {"x": ghost["x"], "y": ghost["y"] + 1} != last_visited:
        distance = calculate_distance(pacman_x, pacman_y, ghost["x"], ghost["y"] + 1)

        if distance < current_closest_distance:
            ghost["next_direction"] = "down"
            current_closest_distance = distance
            ghost["next_coords"]["x"] = ghost["x"]
            ghost["next_coords"]["y"] = ghost["y"] + 1

    if (
        game_map[ghost["y"] - 1][ghost["x"]] not in (0, 3)
        and {"x": ghost["x"], "y": ghost["y"] - 1} not in occupied_squares
    ) and {"x": ghost["x"], "y": ghost["y"] - 1} != last_visited:
        distance = calculate_distance(pacman_x, pacman_y, ghost["x"], ghost["y"] - 1)

        if distance < current_closest_distance:
            ghost["next_direction"] = "up"
            current_closest_distance = distance
            ghost["next_coords"]["x"] = ghost["x"]
            ghost["next_coords"]["y"] = ghost["y"] - 1

    if (
        game_map[ghost["y"]][ghost["x"] + 1] not in (0, 3)
        and {"x": ghost["x"] + 1, "y": ghost["y"]} not in occupied_squares
    ) and {"x": ghost["x"] + 1, "y": ghost["y"]} != last_visited:
        distance = calculate_distance(pacman_x, pacman_y, ghost["x"] + 1, ghost["y"])

        if distance < current_closest_distance:
            ghost["next_direction"] = "right"
            current_closest_distance = distance
            ghost["next_coords"]["x"] = ghost["x"] + 1
            ghost["next_coords"]["y"] = ghost["y"]

    if (
        game_map[ghost["y"]][ghost["x"] - 1] not in (0, 3)
        and {"x": ghost["x"] - 1, "y": ghost["y"]} not in occupied_squares
    ) and {"x": ghost["x"] - 1, "y": ghost["y"]} != last_visited:

        distance = calculate_distance(pacman_x, pacman_y, ghost["x"] - 1, ghost["y"])

        if distance < current_closest_distance:
            ghost["next_direction"] = "left"
            current_closest_distance = distance
            ghost["next_coords"]["x"] = ghost["x"] - 1
            ghost["next_coords"]["y"] = ghost["y"]

    occupied_squares.append(ghost["next_coords"])


def check_game_ova(ghost):
    if (
        ghost["x"] == pacman_coordinates["x"] and ghost["y"] == pacman_coordinates["y"]
    ) or (
        pacman_coordinates["x"] == ghost["x"] and pacman_coordinates["y"] == ghost["y"]
    ):
        canvas.delete(pacman_coordinates["id"])
        pacman_coordinates["game_ova"] = True


def ghosts_movement():

    if pacman_coordinates["game_ova"]:
        return

    pacman_x = pacman_coordinates["x"]
    pacman_y = pacman_coordinates["y"]

    global multiplicator
    global ghost_coordinates

    for ghost in ghost_coordinates:
        canvas.coords(
            ghost["id"],
            ghost["x"] * multiplicator,
            ghost["y"] * multiplicator,
            (ghost["x"] + 1) * multiplicator,
            (ghost["y"] + 1) * multiplicator,
        )

        last_visited = {
            "x": ghost["last_visited"]["x"],
            "y": ghost["last_visited"]["y"],
        }

        choose_next_direction(ghost, last_visited, pacman_x, pacman_y)

        ghost["last_visited"]["x"] = ghost["x"]
        ghost["last_visited"]["y"] = ghost["y"]

        check_game_ova(ghost)

        ghost["x"] = ghost["next_coords"]["x"]
        ghost["y"] = ghost["next_coords"]["y"]

    root.after(600, ghosts_movement)


ghosts_movement()


def eat_coin(x, y):
    if game_map[y][x] == 2:
        game_map[y][x] = 1

    canvas.delete(f"coin{x}{y}")


def pacman_move_on_keydown(event):
    y = pacman_coordinates["y"]
    x = pacman_coordinates["x"]

    global can_move

    match event.keysym.lower():
        case "d":
            if game_map[y][x + 1] != 0 and can_move:
                eat_coin(x, y)
                x += 1
        case "a":
            if game_map[y][x - 1] != 0 and can_move:
                eat_coin(x, y)
                x -= 1
        case "w":
            if game_map[y - 1][x] != 0 and can_move:
                eat_coin(x, y)
                y -= 1
        case "s":
            if game_map[y + 1][x] != 0 and can_move:
                eat_coin(x, y)
                y += 1

    for ghost in ghost_coordinates:
        check_game_ova(ghost)

    pacman_coordinates["x"], pacman_coordinates["y"] = x, y
    can_move = False


root.bind("<KeyPress>", pacman_move_on_keydown)

root.mainloop()
