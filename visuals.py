import csv
import math
import tkinter as tk
from tkinter import ttk

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Type alias matching your project setup
Graph = dict[str, dict[str, float]]

# Colors (same as the Campus Walk page)
BG     = '#eef5e9'   # app background
CARD   = '#ffffff'   # panel
INK    = '#1d2b23'   # text
MUTED  = '#5d6f64'   # gray text
LAWN   = '#d6ecc9'   # map ground
PATH   = '#ffffff'   # walking paths
BLD    = '#7aa7f5'   # building dots
ROUTE  = '#ff4f8b'   # route pink
START  = '#22b467'   # start green
END    = '#f5a300'   # destination gold
SOFT   = '#f3f8f0'   # input boxes

FONT = 'Segoe UI'
WALK_SPEED = 80      # meters per minute


def load_building_coordinates(csv_file: str) -> dict[str, tuple[float, float]]:
    """Loads building coordinates from CSV into a dictionary."""
    coords = {}
    with open(csv_file, newline='', encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            coords[row['name']] = (float(row['x']), float(row['y']))
    return coords


def run_campus_app(graph: Graph, coords: dict[str, tuple[float, float]], find_path, build_path, exit_word: str):
    """Opens the Campus Walk app: dropdowns on the left, animated map on the right."""
    names = sorted(coords)

    # ---------- window ----------
    root = tk.Tk()
    root.title('Campus Walk')
    root.geometry('1200x760')
    root.configure(bg=BG)

    style = ttk.Style(root)
    style.theme_use('clam')
    style.configure('TCombobox', fieldbackground=SOFT, background=SOFT, foreground=INK,
                    arrowcolor=ROUTE, bordercolor=SOFT, lightcolor=SOFT, darkcolor=SOFT, padding=8)
    style.map('TCombobox', fieldbackground=[('readonly', SOFT)], bordercolor=[('focus', ROUTE)])
    root.option_add('*TCombobox*Listbox.font', (FONT, 11))
    root.option_add('*TCombobox*Listbox.selectBackground', ROUTE)

    # ---------- left panel ----------
    panel = tk.Frame(root, bg=CARD, padx=22, pady=20)
    panel.pack(side='left', fill='y', padx=(14, 7), pady=14)

    tk.Label(panel, text='Campus Walk', font=(FONT, 22, 'bold'), bg=CARD, fg=INK).pack(anchor='w')
    tk.Label(panel, text='Shortest walking routes around Notre Dame', font=(FONT, 10), bg=CARD, fg=MUTED).pack(anchor='w', pady=(0, 16))

    def dropdown(label, color):
        """A label + a searchable dropdown with every building."""
        row = tk.Frame(panel, bg=CARD)
        row.pack(fill='x', pady=(6, 0))
        tk.Label(row, text='●', font=(FONT, 12), bg=CARD, fg=color).pack(side='left')
        tk.Label(row, text=label, font=(FONT, 10, 'bold'), bg=CARD, fg=MUTED).pack(side='left', padx=4)
        box = ttk.Combobox(panel, values=names, font=(FONT, 12), width=28)
        box.pack(fill='x', pady=(4, 0), ipady=2)

        def filter_list(event):
            """While typing, only show buildings that contain what was typed."""
            if event.keysym in ('Return', 'Up', 'Down', 'Escape'):
                return
            typed = box.get().lower()
            box['values'] = [n for n in names if typed in n.lower()] or names
        box.bind('<KeyRelease>', filter_list)
        return box

    from_box = dropdown('From', START)
    swap_btn = tk.Button(panel, text='⇅  swap', font=(FONT, 10, 'bold'), bg=SOFT, fg=INK,
                         relief='flat', bd=0, padx=10, pady=4, cursor='hand2')
    swap_btn.pack(anchor='e', pady=(8, 0))
    to_box = dropdown('To', END)

    go_btn = tk.Button(panel, text='Find my route', font=(FONT, 14, 'bold'), bg=ROUTE, fg='white',
                       activebackground='#e0437a', activeforeground='white', relief='flat', bd=0,
                       pady=10, cursor='hand2')
    go_btn.pack(fill='x', pady=(16, 4))
    error = tk.Label(panel, text='', font=(FONT, 10, 'bold'), bg=CARD, fg=ROUTE)
    error.pack(anchor='w')

    # results: three number tiles + the list of stops
    stats = tk.Frame(panel, bg=CARD)
    stats.pack(fill='x', pady=(10, 8))
    stat_values = []
    for i, caption in enumerate(('distance', 'walk time', 'stops')):
        tile = tk.Frame(stats, bg=SOFT, padx=10, pady=8)
        tile.grid(row=0, column=i, sticky='nsew', padx=(0 if i == 0 else 6, 0))
        stats.columnconfigure(i, weight=1)
        value = tk.Label(tile, text='–', font=(FONT, 18, 'bold'), bg=SOFT, fg=ROUTE if i == 0 else INK)
        value.pack(anchor='w')
        tk.Label(tile, text=caption, font=(FONT, 9, 'bold'), bg=SOFT, fg=MUTED).pack(anchor='w')
        stat_values.append(value)

    steps = tk.Listbox(panel, font=(FONT, 11), bg=CARD, fg=INK, bd=0, highlightthickness=0,
                       selectbackground=SOFT, selectforeground=ROUTE, activestyle='none', height=10)
    steps.pack(fill='both', expand=True)

    # ---------- map ----------
    fig = plt.Figure(figsize=(8, 7), facecolor=LAWN)
    ax = fig.add_axes([0, 0, 1, 1], facecolor=LAWN)
    ax.axis('off')

    for building, neighbors in graph.items():
        for neighbor in neighbors:
            if building in coords and neighbor in coords:
                (x1, y1), (x2, y2) = coords[building], coords[neighbor]
                ax.plot([x1, x2], [y1, y2], color=PATH, linewidth=3, solid_capstyle='round', zorder=1)

    xs = [coords[n][0] for n in names]
    ys = [coords[n][1] for n in names]
    dots = ax.scatter(xs, ys, s=70, color=BLD, edgecolors='white', linewidths=1.8, zorder=4, picker=6)

    halo = [pe.withStroke(linewidth=4, foreground='white')]
    glow, = ax.plot([], [], color=ROUTE, linewidth=14, alpha=0.22, solid_capstyle='round', zorder=2)
    line, = ax.plot([], [], color=ROUTE, linewidth=5, solid_capstyle='round', solid_joinstyle='round', zorder=3)
    stops, = ax.plot([], [], 'o', color='white', markeredgecolor=ROUTE, markeredgewidth=2.5, markersize=7, zorder=5)
    start_pin, = ax.plot([], [], 'o', color=START, markeredgecolor='white', markeredgewidth=3, markersize=17, zorder=6)
    end_pin, = ax.plot([], [], 'o', color=END, markeredgecolor='white', markeredgewidth=3, markersize=17, zorder=6)
    walker, = ax.plot([], [], 'o', color='white', markeredgecolor=ROUTE, markeredgewidth=3, markersize=9, zorder=7)
    start_txt = ax.text(0, 0, '', fontsize=11, fontweight='bold', color=INK, zorder=8, path_effects=halo)
    end_txt = ax.text(0, 0, '', fontsize=11, fontweight='bold', color=INK, zorder=8, path_effects=halo)
    tip = ax.annotate('', (0, 0), xytext=(0, 14), textcoords='offset points', ha='center', fontsize=10,
                      fontweight='bold', color='white', zorder=9,
                      bbox=dict(boxstyle='round,pad=0.45', fc=INK, ec='none'))
    tip.set_visible(False)

    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.get_tk_widget().pack(side='right', fill='both', expand=True, padx=(7, 14), pady=14)

    def fit(view):
        """Grows a view (x0, x1, y0, y1) so 1 m across = 1 m up and down on screen (map not stretched)."""
        x0, x1, y0, y1 = view
        w, h = max(ax.bbox.width, 1), max(ax.bbox.height, 1)
        cx, cy, dx, dy = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
        if dx / dy < w / h:
            dx = dy * w / h
        else:
            dy = dx * h / w
        return (cx - dx / 2, cx + dx / 2, cy - dy / 2, cy + dy / 2)

    pad = 80
    full_view = (min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad)

    def show(view):
        v = fit(view)
        ax.set_xlim(v[0], v[1])
        ax.set_ylim(v[2], v[3])
    show(full_view)
    canvas.mpl_connect('resize_event', lambda e: (show((*ax.get_xlim(), *ax.get_ylim())), canvas.draw_idle()))

    state = {'route': [], 'jobs': {}}

    def later(key, ms, func):
        """Runs func after ms, cancelling the previous job with the same key (so animations don't overlap)."""
        if key in state['jobs']:
            root.after_cancel(state['jobs'][key])
        state['jobs'][key] = root.after(ms, func)

    # ---------- animations ----------
    def fly_to(view, then=None, frames=24):
        """Smoothly zooms/pans the camera to view = (x0, x1, y0, y1)."""
        start = (*ax.get_xlim(), *ax.get_ylim())
        view = fit(view)

        def step(i=1):
            t = 1 - (1 - i / frames) ** 3          # ease-out
            v = [a + (b - a) * t for a, b in zip(start, view)]
            ax.set_xlim(v[0], v[1])
            ax.set_ylim(v[2], v[3])
            canvas.draw_idle()
            if i < frames:
                later('fly', 16, lambda: step(i + 1))
            elif then:
                then()
        step()

    def draw_route(frames=30):
        """Draws the pink route little by little, from start to destination."""
        pts = [coords[n] for n in state['route']]
        seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        total = sum(seg)

        def step(i=1):
            xs_, ys_ = point_list(pts, seg, total * i / frames)
            line.set_data(xs_, ys_)
            glow.set_data(xs_, ys_)
            canvas.draw_idle()
            if i < frames:
                later('draw', 16, lambda: step(i + 1))
            else:
                walk()
        step()

    def point_list(pts, seg, length):
        """The route's points up to a given length along it."""
        out_x, out_y = [pts[0][0]], [pts[0][1]]
        for i, s in enumerate(seg):
            if length >= s:
                length -= s
                out_x.append(pts[i + 1][0])
                out_y.append(pts[i + 1][1])
            else:
                f = length / s if s else 0
                out_x.append(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f)
                out_y.append(pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
                break
        return out_x, out_y

    def walk(t=0.0):
        """A little dot that keeps walking along the route."""
        pts = [coords[n] for n in state['route']]
        if len(pts) < 2:
            return
        seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        xs_, ys_ = point_list(pts, seg, sum(seg) * min(t, 1))
        walker.set_data([xs_[-1]], [ys_[-1]])
        canvas.draw_idle()
        later('walk', 30, lambda: walk((t + 0.008) % 1.15))

    # ---------- finding a route ----------
    def match(text):
        """Exact name (any capitals) or a unique partial name."""
        text = text.strip().lower()
        for n in names:
            if n.lower() == text:
                return n
        found = [n for n in names if text and text in n.lower()]
        return found[0] if len(found) == 1 else None

    def find_route(event=None):
        if exit_word in (from_box.get().strip().lower(), to_box.get().strip().lower()):
            root.destroy()
            return
        origin, destination = match(from_box.get()), match(to_box.get())
        error.config(text='')
        if origin is None or destination is None:
            error.config(text='Building not found. Pick one from the list.')
            return
        if origin == destination:
            error.config(text="You're already there!")
            return
        from_box.set(origin)
        to_box.set(destination)

        distance, path = find_path(origin, destination, graph)
        if distance is None:
            error.config(text='No walking route between those buildings')
            return
        route = list(build_path(origin, destination, path))
        state['route'] = route
        print(f"distance: {distance:.2f} m, Route: {' -> '.join(route)}")

        # reset the drawing, place pins and names
        for artist in (line, glow, walker):
            artist.set_data([], [])
        stops.set_data([coords[n][0] for n in route[1:-1]], [coords[n][1] for n in route[1:-1]])
        start_pin.set_data([coords[origin][0]], [coords[origin][1]])
        end_pin.set_data([coords[destination][0]], [coords[destination][1]])
        mid_x = sum(coords[n][0] for n in route) / len(route)
        for txt, n in ((start_txt, origin), (end_txt, destination)):
            right_side = coords[n][0] <= mid_x          # put the name on the side away from the edge
            txt.set_text(f'   {n}' if right_side else f'{n}   ')
            txt.set_ha('left' if right_side else 'right')
            txt.set_va('center')
            txt.set_position(coords[n])

        # side panel
        stat_values[0].config(text=f'{distance:.0f} m')
        stat_values[1].config(text=f'{max(1, round(distance / WALK_SPEED))} min')
        stat_values[2].config(text=str(len(route) - 2))
        steps.delete(0, 'end')
        walked = 0
        for i, n in enumerate(route):
            walked += graph[route[i - 1]][n] if i else 0
            steps.insert('end', f'  ●   {n}   ·  {walked:.0f} m')
            color = START if i == 0 else (END if i == len(route) - 1 else ROUTE)
            steps.itemconfig('end', fg=color if i in (0, len(route) - 1) else INK)

        # zoom to the route, then draw it
        rx = [coords[n][0] for n in route]
        ry = [coords[n][1] for n in route]
        m = 110
        fly_to((min(rx) - m, max(rx) + m, min(ry) - m, max(ry) + m), then=draw_route)

    go_btn.config(command=find_route)
    from_box.bind('<Return>', find_route)
    to_box.bind('<Return>', find_route)
    to_box.bind('<<ComboboxSelected>>', lambda e: find_route() if from_box.get() else None)

    def swap():
        a = from_box.get()
        from_box.set(to_box.get())
        to_box.set(a)
        if state['route']:
            find_route()
    swap_btn.config(command=swap)

    # ---------- mouse on the map ----------
    def hover(event):
        """Shows the building name over a dot."""
        hit, ind = dots.contains(event)
        if hit:
            n = names[ind['ind'][0]]
            tip.xy = coords[n]
            tip.set_text(n)
            tip.set_visible(True)
            canvas.draw_idle()
        elif tip.get_visible():
            tip.set_visible(False)
            canvas.draw_idle()

    def click(event):
        """Click a building: first click = From, second click = To."""
        n = names[event.ind[0]]
        if not from_box.get() or (from_box.get() and to_box.get()):
            from_box.set(n)
            to_box.set('')
        else:
            to_box.set(n)
            find_route()

    def scroll(event):
        """Mouse wheel zooms around the cursor."""
        if event.xdata is None:
            return
        f = 0.8 if event.button == 'up' else 1.25
        x0, x1 = ax.get_xlim()
        y0, y1 = ax.get_ylim()
        ax.set_xlim(event.xdata - (event.xdata - x0) * f, event.xdata + (x1 - event.xdata) * f)
        ax.set_ylim(event.ydata - (event.ydata - y0) * f, event.ydata + (y1 - event.ydata) * f)
        canvas.draw_idle()

    canvas.mpl_connect('motion_notify_event', hover)
    canvas.mpl_connect('pick_event', click)
    canvas.mpl_connect('scroll_event', scroll)

    tk.Button(panel, text='Show whole campus', font=(FONT, 10, 'bold'), bg=SOFT, fg=INK, relief='flat',
              bd=0, pady=6, cursor='hand2', command=lambda: fly_to(full_view)).pack(fill='x', pady=(10, 0))

    # open with an example route so the app starts mid-use
    from_box.set('Grotto')
    to_box.set('Compton Ice Arena')
    root.after(400, find_route)
    root.protocol('WM_DELETE_WINDOW', root.destroy)
    root.mainloop()