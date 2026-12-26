# DooxWFM

A desktop-style window manager for internal windows, written in Python with Tkinter.

## Files

| File | Contents |
|---|---|
| `WFrameMakerLib.py` | The library script, with the draggable `WFrame` class |
| `main.py` | The `WorkBench` class (the desktop) |
| `app_sample.py` | The `AppFrame` class (sample app) |

## Requirements

- Python 3 with Tkinter. No `pip` packages needed.
- To check that Tkinter works: `python -m tkinter`

## Running

```bash
python main.py
```

## Using WFrameMakerLib

```python
WFrame(master, data, x, y, movible)
```

| Parameter | Description |
|---|---|
| `master` | Widget that contains the window |
| `data` | `(width, height, color)`, size in pixels |
| `x`, `y` | Initial position inside `master` |
| `movible` | Movable flag: `True` allows dragging, `False` keeps it fixed |

The window places itself with `place()`, so you don't need to call `pack()`, `grid()` or `place()`.

### Minimal example

```python
import tkinter as tk
from WFrameMakerLib import WFrame

root = tk.Tk()
root.geometry("800x600")

window = WFrame(root, (300, 200, "gray25"), x=50, y=50, movible=True)

title_bar = tk.Label(window, text="My window", bg="navy", fg="white")
title_bar.pack(fill="x")
window.make_draggable(title_bar)  # also drag from the title bar

root.mainloop()
```

### Methods

| Method | What it does |
|---|---|
| `SM(event)` | Stores the click position and raises the window |
| `M(event)` | Moves the window while dragging |
| `make_draggable(widget=None)` | Lets you drag the window from `widget`. With no argument, uses the window itself |

Child widgets cover the window and receive the clicks themselves. To drag from one of them, pass it to `make_draggable()`.

## Modification guide

**Change size or color at creation:** edit the `data` tuple.

**Change them afterwards:**

```python
window.config(width=400, height=250, bg="black")
```

**Lock or unlock a window:**

```python
window.movible = False
```

**Keep a window inside its area:** at the end of `M()`, replace `self.place(x=x, y=y)` with:

```python
max_x = max(0, self.master.winfo_width() - self.winfo_width())
max_y = max(0, self.master.winfo_height() - self.winfo_height())
self.place(x=max(0, min(x, max_x)), y=max(0, min(y, max_y)))
```

**Add an app:** create your widgets using a `WFrame` as `master`, or inside your own `Frame` placed in it.

## Notes

- `pack_propagate(False)` keeps the size fixed when using `pack()`. If you use `grid()` inside the window, also add `self.grid_propagate(False)` in `__init__`.
- `make_draggable()` uses `bind()`, which replaces any existing `<Button-1>` and `<B1-Motion>` bindings on the widget. Don't use it on buttons or inputs that need those events.

## To do

- App selector to choose which app to open in each `WFrame`.# DooxWFM

A desktop-style window manager for internal windows, written in Python with Tkinter.

## Files

| File | Contents |
|---|---|
| `WFrameMakerLib.py` | The library script, with the draggable `WFrame` class |
| `main.py` | The `WorkBench` class (the desktop) |
| `app_sample.py` | The `AppFrame` class (sample app) |

## Requirements

- Python 3 with Tkinter. No `pip` packages needed.
- To check that Tkinter works: `python -m tkinter`

## Running

```bash
python main.py
```

## Using WFrameMakerLib

```python
WFrame(master, data, x, y, movible)
```

| Parameter | Description |
|---|---|
| `master` | Widget that contains the window |
| `data` | `(width, height, color)`, size in pixels |
| `x`, `y` | Initial position inside `master` |
| `movible` | Movable flag: `True` allows dragging, `False` keeps it fixed |

The window places itself with `place()`, so you don't need to call `pack()`, `grid()` or `place()`.

### Minimal example

```python
import tkinter as tk
from WFrameMakerLib import WFrame

root = tk.Tk()
root.geometry("800x600")

window = WFrame(root, (300, 200, "gray25"), x=50, y=50, movible=True)

title_bar = tk.Label(window, text="My window", bg="navy", fg="white")
title_bar.pack(fill="x")
window.make_draggable(title_bar)  # also drag from the title bar

root.mainloop()
```

### Methods

| Method | What it does |
|---|---|
| `SM(event)` | Stores the click position and raises the window |
| `M(event)` | Moves the window while dragging |
| `make_draggable(widget=None)` | Lets you drag the window from `widget`. With no argument, uses the window itself |

Child widgets cover the window and receive the clicks themselves. To drag from one of them, pass it to `make_draggable()`.

## Modification guide

**Change size or color at creation:** edit the `data` tuple.

**Change them afterwards:**

```python
window.config(width=400, height=250, bg="black")
```

**Lock or unlock a window:**

```python
window.movible = False
```

**Keep a window inside its area:** at the end of `M()`, replace `self.place(x=x, y=y)` with:

```python
max_x = max(0, self.master.winfo_width() - self.winfo_width())
max_y = max(0, self.master.winfo_height() - self.winfo_height())
self.place(x=max(0, min(x, max_x)), y=max(0, min(y, max_y)))
```

**Add an app:** create your widgets using a `WFrame` as `master`, or inside your own `Frame` placed in it.

## Notes

- `pack_propagate(False)` keeps the size fixed when using `pack()`. If you use `grid()` inside the window, also add `self.grid_propagate(False)` in `__init__`.
- `make_draggable()` uses `bind()`, which replaces any existing `<Button-1>` and `<B1-Motion>` bindings on the widget. Don't use it on buttons or inputs that need those events.

## To do

- App selector to choose which app to open in each `WFrame`.
