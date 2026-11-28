"""Render the Info tab artwork for the MPC touchscreen."""

import json

from PIL import Image, ImageDraw, ImageFont


def render_info(project, skins):
    version = json.loads((project / "plugin.json").read_text())["version"]
    image = Image.new("RGB", (1280, 628), "#14161a")
    draw = ImageDraw.Draw(image)
    ink, muted, accent, border = "#f3f5f8", "#d1d8df", "#64d9d6", "#505b68"
    heading = ImageFont.load_default(size=30)
    body = ImageFont.load_default(size=25)
    small = ImageFont.load_default(size=21)

    draw.rounded_rectangle((40, 40, 420, 587), radius=22, fill="#21272e", outline=border, width=2)
    draw.text((230, 96), "MIDI Transport", font=heading, fill=ink, anchor="mm")
    draw.multiline_text((230, 151), "Control MPC buttons from\na MIDI controller.", font=body,
                        fill=muted, anchor="mm", align="center", spacing=6)
    draw.text((230, 209), f"Version {version}", font=small, fill=muted, anchor="mm")
    draw.text((230, 262), "Buy me a coffee?", font=heading, fill=accent, anchor="mm")
    with Image.open(project / "ui" / "ko-fi-qr.png") as qr:
        image.paste(qr, (101, 290))
    draw.text((230, 565), "ko-fi.com/elsewavedsp", font=small, fill=muted, anchor="mm")

    basic_help = (
        ("MIDI input", "Route your controller to this track and set Monitor to In.\nMPC button actions require Open MPC Remote."),
        ("Choose control", "Tap + to add a row, then choose an MPC hardware button."),
        ("Learn", "Tap Learn, then send a MIDI CC or play a note.\nTap Unassign to clear the binding."),
        ("Momentary", "Triggers on press. Releasing the button does nothing."),
        ("Toggle", "Triggers when the MIDI input switches on or off."),
    )
    shared_input_help = (
        ("Share a MIDI input", "Learn the same CC or note on two or more rows."),
        ("Row order", "Each trigger runs one action, then moves to the next row.\nAfter the last matching row, it wraps to the first."),
        ("Example", "Assign Play and Stop to the same momentary footswitch.\nSet both rows to Momentary. Press once to play, then again to stop."),
        ("CC values", "Zero is off. Any other value is on."),
    )

    filenames = ("midi-transport-info.png", "midi-transport-info-more.png")
    for sections, filename in zip((basic_help, shared_input_help), filenames):
        page = image.copy()
        draw = ImageDraw.Draw(page)
        y = 50
        for index, (title, description) in enumerate(sections):
            if index:
                draw.line((475, y - 13, 1238, y - 13), fill=border)
            draw.text((475, y), title, font=heading, fill=accent)
            draw.multiline_text((475, y + 38), description, font=body, fill=muted, spacing=6)
            y += 122 if "\n" in description else 94
        page.save(skins / filename)
    return filenames
