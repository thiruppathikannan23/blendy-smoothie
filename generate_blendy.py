import json
import random

with open('font_faces.css', 'r') as f:
    font_css = f.read()

flavours = [
    {
        "id": "berry",
        "name": "Berry",
        "bg": "#C2B0DC",
        "sheet": "https://images.higgs.ai/?default=1&output=webp&w=2048&q=85&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261117_053958_8803e421-29b1-4c24-8efd-54cae3f479b4.png",
        "items": [
            [233, 60, 598, 917],     # 0: bottle
            [1209, 272, 569, 573],   # 1: raspberry
            [265, 1230, 579, 572],   # 2: blueberry
            [1192, 1192, 626, 641]   # 3: blackberry
        ],
        "bottle": {"x": 518, "y": 138, "w": 372},
        "fruits": [
            {"name": "blueberry, top-left", "item": 2, "x": 383, "y": 178, "w": 104, "rot": 0, "mirror": False, "layer": "fruit"},
            {"name": "blackberry, upper right", "item": 3, "x": 960, "y": 232, "w": 118, "rot": 0, "mirror": False, "layer": "fruit"},
            {"name": "raspberry, mid-left", "item": 1, "x": 295, "y": 478, "w": 129, "rot": -8, "mirror": False, "layer": "fruit"},
            {"name": "raspberry, far right", "item": 1, "x": 1247, "y": 455, "w": 123, "rot": 15, "mirror": False, "layer": "fruit"},
            {"name": "blueberry, lower right", "item": 2, "x": 968, "y": 590, "w": 110, "rot": 30, "mirror": False, "layer": "fruit"},
            {"name": "raspberry, blurred corner", "item": 1, "x": -15, "y": 590, "w": 255, "rot": 0, "mirror": False, "layer": "corner"},
            {"name": "blackberry, blurred corner", "item": 3, "x": 1282, "y": 40, "w": 200, "rot": 0, "mirror": False, "layer": "corner"}
        ]
    },
    {
        "id": "kiwi",
        "name": "Kiwi",
        "bg": "#B4D58A",
        "sheet": "https://images.higgs.ai/?default=1&output=webp&w=2048&q=85&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261117_053958_b5695e60-72da-4b5b-bfb7-a091d528af75.png",
        "items": [
            [217, 90, 610, 874],     # 0: bottle
            [1204, 257, 619, 601],   # 1: kiwi round half
            [250, 1197, 619, 522],   # 2: kiwi wedge
            [1200, 1186, 633, 650]   # 3: kiwi round slice
        ],
        "bottle": {"x": 504, "y": 135, "w": 403},
        "fruits": [
            {"name": "wedge, top-left", "item": 2, "x": 376, "y": 170, "w": 144, "rot": -150, "mirror": True, "layer": "fruit"},
            {"name": "round slice, upper right", "item": 3, "x": 960, "y": 228, "w": 152, "rot": 0, "mirror": False, "layer": "fruit"},
            {"name": "round half, mid-left", "item": 1, "x": 303, "y": 460, "w": 168, "rot": 0, "mirror": False, "layer": "fruit"},
            {"name": "wedge, far right", "item": 2, "x": 1187, "y": 462, "w": 148, "rot": -25, "mirror": False, "layer": "fruit"},
            {"name": "wedge, lower right", "item": 2, "x": 946, "y": 606, "w": 150, "rot": 10, "mirror": True, "layer": "fruit"},
            {"name": "round half, blurred corner", "item": 1, "x": -10, "y": 575, "w": 260, "rot": 0, "mirror": False, "layer": "corner"},
            {"name": "round slice, blurred corner", "item": 3, "x": 1285, "y": 30, "w": 200, "rot": 0, "mirror": False, "layer": "corner"}
        ]
    },
    {
        "id": "banana",
        "name": "Banana",
        "bg": "#F3DA8A",
        "sheet": "https://images.higgs.ai/?default=1&output=webp&w=2048&q=85&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261117_053958_6cf14029-4bce-4c9a-b9fc-1c5b185082e3.png",
        "items": [
            [194, 76, 579, 873],     # 0: bottle
            [1205, 228, 596, 597],   # 1: banana coin, angled
            [230, 1181, 624, 648],   # 2: peeled banana chunk
            [1193, 1182, 646, 659]   # 3: banana coin, face-on
        ],
        "bottle": {"x": 512, "y": 135, "w": 383},
        "fruits": [
            {"name": "angled coin, top-left", "item": 1, "x": 387, "y": 147, "w": 123, "rot": 0, "mirror": False, "layer": "fruit"},
            {"name": "chunk, upper right", "item": 2, "x": 970, "y": 223, "w": 136, "rot": -10, "mirror": True, "layer": "fruit"},
            {"name": "face-on coin, mid-left", "item": 3, "x": 298, "y": 483, "w": 132, "rot": 15, "mirror": False, "layer": "fruit"},
            {"name": "chunk, far right", "item": 2, "x": 1245, "y": 462, "w": 150, "rot": 20, "mirror": False, "layer": "fruit"},
            {"name": "face-on coin, lower right", "item": 3, "x": 950, "y": 582, "w": 130, "rot": -12, "mirror": False, "layer": "fruit"},
            {"name": "face-on coin, blurred corner", "item": 3, "x": 0, "y": 585, "w": 235, "rot": 0, "mirror": False, "layer": "corner"},
            {"name": "angled coin, blurred corner", "item": 1, "x": 1280, "y": 30, "w": 190, "rot": 0, "mirror": False, "layer": "corner"}
        ]
    },
    {
        "id": "strawberry",
        "name": "Strawberry",
        "bg": "#F2AFC0",
        "sheet": "https://images.higgs.ai/?default=1&output=webp&w=2048&q=85&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261117_055135_cbfb5a8d-c52b-4358-a6ee-d941c6c42285.png",
        "items": [
            [226, 88, 594, 887],     # 0: bottle
            [1190, 216, 561, 653],   # 1: whole strawberry
            [257, 1168, 604, 662],   # 2: strawberry half
            [1240, 1169, 632, 686]   # 3: tilted whole strawberry
        ],
        "bottle": {"x": 512, "y": 135, "w": 386},
        "fruits": [
            {"name": "whole, top-left", "item": 1, "x": 372, "y": 142, "w": 128, "rot": 0, "mirror": False, "layer": "fruit"},
            {"name": "half, upper right", "item": 2, "x": 955, "y": 225, "w": 117, "rot": 20, "mirror": False, "layer": "fruit"},
            {"name": "tilted whole, mid-left", "item": 3, "x": 290, "y": 455, "w": 140, "rot": -10, "mirror": False, "layer": "fruit"},
            {"name": "tilted whole, far right", "item": 3, "x": 1250, "y": 432, "w": 135, "rot": 15, "mirror": False, "layer": "fruit"},
            {"name": "half, lower right", "item": 2, "x": 962, "y": 558, "w": 146, "rot": -15, "mirror": False, "layer": "fruit"},
            {"name": "whole, blurred corner", "item": 1, "x": -10, "y": 555, "w": 245, "rot": 0, "mirror": False, "layer": "corner"},
            {"name": "whole, blurred corner", "item": 1, "x": 1285, "y": 35, "w": 200, "rot": 20, "mirror": False, "layer": "corner"}
        ]
    }
]

shadows = [
    {"cx": 345, "cy": 650, "w": 170, "h": 24},
    {"cx": 720, "cy": 708, "w": 320, "h": 30},
    {"cx": 1318, "cy": 638, "w": 160, "h": 22},
    {"cx": 1045, "cy": 760, "w": 150, "h": 22}
]

random.seed(42)

slides_html = []
for idx, flav in enumerate(flavours):
    sheet_url = flav["sheet"]
    bot_box = flav["items"][0]
    bx, by, bw, bh = bot_box
    bot_cfg = flav["bottle"]
    bw_w = bot_cfg["w"]
    s_bot = bw_w / bw
    bw_h = bh * s_bot
    bg_size_bot = 2048 * s_bot
    bg_pos_x_bot = -bx * s_bot
    bg_pos_y_bot = -by * s_bot
    
    # Shadows
    shadows_html = []
    for s in shadows:
        sx = s["cx"] - s["w"] / 2
        sy = s["cy"] - s["h"] / 2
        shadows_html.append(
            f'<div class="shadow-ellipse" style="left: calc({sx} * var(--u)); top: calc({sy} * var(--u)); width: calc({s["w"]} * var(--u)); height: calc({s["h"]} * var(--u));"></div>'
        )
    shadows_str = "\n        ".join(shadows_html)
    
    # Bottle
    bottle_outer_style = (
        f"position: absolute; left: calc({bot_cfg['x']} * var(--u)); top: calc({bot_cfg['y']} * var(--u)); "
        f"width: calc({bw_w} * var(--u)); height: calc({bw_h:.3f} * var(--u)); pointer-events: none;"
    )
    bottle_inner_style = (
        f"width: 100%; height: 100%; "
        f"background-image: url('{sheet_url}'); background-repeat: no-repeat; "
        f"background-size: calc({bg_size_bot:.3f} * var(--u)) calc({bg_size_bot:.3f} * var(--u)); "
        f"background-position: calc({bg_pos_x_bot:.3f} * var(--u)) calc({bg_pos_y_bot:.3f} * var(--u));"
    )
    bottle_html = f'<div class="bottle-piece" style="{bottle_outer_style}"><div class="bottle-inner" style="{bottle_inner_style}"></div></div>'
    
    # Fruits
    fruit_pieces_html = []
    corner_pieces_html = []
    
    for p in flav["fruits"]:
        item_box = flav["items"][p["item"]]
        ibx, iby, ibw, ibh = item_box
        pw = p["w"]
        s_fruit = pw / ibw
        ph = ibh * s_fruit
        bg_size_fruit = 2048 * s_fruit
        bg_pos_x_fruit = -ibx * s_fruit
        bg_pos_y_fruit = -iby * s_fruit
        
        mirror_style = " transform: scaleX(-1);" if p["mirror"] else ""
        outer_style = (
            f"position: absolute; left: calc({p['x']} * var(--u)); top: calc({p['y']} * var(--u)); "
            f"width: calc({pw} * var(--u)); height: calc({ph:.3f} * var(--u)); pointer-events: none;{mirror_style}"
        )
        
        dur = round(random.uniform(3.2, 5.0), 2)
        delay = round(random.uniform(-4.0, 0.0), 2)
        rot = p["rot"]
        
        inner_style = (
            f"width: 100%; height: 100%; "
            f"background-image: url('{sheet_url}'); background-repeat: no-repeat; "
            f"background-size: calc({bg_size_fruit:.3f} * var(--u)) calc({bg_size_fruit:.3f} * var(--u)); "
            f"background-position: calc({bg_pos_x_fruit:.3f} * var(--u)) calc({bg_pos_y_fruit:.3f} * var(--u)); "
            f"--rot-start: {rot - 3}deg; --rot-end: {rot + 3}deg; --rot-base: {rot}deg; "
            f"--bob-dur: {dur}s; --bob-delay: {delay}s;"
        )
        piece_html = f'<div class="fruit-piece" style="{outer_style}"><div class="fruit-inner" style="{inner_style}"></div></div>'
        if p["layer"] == "fruit":
            fruit_pieces_html.append(piece_html)
        else:
            corner_pieces_html.append(piece_html)
            
    fruit_str = "\n        ".join(fruit_pieces_html)
    corner_str = "\n        ".join(corner_pieces_html)
    
    initial_display = "block" if idx == 0 else "none"
    initial_z = "2" if idx == 0 else "1"
    
    slide_block = f'''
    <section class="slide slide-{flav['id']}" data-index="{idx}" data-flavour="{flav['id']}" style="background-color: {flav['bg']}; display: {initial_display}; z-index: {initial_z};">
      <div class="frame">
        <!-- 1. word layer -->
        <div class="layer layer-word" data-layer="word">
          <div class="flavour-word" data-word="{flav['name']}">{flav['name']}</div>
        </div>
        <!-- 2. shadow layer -->
        <div class="layer layer-shadow" data-layer="shadow">
          {shadows_str}
        </div>
        <!-- 3. bottle layer -->
        <div class="layer layer-bottle" data-layer="bottle">
          {bottle_html}
        </div>
        <!-- 4. fruit layer -->
        <div class="layer layer-fruit" data-layer="fruit">
          {fruit_str}
        </div>
        <!-- 5. corner layer -->
        <div class="layer layer-corner" data-layer="corner">
          {corner_str}
        </div>
      </div>
    </section>'''
    slides_html.append(slide_block)

all_slides_html = "\n".join(slides_html)

html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Blendy — Real fruit smoothies</title>
  <link rel="preload" as="image" href="https://images.higgs.ai/?default=1&output=webp&w=2048&q=85&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261117_053958_8803e421-29b1-4c24-8efd-54cae3f479b4.png">
  <link rel="preload" as="image" href="https://images.higgs.ai/?default=1&output=webp&w=2048&q=85&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261117_053958_b5695e60-72da-4b5b-bfb7-a091d528af75.png">
  <link rel="preload" as="image" href="https://images.higgs.ai/?default=1&output=webp&w=2048&q=85&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261117_053958_6cf14029-4bce-4c9a-b9fc-1c5b185082e3.png">
  <link rel="preload" as="image" href="https://images.higgs.ai/?default=1&output=webp&w=2048&q=85&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261117_055135_cbfb5a8d-c52b-4358-a6ee-d941c6c42285.png">
  <style>
{font_css}

    /* Reset and Root Variables */
    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    :root {{
      --u: 1px;
      --n: 1px;
      --fy: 0px;
    }}

    html, body {{
      width: 100%;
      height: 100%;
      overflow: hidden;
      background-color: #C2B0DC;
      font-family: 'Poppins', system-ui, sans-serif;
      color: #FFFFFF;
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
      touch-action: pan-y;
      user-select: none;
      -webkit-user-select: none;
    }}

    /* Full-viewport Stage */
    .stage {{
      position: fixed;
      inset: 0;
      overflow: hidden;
      user-select: none;
      -webkit-user-select: none;
    }}

    /* Slides */
    .slide {{
      position: absolute;
      inset: 0;
      overflow: hidden;
      will-change: clip-path;
    }}

    /* 1440 x 900 Design Frame */
    .frame {{
      position: absolute;
      width: calc(1440 * var(--u));
      height: calc(900 * var(--u));
      left: calc(50% - 720 * var(--u));
      top: calc(50% - 450 * var(--u) + var(--fy));
      pointer-events: none;
    }}

    /* Five stacked layers */
    .layer {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      will-change: transform;
      pointer-events: none;
    }}

    .layer-corner .fruit-piece {{
      filter: blur(calc(9 * var(--u)));
      will-change: filter, transform;
    }}

    /* Floor Shadows */
    .shadow-ellipse {{
      position: absolute;
      border-radius: 50%;
      background: radial-gradient(closest-side, rgba(60, 40, 80, 0.22), transparent);
      filter: blur(calc(4 * var(--u)));
      pointer-events: none;
    }}

    /* Giant Flavour Word */
    .flavour-word {{
      position: absolute;
      left: 50%;
      transform: translateX(-50%);
      font-family: 'Poppins', system-ui, sans-serif;
      font-weight: 700;
      line-height: 1;
      white-space: nowrap;
      color: #FFFFFF;
      text-align: center;
      user-select: none;
      pointer-events: none;
      letter-spacing: 0.005em;
    }}

    /* Fruit bobbing animation */
    @keyframes fruit-bob {{
      0% {{
        transform: translateY(calc(-7 * var(--u))) rotate(var(--rot-start));
      }}
      100% {{
        transform: translateY(calc(7 * var(--u))) rotate(var(--rot-end));
      }}
    }}

    .fruit-inner {{
      animation: fruit-bob var(--bob-dur) ease-in-out var(--bob-delay) infinite alternate;
      will-change: transform;
    }}

    /* Small UI Text styling */
    .ui-text {{
      text-shadow: 0 1px 6px rgba(90, 70, 40, 0.18);
    }}

    /* Fixed UI Layer */
    .ui-layer {{
      position: fixed;
      inset: 0;
      z-index: 10;
      pointer-events: none;
    }}

    .ui-layer a,
    .ui-layer button {{
      pointer-events: auto;
      background: none;
      border: none;
      color: #FFFFFF;
      cursor: pointer;
      font-family: inherit;
      text-decoration: none;
    }}

    /* Header Row */
    .header {{
      position: absolute;
      left: calc(50 * var(--n));
      right: calc(50 * var(--n));
      top: calc(26 * var(--n));
      height: calc(50 * var(--n));
      display: flex;
      align-items: center;
      justify-content: space-between;
      pointer-events: none;
    }}

    /* Logo */
    .logo {{
      font-family: 'Baloo 2', system-ui, sans-serif;
      font-weight: 800;
      font-size: calc(51 * var(--n));
      letter-spacing: -0.02em;
      line-height: 1;
      color: #FFFFFF;
      text-decoration: none;
      text-shadow: 0 1px 6px rgba(90, 70, 40, 0.18);
    }}

    /* Tabs Container */
    .tabs-wrapper {{
      position: absolute;
      left: 50%;
      transform: translateX(-50%);
      display: flex;
      gap: calc(88 * var(--n));
      align-items: center;
    }}

    .tab-btn {{
      font-family: 'Poppins', system-ui, sans-serif;
      font-weight: 500;
      font-size: calc(21 * var(--n));
      padding: calc(6 * var(--n)) 0;
      color: #FFFFFF;
      text-shadow: 0 1px 6px rgba(90, 70, 40, 0.18);
      position: relative;
      white-space: nowrap;
    }}

    .tabs-underline {{
      position: absolute;
      bottom: calc(-2 * var(--n));
      left: 0;
      height: 2px;
      border-radius: 2px;
      background-color: #FFFFFF;
      pointer-events: none;
      box-shadow: 0 1px 6px rgba(90, 70, 40, 0.18);
      transition: transform 0.6s cubic-bezier(0.65, 0, 0.35, 1),
                  width 0.6s cubic-bezier(0.65, 0, 0.35, 1);
    }}

    /* Account Links */
    .account-links {{
      margin-left: auto;
      display: flex;
      gap: calc(22 * var(--n));
      align-items: center;
      font-family: 'Poppins', system-ui, sans-serif;
      font-weight: 500;
      font-size: calc(21 * var(--n));
      text-shadow: 0 1px 6px rgba(90, 70, 40, 0.18);
    }}

    .account-links a {{
      font-size: inherit;
      font-weight: inherit;
    }}

    .account-sep {{
      opacity: 0.9;
    }}

    /* Bottom Controls */
    .shop-now-btn {{
      position: absolute;
      left: 50%;
      transform: translateX(-50%);
      bottom: calc(36 * var(--n));
      font-family: 'Poppins', system-ui, sans-serif;
      font-weight: 600;
      font-size: calc(21 * var(--n));
      letter-spacing: 0.2em;
      padding: calc(10 * var(--n)) calc(16 * var(--n));
      text-shadow: 0 1px 6px rgba(90, 70, 40, 0.18);
      white-space: nowrap;
      text-align: center;
    }}

    .nav-arrow {{
      position: absolute;
      bottom: calc(30 * var(--n));
      width: calc(52 * var(--n));
      height: calc(52 * var(--n));
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .nav-arrow.prev {{
      left: calc(36 * var(--n));
    }}

    .nav-arrow.next {{
      right: calc(36 * var(--n));
    }}

    .nav-arrow svg {{
      width: calc(28 * var(--n));
      height: calc(28 * var(--n));
      display: block;
      filter: drop-shadow(0 1px 6px rgba(90, 70, 40, 0.18));
    }}

    /* Mobile Responsive Overrides */
    body.mobile .header {{
      left: 20px;
      right: 20px;
      top: 16px;
      height: 40px;
    }}

    body.mobile .logo {{
      font-size: 34px;
    }}

    body.mobile .account-links {{
      font-size: 15px;
      gap: 10px;
    }}

    body.mobile .tabs-wrapper {{
      top: 52px;
      left: 50%;
      transform: translateX(-50%);
      gap: 22px;
      position: fixed;
    }}

    body.mobile .tab-btn {{
      font-size: 15px;
      padding: 4px 0;
    }}

    body.mobile .shop-now-btn {{
      bottom: 22px;
      font-size: 15px;
      padding: 8px 14px;
    }}

    body.mobile .nav-arrow {{
      width: 48px;
      height: 48px;
      bottom: 12px;
    }}

    body.mobile .nav-arrow.prev {{
      left: 8px;
    }}

    body.mobile .nav-arrow.next {{
      right: 8px;
    }}

    body.mobile .nav-arrow svg {{
      width: 24px;
      height: 24px;
    }}

    /* Opening Sequence styles */
    body.opening-anim .reveal-ui {{
      opacity: 0;
      translate: 0 14px;
    }}

    .reveal-ui {{
      transition: opacity 1000ms cubic-bezier(0.22, 0.8, 0.3, 1),
                  translate 1000ms cubic-bezier(0.22, 0.8, 0.3, 1);
    }}

    body.opening-anim .reveal-ui.revealed,
    .reveal-ui.revealed {{
      opacity: 1;
      translate: 0 0;
    }}

    /* Reduced Motion */
    @media (prefers-reduced-motion: reduce) {{
      .fruit-inner {{
        animation: none !important;
        transform: translateY(0) rotate(var(--rot-base)) !important;
      }}
      .tabs-underline {{
        transition: none !important;
      }}
      .reveal-ui {{
        transition: none !important;
        opacity: 1 !important;
        translate: 0 0 !important;
      }}
    }}
  </style>
</head>
<body class="opening-anim">

  <main class="stage" id="stage" aria-label="Blendy smoothie flavours slider">
    {all_slides_html}
  </main>

  <!-- Fixed UI -->
  <header class="ui-layer" aria-label="Navigation">
    <div class="header">
      <a href="#" class="logo reveal-ui" id="logo" aria-label="Blendy home">Blendy</a>
      
      <div class="tabs-wrapper reveal-ui" id="tabsWrapper" role="tablist" aria-label="Flavours">
        <button class="tab-btn ui-text" role="tab" id="tab-0" aria-selected="true" aria-current="true" aria-controls="slide-0" data-index="0">Berry</button>
        <button class="tab-btn ui-text" role="tab" id="tab-1" aria-selected="false" data-index="1">Kiwi</button>
        <button class="tab-btn ui-text" role="tab" id="tab-2" aria-selected="false" data-index="2">Banana</button>
        <button class="tab-btn ui-text" role="tab" id="tab-3" aria-selected="false" data-index="3">Strawberry</button>
        <div class="tabs-underline" id="tabsUnderline"></div>
      </div>

      <nav class="account-links reveal-ui" id="accountLinks" aria-label="User account">
        <a href="#" class="ui-text">Cart</a>
        <span class="account-sep ui-text" aria-hidden="true">|</span>
        <a href="#" class="ui-text">Register</a>
      </nav>
    </div>

    <a href="#" class="shop-now-btn ui-text reveal-ui" id="shopNow">SHOP NOW</a>

    <button class="nav-arrow prev reveal-ui" id="prevBtn" aria-label="Previous flavour">
      <svg viewBox="0 0 28 28" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M24 14H4 M12 6l-8 8 8 8"/>
      </svg>
    </button>

    <button class="nav-arrow next reveal-ui" id="nextBtn" aria-label="Next flavour">
      <svg viewBox="0 0 28 28" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M4 14h20 M16 6l8 8-8 8"/>
      </svg>
    </button>
  </header>

  <script>
  (function() {{
    const T_TABLE = [0, 0.031, 0.134, 0.206, 0.278, 0.34, 0.412, 0.485, 0.546, 0.583, 0.62, 0.69, 0.79, 0.85, 0.93, 1];
    const C_TABLE = [0, 0.006, 0.012, 0.023, 0.047, 0.07, 0.105, 0.158, 0.246, 0.55, 0.825, 0.9, 0.94, 0.956, 0.975, 1];

    function getCoverage(t) {{
      if (t <= 0) return 0;
      if (t >= 1) return 1;
      let i = 0;
      while (i < T_TABLE.length - 1 && T_TABLE[i + 1] <= t) {{
        i++;
      }}
      const t0 = T_TABLE[i];
      const t1 = T_TABLE[i + 1];
      const c0 = C_TABLE[i];
      const c1 = C_TABLE[i + 1];
      const k = (t - t0) / (t1 - t0);
      const smoothK = 3 * k * k - 2 * k * k * k;
      return c0 + (c1 - c0) * smoothK;
    }}

    function easeOutQuad(x) {{
      const clamped = Math.max(0, Math.min(1, x));
      return clamped * (2 - clamped);
    }}

    const PARALLAX_FACTORS = {{
      word: 0.40,
      shadow: 0.30,
      bottle: 0.15,
      fruit: 0.55,
      corner: 0.75
    }};

    const stage = document.getElementById('stage');
    const slides = Array.from(document.querySelectorAll('.slide'));
    const tabButtons = Array.from(document.querySelectorAll('.tab-btn'));
    const underline = document.getElementById('tabsUnderline');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const logoEl = document.getElementById('logo');
    const tabsWrapper = document.getElementById('tabsWrapper');
    const accountLinks = document.getElementById('accountLinks');
    const shopNowBtn = document.getElementById('shopNow');

    const urlSlide = new URLSearchParams(window.location.search).get('slide');
    let initialSlide = 0;
    if (urlSlide !== null) {{
      const parsed = parseInt(urlSlide, 10);
      if (!isNaN(parsed) && parsed >= 0 && parsed < 4) initialSlide = parsed;
    }}
    let currentSlide = initialSlide;
    window.changeSlide = changeSlide;
    window.goToNext = goToNext;
    window.goToPrev = goToPrev;
    let isTransitioning = false;
    let currentU = 1;
    let currentN = 1;
    let isMobileView = false;
    let lastUserActionTime = -10000;
    let lastAdvanceTime = performance.now();

    const measureCanvas = document.createElement('canvas');
    const measureCtx = measureCanvas.getContext('2d');

    function measureWordInk(word, fontSize, letterSpacingEm) {{
      measureCtx.font = '700 100px Poppins, sans-serif';
      if ('letterSpacing' in measureCtx) {{
        measureCtx.letterSpacing = letterSpacingEm + 'em';
      }}
      const m = measureCtx.measureText(word);
      let ink = (m.actualBoundingBoxLeft !== undefined && m.actualBoundingBoxRight !== undefined)
        ? (m.actualBoundingBoxLeft + m.actualBoundingBoxRight)
        : m.width;
      if (!('letterSpacing' in measureCtx)) {{
        ink += letterSpacingEm * 100 * (word.length - 1);
      }}
      return ink * (fontSize / 100);
    }}

    function updateWordLayout() {{
      const vw = window.innerWidth;
      const visibleFrameWidth = isMobileView ? Math.min(1440, vw / currentU) * 0.92 : 1440;
      const targetMaxWidth = isMobileView ? visibleFrameWidth : 1400;

      document.querySelectorAll('.flavour-word').forEach(el => {{
        const word = el.getAttribute('data-word') || el.textContent.trim();
        let fontSize = 445;
        let letterSpacing = 0.005;

        if (!isMobileView) {{
          if (word === 'Banana') {{
            fontSize = 372;
            letterSpacing = -0.035;
          }} else if (word === 'Strawberry') {{
            fontSize = 257;
            letterSpacing = -0.035;
          }} else {{
            fontSize = 445;
            letterSpacing = 0.005;
          }}
        }} else {{
          if (word === 'Banana') {{
            fontSize = Math.min(445, 372 * (targetMaxWidth / 1400));
            letterSpacing = -0.035;
          }} else if (word === 'Strawberry') {{
            fontSize = Math.min(445, 257 * (targetMaxWidth / 1400));
            letterSpacing = -0.035;
          }} else {{
            const inkAt445 = measureWordInk(word, 445, 0.005);
            if (inkAt445 > targetMaxWidth) {{
              letterSpacing = -0.035;
              const ink100 = measureWordInk(word, 100, -0.035);
              fontSize = Math.min(445, targetMaxWidth / (ink100 / 100));
            }} else {{
              fontSize = 445;
              letterSpacing = 0.005;
            }}
          }}
        }}

        const baseline = 403.5 + (0.698 * fontSize) / 2;
        const top = baseline - 0.85 * fontSize;

        el.style.fontSize = `calc(${{fontSize}} * var(--u))`;
        el.style.letterSpacing = `${{letterSpacing}}em`;
        el.style.top = `calc(${{top}} * var(--u))`;
      }});
    }}

    function updateUnderline() {{
      const activeBtn = tabButtons[currentSlide];
      if (!activeBtn) return;
      underline.style.width = `${{activeBtn.offsetWidth}}px`;
      underline.style.transform = `translateX(${{activeBtn.offsetLeft}}px)`;
    }}

    function updateLayout() {{
      const vw = window.innerWidth;
      const vh = window.innerHeight;
      isMobileView = (vw <= 820) || (vh > vw);

      let u, fy, n;
      if (isMobileView) {{
        u = Math.min(vw / 640, (vh - 200) / 620);
        fy = 8;
        n = 1;
        document.body.classList.add('mobile');
      }} else {{
        u = Math.min(vw / 1440, vh / 900);
        fy = 0;
        n = Math.max(0.5, Math.min(Math.min(vw / 1440, vh / 900), 1.3));
        document.body.classList.remove('mobile');
      }}

      currentU = u;
      currentN = n;

      document.documentElement.style.setProperty('--u', `${{u}}px`);
      document.documentElement.style.setProperty('--n', `${{n}}px`);
      document.documentElement.style.setProperty('--fy', `${{fy}}px`);

      updateWordLayout();
      updateUnderline();
    }}

    window.addEventListener('resize', updateLayout);

    function onUserInteraction() {{
      lastUserActionTime = performance.now();
    }}

    function changeSlide(nextIndex, dir) {{
      if (isTransitioning || nextIndex === currentSlide) return;

      const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      const slideA = slides[currentSlide];
      const slideB = slides[nextIndex];
      const prevIndex = currentSlide;

      currentSlide = nextIndex;

      // Update tabs state immediately
      tabButtons.forEach((btn, idx) => {{
        const isCurrent = idx === currentSlide;
        btn.setAttribute('aria-selected', isCurrent ? 'true' : 'false');
        if (isCurrent) {{
          btn.setAttribute('aria-current', 'true');
        }} else {{
          btn.removeAttribute('aria-current');
        }}
      }});
      updateUnderline();

      if (reducedMotion) {{
        slides.forEach((s, idx) => {{
          if (idx === nextIndex) {{
            s.style.display = 'block';
            s.style.zIndex = '2';
            s.style.clipPath = '';
          }} else {{
            s.style.display = 'none';
            s.style.zIndex = '1';
            s.style.clipPath = '';
          }}
        }});
        return;
      }}

      isTransitioning = true;

      // Set stacking order: B underneath (z-index 1), A on top (z-index 2)
      slideB.style.display = 'block';
      slideB.style.zIndex = '1';
      slideB.style.clipPath = '';

      slideA.style.display = 'block';
      slideA.style.zIndex = '2';

      slides.forEach((s, idx) => {{
        if (idx !== prevIndex && idx !== nextIndex) {{
          s.style.display = 'none';
          s.style.clipPath = '';
        }}
      }});

      const frameWidth = 1440 * currentU;
      const layersA = Array.from(slideA.querySelectorAll('.layer'));
      const layersB = {{}};
      slideB.querySelectorAll('.layer').forEach(l => {{
        layersB[l.getAttribute('data-layer')] = l;
      }});

      for (const [key, factor] of Object.entries(PARALLAX_FACTORS)) {{
        const layer = layersB[key];
        if (layer) {{
          const offset = dir * factor * frameWidth;
          layer.style.transform = `translateX(${{offset}}px)`;
        }}
      }}

      const startTime = performance.now();
      const duration = 970;

      function step(now) {{
        const elapsed = now - startTime;
        const t = Math.min(1, elapsed / duration);
        const c = getCoverage(t);

        if (dir > 0) {{
          slideA.style.clipPath = `inset(0 ${{c * 100}}% 0 0)`;
        }} else {{
          slideA.style.clipPath = `inset(0 0 0 ${{c * 100}}%)`;
        }}

        const drift = -dir * c * 0.14 * frameWidth;
        for (const l of layersA) {{
          l.style.transform = `translateX(${{drift}}px)`;
        }}

        const rawB = (t - 0.5) / 0.42;
        const kB = easeOutQuad(rawB);

        for (const [key, factor] of Object.entries(PARALLAX_FACTORS)) {{
          const layer = layersB[key];
          if (layer) {{
            const offset = dir * (1 - kB) * factor * frameWidth;
            layer.style.transform = `translateX(${{offset}}px)`;
          }}
        }}

        if (t < 1) {{
          requestAnimationFrame(step);
        }} else {{
          slideA.style.display = 'none';
          slideA.style.clipPath = '';
          slideA.style.zIndex = '1';
          for (const l of layersA) {{
            l.style.transform = '';
          }}

          slideB.style.zIndex = '2';
          slideB.style.clipPath = '';
          for (const [key, layer] of Object.entries(layersB)) {{
            layer.style.transform = '';
          }}

          isTransitioning = false;
        }}
      }}

      requestAnimationFrame(step);
    }}

    function goToNext() {{
      const nextIdx = (currentSlide + 1) % 4;
      changeSlide(nextIdx, 1);
    }}

    function goToPrev() {{
      const prevIdx = (currentSlide - 1 + 4) % 4;
      changeSlide(prevIdx, -1);
    }}

    tabButtons.forEach(btn => {{
      btn.addEventListener('click', (e) => {{
        e.preventDefault();
        onUserInteraction();
        const targetIdx = parseInt(btn.getAttribute('data-index'), 10);
        if (targetIdx === currentSlide) return;
        const dir = targetIdx > currentSlide ? 1 : -1;
        changeSlide(targetIdx, dir);
      }});
    }});

    prevBtn.addEventListener('click', (e) => {{
      e.preventDefault();
      onUserInteraction();
      goToPrev();
    }});

    nextBtn.addEventListener('click', (e) => {{
      e.preventDefault();
      onUserInteraction();
      goToNext();
    }});

    shopNowBtn.addEventListener('click', (e) => {{
      onUserInteraction();
    }});

    window.addEventListener('keydown', (e) => {{
      if (e.key === 'ArrowRight') {{
        onUserInteraction();
        goToNext();
      }} else if (e.key === 'ArrowLeft') {{
        onUserInteraction();
        goToPrev();
      }}
    }});

    let pointerStartX = 0;
    let pointerStartY = 0;
    let isPointerDown = false;

    stage.addEventListener('pointerdown', (e) => {{
      pointerStartX = e.clientX;
      pointerStartY = e.clientY;
      isPointerDown = true;
    }});

    window.addEventListener('pointerup', (e) => {{
      if (!isPointerDown) return;
      isPointerDown = false;
      const dx = e.clientX - pointerStartX;
      const dy = e.clientY - pointerStartY;
      if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy)) {{
        onUserInteraction();
        if (dx < -45) {{
          goToNext();
        }} else if (dx > 45) {{
          goToPrev();
        }}
      }}
    }});

    stage.addEventListener('pointercancel', () => {{
      isPointerDown = false;
    }});

    setInterval(() => {{
      if (document.hidden || isTransitioning) return;
      const now = performance.now();
      if (now - lastUserActionTime >= 6000 && now - lastAdvanceTime >= 2600) {{
        lastAdvanceTime = now;
        goToNext();
      }}
    }}, 200);

    function applyInitialSlide() {{
      if (currentSlide !== 0) {{
        slides.forEach((s, idx) => {{
          if (idx === currentSlide) {{
            s.style.display = 'block';
            s.style.zIndex = '2';
          }} else {{
            s.style.display = 'none';
            s.style.zIndex = '1';
          }}
        }});
        tabButtons.forEach((btn, idx) => {{
          const isCurr = idx === currentSlide;
          btn.setAttribute('aria-selected', isCurr ? 'true' : 'false');
          if (isCurr) btn.setAttribute('aria-current', 'true');
          else btn.removeAttribute('aria-current');
        }});
        updateUnderline();
      }}
    }}

    function applyInitialSlide() {{
      if (currentSlide !== 0) {{
        slides.forEach((s, idx) => {{
          if (idx === currentSlide) {{
            s.style.display = 'block';
            s.style.zIndex = '2';
          }} else {{
            s.style.display = 'none';
            s.style.zIndex = '1';
          }}
        }});
        tabButtons.forEach((btn, idx) => {{
          const isCurr = idx === currentSlide;
          btn.setAttribute('aria-selected', isCurr ? 'true' : 'false');
          if (isCurr) btn.setAttribute('aria-current', 'true');
          else btn.removeAttribute('aria-current');
        }});
        updateUnderline();
      }}
    }}

    function initOpening() {{
      applyInitialSlide();
      applyInitialSlide();
      const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (reducedMotion) {{
        document.body.classList.remove('opening-anim');
        document.querySelectorAll('.reveal-ui').forEach(el => el.classList.add('revealed'));
        updateLayout();
        return;
      }}

      updateLayout();

      const berrySlide = slides[0];
      const frameWidth = 1440 * currentU;
      const berryLayers = {{
        word: berrySlide.querySelector('.layer-word'),
        shadow: berrySlide.querySelector('.layer-shadow'),
        bottle: berrySlide.querySelector('.layer-bottle'),
        fruit: berrySlide.querySelector('.layer-fruit'),
        corner: berrySlide.querySelector('.layer-corner')
      }};

      const layerAnims = [
        {{ key: 'word', factor: 0.40 }},
        {{ key: 'shadow', factor: 0.30 }},
        {{ key: 'bottle', factor: 0.15 }},
        {{ key: 'fruit', factor: 0.55 }},
        {{ key: 'corner', factor: 0.75 }}
      ];

      layerAnims.forEach(item => {{
        const el = berryLayers[item.key];
        if (el) {{
          el.animate([
            {{ transform: `translateX(${{item.factor * frameWidth}}px)` }},
            {{ transform: 'translateX(0)' }}
          ], {{
            duration: 900,
            delay: 0,
            easing: 'cubic-bezier(0.22, 0.8, 0.3, 1)',
            fill: 'forwards'
          }});
        }}
      }});

      const uiSchedules = [
        {{ el: logoEl, delay: 250 }},
        {{ el: tabsWrapper, delay: 330 }},
        {{ el: accountLinks, delay: 410 }},
        {{ el: prevBtn, delay: 490 }},
        {{ el: shopNowBtn, delay: 570 }},
        {{ el: nextBtn, delay: 650 }}
      ];

      uiSchedules.forEach(item => {{
        setTimeout(() => {{
          if (item.el) item.el.classList.add('revealed');
        }}, item.delay);
      }});

      setTimeout(() => {{
        document.body.classList.remove('opening-anim');
        document.querySelectorAll('.reveal-ui').forEach(el => el.classList.add('revealed'));
      }}, 3000);
    }}

    document.fonts.ready.then(() => {{
      initOpening();
    }}).catch(() => {{
      initOpening();
    }});

  }})();
  </script>
</body>
</html>'''

with open('index.html', 'w') as f:
    f.write(html_content)

print("Regenerated index.html successfully.")
