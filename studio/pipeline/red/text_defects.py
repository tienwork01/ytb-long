def cover_item_with_text(props):
    props["scene"]["texts"][0]["at"] = [600, 745]


def write_wrong_number(props):
    label = props["scene"]["texts"][0]
    label["text"] = label["text"].replace("36", "39")


def misprint_disclosure(props):
    props["scene"]["disclosure"] = props["scene"]["disclosure"].replace("6", "8")


def drop_clip_credit(props):
    props["scene"]["clips"][0]["credit"] = ""


def drop_first_label(props):
    props["scene"]["texts"].pop(0)
