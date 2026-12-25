def show_wrong_footage(props):
    props["scene"]["shots"][0]["file"] = "assets/white-boat.mp4"


def drop_shot_credit(props):
    props["scene"]["shots"][1]["credit"] = ""


def hide_reconstruction_note(props):
    props["scene"]["shots"][0].pop("note")


def bend_graph_line(props):
    props["facts"]["estimate_1996_ft"]["value"] *= 1.06
