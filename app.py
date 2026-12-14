"""Animated Turkish interface for the Dijkstra and A* project."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from pathfinding import GRID_SIZE, euclidean, make_grid, manhattan, search

COLORS = {
    "bg": "#f3f6fb", "surface": "#ffffff", "ink": "#17253c", "muted": "#61718a",
    "line": "#e1e8f1", "blue": "#3867d6", "blue_dark": "#2a4fb2",
    "open": "#ffffff", "blocked": "#34445a", "visited": "#91bafa",
    "frontier": "#d5e7ff", "path": "#ffbf47", "start": "#22a06b", "goal": "#e34b5f",
}

ALGORITHMS = {
    "Dijkstra": lambda _a, _b: 0.0,
    "A* · Manhattan": manhattan,
    "A* · Euclidean": euclidean,
}

STRINGS = {
    "title": ("Yol Bulma Laboratuvarı", "Pathfinding Lab"),
    "switch_language": ("🌐  English", "🌐  Türkçe"),
    "subtitle": ("Dijkstra ve A* algoritmalarının aynı haritada nasıl arama yaptığını keşfet.", "Explore how Dijkstra and A* search the same map."),
    "step1": ("Haritayı ayarla", "Set up the map"), "step1d": ("Engel oranını seç ve Yeni harita'ya bas.", "Choose obstacle density and click New map."),
    "step2": ("Algoritmayı seç", "Choose an algorithm"), "step2d": ("Dijkstra veya A* yöntemlerinden birini seç.", "Choose Dijkstra or one of the A* methods."),
    "step3": ("Aramayı izle", "Watch the search"), "step3d": ("Yol bul'u ya da aynı haritada Karşılaştır'ı seç.", "Click Find path or Compare on the same map."),
    "algorithm": ("Algoritma", "Algorithm"), "density": ("Engel yoğunluğu", "Obstacle density"), "seed": ("Harita kodu", "Map seed"),
    "new_map": ("↻  Yeni harita", "↻  New map"), "solve": ("▶  Yol bul", "▶  Find path"),
    "compare": ("⇄  Karşılaştır", "⇄  Compare"), "stop": ("Durdur", "Stop"),
    "map": ("Harita", "Map"), "cells": ("hücre", "cells"), "algo_explains": ("Bu algoritma ne yapıyor?", "What does this algorithm do?"),
    "status_title": ("Arama durumu", "Search status"), "ready": ("Harita hazır. ‘Yol bul’ ile aramayı başlat.", "Map ready. Click ‘Find path’ to start the search."),
    "length": ("Yol uzunluğu", "Path length"), "length_help": ("Başlangıçtan hedefe adım sayısı", "Number of steps from start to goal"),
    "expanded": ("İncelenen hücre", "Expanded cells"), "expanded_help": ("Algoritmanın arama sırasında kontrol ettiği hücreler", "Cells checked by the algorithm during its search"),
    "time": ("Hesaplama süresi", "Search time"), "time_help": ("Algoritmanın bilgisayarda harcadığı süre", "Time the algorithm took to run on this computer"),
    "legend": ("Renklerin anlamı", "Color key"), "blocked": ("Engel — geçilemez", "Obstacle — blocked"),
    "frontier": ("Sıradaki aday hücre", "Next cells to check"), "visited": ("İncelendi", "Checked"),
    "path": ("Bulunan en kısa yol", "Shortest path found"), "start": ("Başlangıç", "Start"), "goal": ("Hedef", "Goal"),
    "same_map": ("Aynı haritada karşılaştırma", "Compare on the same map"),
    "compare_help": ("Karşılaştır düğmesi üç yöntemi de aynı başlangıç, hedef ve engellerle çalıştırır.", "Compare runs all three methods with the same start, goal, and obstacles."),
    "footer": ("Izgara hareketi: yukarı · aşağı · sağ · sol   |   Her adımın maliyeti: 1", "Grid movement: up · down · left · right   |   Cost per step: 1"),
    "ready_map": ("Harita hazır: engel oranı %{density}. Aramayı başlatabilirsin.", "Map ready: {density}% obstacles. You can start the search."),
    "invalid_seed_title": ("Geçersiz harita kodu", "Invalid map seed"), "invalid_seed": ("Harita kodu tam sayı olmalı.", "Map seed must be a whole number."),
    "searching": ("{algorithm} haritayı tarıyor… Mavi hücreler sırayla inceleniyor.", "{algorithm} is exploring the map… Blue cells are checked in order."),
    "found_anim": ("Hedef bulundu! Şimdi en kısa yol sarı renkle çiziliyor…", "Goal found! Now the shortest path is being drawn in yellow…"),
    "done": ("En kısa yol bulundu. Sarı çizgiyi başlangıçtan hedefe kadar takip edebilirsin.", "Shortest path found. Follow the yellow line from start to goal."),
    "no_path": ("Bu haritada hedefe ulaşılamadı. Engel oranını azalt veya yeni harita üret.", "The goal is unreachable on this map. Lower obstacle density or generate a new map."),
    "stopped": ("Animasyon durduruldu. Sonuç hesaplanmış durumda; Yol bul ile tekrar izleyebilirsin.", "Animation stopped. The result is ready; click Find path to watch it again."),
    "compare_done": ("Karşılaştırma tamamlandı. Daha az hücre incelemek, bu haritada daha az arama işi demektir.", "Comparison complete. Fewer expanded cells means less search work on this map."),
    "path_missing": ("yok", "none"), "steps_unit": ("adım", "steps"),
}

DESCRIPTIONS = {
    "Dijkstra": (
        "Hedef yönünde tahmin yapmaz. Ulaşılabilecek hücreleri maliyet sırasıyla inceler; en kısa yolu garanti eder.",
        "Makes no guess about the goal's direction. Checks reachable cells by travel cost and guarantees a shortest path."),
    "A* · Manhattan": (
        "Hedefe yatay ve dikey uzaklığı tahmin eder. Dört yönlü kareli harita için uygundur; en kısa yolu garanti eder.",
        "Estimates horizontal and vertical distance to the goal. Suited to four-direction grids and guarantees a shortest path."),
    "A* · Euclidean": (
        "Hedefe kuş uçuşu uzaklığı tahmin eder. Dijkstra ile aynı en kısa yolu bulur; ziyaret sayısı farklı olabilir.",
        "Estimates straight-line distance to the goal. Finds a shortest path like Dijkstra, but may check a different number of cells."),
}


class PathfindingApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("Yol Bulma Laboratuvarı | Dijkstra ve A*")
        root.geometry("1210x850")
        root.minsize(940, 700)
        root.configure(bg=COLORS["bg"])
        self.size = GRID_SIZE
        self.lang = "tr"
        self.density = tk.DoubleVar(value=0.20)
        self.seed = tk.IntVar(value=202600)
        self.algorithm = tk.StringVar(value="A* · Manhattan")
        self.blocked: set[tuple[int, int]] = set()
        self.result = None
        self.comparison_results = []
        self.animation_cells: list[tuple[int, int]] = []
        self.animation_index = 0
        self.path_index = 0
        self.animation_id = None
        self.animating = False
        self.margin = 10
        self._style()
        self._build()
        self.new_map()
        root.bind("<Configure>", self._resize_canvas)

    def t(self, key: str, **values) -> str:
        template = STRINGS[key][0 if self.lang == "tr" else 1]
        return template.format(**values) if values else template

    def toggle_language(self) -> None:
        if self.animating:
            self.stop_animation()
        self.lang = "en" if self.lang == "tr" else "tr"
        for child in self.root.winfo_children():
            child.destroy()
        self._build()
        if self.comparison_results:
            self._show_comparison()
        if self.result is not None:
            self._finish_animation()
        else:
            self.draw_grid()

    def _style(self) -> None:
        s = ttk.Style()
        s.theme_use("clam")
        s.configure("TFrame", background=COLORS["bg"])
        s.configure("Card.TFrame", background=COLORS["surface"])
        s.configure("TLabel", background=COLORS["surface"], foreground=COLORS["ink"], font=("Segoe UI", 10))
        s.configure("Title.TLabel", background=COLORS["bg"], foreground=COLORS["ink"], font=("Segoe UI", 24, "bold"))
        s.configure("Subtitle.TLabel", background=COLORS["bg"], foreground=COLORS["muted"], font=("Segoe UI", 10))
        s.configure("CardTitle.TLabel", background=COLORS["surface"], foreground=COLORS["ink"], font=("Segoe UI", 12, "bold"))
        s.configure("Muted.TLabel", background=COLORS["surface"], foreground=COLORS["muted"], font=("Segoe UI", 9))
        s.configure("Metric.TLabel", background=COLORS["surface"], foreground=COLORS["ink"], font=("Segoe UI", 16, "bold"))
        s.configure("TButton", font=("Segoe UI", 10, "bold"), padding=(12, 9), background="#e8eef8", foreground=COLORS["ink"])
        s.map("TButton", background=[("active", "#d8e4f5")])
        s.configure("Primary.TButton", background=COLORS["blue"], foreground="white")
        s.map("Primary.TButton", background=[("active", COLORS["blue_dark"])])
        s.configure("TCombobox", padding=6)
        s.configure("Horizontal.TScale", background=COLORS["surface"])

    def _build(self) -> None:
        t = self.t
        self.root.title(f"{t('title')} | Dijkstra and A*")
        header = ttk.Frame(self.root, padding=(24, 18, 24, 12))
        header.pack(fill="x")
        header_top = ttk.Frame(header)
        header_top.pack(fill="x")
        ttk.Label(header_top, text=t("title"), style="Title.TLabel").pack(side="left", anchor="w")
        ttk.Button(header_top, text=t("switch_language"),
                   command=self.toggle_language).pack(side="right")
        ttk.Label(header, text=t("subtitle"), style="Subtitle.TLabel").pack(anchor="w", pady=(3, 0))

        steps = ttk.Frame(self.root, padding=(24, 0, 24, 12))
        steps.pack(fill="x")
        instructions = [
            ("1", t("step1"), t("step1d")),
            ("2", t("step2"), t("step2d")),
            ("3", t("step3"), t("step3d")),
        ]
        for number, title, detail in instructions:
            card = ttk.Frame(steps, style="Card.TFrame", padding=(13, 10))
            card.pack(side="left", fill="x", expand=True, padx=(0, 9))
            ttk.Label(card, text=f"{number}  {title}", style="CardTitle.TLabel").pack(anchor="w")
            ttk.Label(card, text=detail, style="Muted.TLabel", wraplength=300).pack(anchor="w", pady=(3, 0))

        controls = ttk.Frame(self.root, style="Card.TFrame", padding=(15, 12))
        controls.pack(fill="x", padx=24, pady=(0, 13))
        left = ttk.Frame(controls, style="Card.TFrame")
        left.pack(side="left", fill="x", expand=True)
        ttk.Label(left, text=t("algorithm"), style="Muted.TLabel").grid(row=0, column=0, sticky="w", padx=(0, 15))
        self.chooser = ttk.Combobox(left, textvariable=self.algorithm, state="readonly", width=18,
                                    values=tuple(ALGORITHMS))
        self.chooser.grid(row=1, column=0, sticky="w", padx=(0, 15))
        self.chooser.bind("<<ComboboxSelected>>", self._algorithm_changed)
        ttk.Label(left, text=t("density"), style="Muted.TLabel").grid(row=0, column=1, sticky="w")
        self.density_scale = ttk.Scale(left, from_=0.05, to=0.45, variable=self.density,
                                       command=self._density_changed, length=150)
        self.density_scale.grid(row=1, column=1, sticky="w")
        self.density_text = ttk.Label(left, text="%20", style="CardTitle.TLabel", width=5)
        self.density_text.grid(row=1, column=2, sticky="w", padx=(4, 13))
        ttk.Label(left, text=t("seed"), style="Muted.TLabel").grid(row=0, column=3, sticky="w")
        self.seed_box = ttk.Spinbox(left, from_=0, to=99999999, textvariable=self.seed, width=10)
        self.seed_box.grid(row=1, column=3, sticky="w", padx=(0, 12))
        self.new_button = ttk.Button(left, text=t("new_map"), command=self.new_map)
        self.new_button.grid(row=1, column=4, padx=3)
        self.solve_button = ttk.Button(left, text=t("solve"), style="Primary.TButton", command=self.solve)
        self.solve_button.grid(row=1, column=5, padx=3)
        self.compare_button = ttk.Button(left, text=t("compare"), command=self.compare)
        self.compare_button.grid(row=1, column=6, padx=3)
        self.stop_button = ttk.Button(left, text=t("stop"), command=self.stop_animation, state="disabled")
        self.stop_button.grid(row=1, column=7, padx=3)

        content = ttk.Frame(self.root, padding=(24, 0, 24, 15))
        content.pack(fill="both", expand=True)
        map_card = ttk.Frame(content, style="Card.TFrame", padding=14)
        map_card.pack(side="left", fill="both", expand=True, padx=(0, 13))
        map_head = ttk.Frame(map_card, style="Card.TFrame")
        map_head.pack(fill="x", pady=(0, 9))
        ttk.Label(map_head, text=t("map"), style="CardTitle.TLabel").pack(side="left")
        self.map_badge = ttk.Label(map_head, text=f"30 × 30 {t('cells')}", style="Muted.TLabel")
        self.map_badge.pack(side="right")
        self.canvas = tk.Canvas(map_card, bg=COLORS["open"], highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        panel = ttk.Frame(content, style="Card.TFrame", padding=16, width=320)
        panel.pack(side="right", fill="y")
        panel.pack_propagate(False)
        ttk.Label(panel, text=t("algo_explains"), style="CardTitle.TLabel").pack(anchor="w")
        self.description = ttk.Label(panel, text="", style="Muted.TLabel", wraplength=275, justify="left")
        self.description.pack(anchor="w", fill="x", pady=(5, 13))
        ttk.Separator(panel).pack(fill="x", pady=(0, 13))
        ttk.Label(panel, text=t("status_title"), style="CardTitle.TLabel").pack(anchor="w")
        self.status = ttk.Label(panel, text=t("ready"),
                                style="Muted.TLabel", wraplength=275, justify="left")
        self.status.pack(anchor="w", fill="x", pady=(4, 12))
        self.progress = ttk.Progressbar(panel, mode="indeterminate", maximum=100)
        self.progress.pack(fill="x", pady=(0, 15))

        self.metrics: dict[str, ttk.Label] = {}
        for key, title, explanation in (
            ("length", t("length"), t("length_help")),
            ("expanded", t("expanded"), t("expanded_help")),
            ("time", t("time"), t("time_help")),
        ):
            row = ttk.Frame(panel, style="Card.TFrame")
            row.pack(fill="x", pady=5)
            words = ttk.Frame(row, style="Card.TFrame")
            words.pack(side="left")
            ttk.Label(words, text=title, style="Muted.TLabel").pack(anchor="w")
            ttk.Label(words, text=explanation, style="Muted.TLabel", wraplength=190).pack(anchor="w")
            val = ttk.Label(row, text="—", style="Metric.TLabel")
            val.pack(side="right", padx=(4, 0))
            self.metrics[key] = val

        ttk.Separator(panel).pack(fill="x", pady=13)
        ttk.Label(panel, text=t("legend"), style="CardTitle.TLabel").pack(anchor="w", pady=(0, 7))
        for color, name in ((COLORS["blocked"], t("blocked")),
                            (COLORS["frontier"], t("frontier")),
                            (COLORS["visited"], t("visited")),
                            (COLORS["path"], t("path")),
                            (COLORS["start"], t("start")), (COLORS["goal"], t("goal"))):
            self._legend(panel, color, name)

        ttk.Separator(panel).pack(fill="x", pady=13)
        ttk.Label(panel, text=t("same_map"), style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(panel, text=t("compare_help"),
                  style="Muted.TLabel", wraplength=275, justify="left").pack(anchor="w", pady=(3, 6))
        self.comparison = tk.Text(panel, height=6, bg="#f3f6fb", fg=COLORS["ink"],
                                  relief="flat", font=("Consolas", 9), wrap="word", state="disabled")
        self.comparison.pack(fill="x")
        ttk.Label(self.root, text=t("footer"),
                  background=COLORS["bg"], foreground=COLORS["muted"], font=("Segoe UI", 9),
                  anchor="center").pack(fill="x", pady=(0, 11))
        self._algorithm_changed()

    @staticmethod
    def _legend(parent: ttk.Frame, color: str, text: str) -> None:
        row = ttk.Frame(parent, style="Card.TFrame")
        row.pack(fill="x", pady=2)
        swatch = tk.Canvas(row, width=14, height=14, bg=COLORS["surface"], highlightthickness=0)
        swatch.create_rectangle(1, 1, 13, 13, fill=color, outline=color)
        swatch.pack(side="left", padx=(0, 8))
        ttk.Label(row, text=text, style="Muted.TLabel").pack(side="left")

    def _density_changed(self, _value: str) -> None:
        percent = round(self.density.get() * 100)
        self.density_text.configure(text=f"%{percent}" if self.lang == "tr" else f"{percent}%")

    def _algorithm_changed(self, _event=None) -> None:
        self.description.configure(text=DESCRIPTIONS[self.algorithm.get()][0 if self.lang == "tr" else 1])

    def _resize_canvas(self, _event: tk.Event) -> None:
        if hasattr(self, "canvas"):
            self.root.after_idle(self.draw_grid)

    def new_map(self) -> None:
        if self.animating:
            self.stop_animation()
        try:
            seed = int(self.seed.get())
        except (ValueError, tk.TclError):
            messagebox.showerror(self.t("invalid_seed_title"), self.t("invalid_seed"))
            return
        self.blocked = make_grid(self.size, self.density.get(), seed)
        self.result = None
        self.comparison_results = []
        self.status.configure(text=self.t("ready_map", density=round(self.density.get() * 100)))
        for metric in self.metrics.values():
            metric.configure(text="—")
        self._set_comparison("")
        self.draw_grid()

    def solve(self) -> None:
        if self.animating:
            return
        heuristic = ALGORITHMS[self.algorithm.get()]
        self.result = search(self.blocked, self.size, (0, 0), (self.size - 1, self.size - 1), heuristic)
        self.animation_cells = self.result.explored_cells
        self.animation_index = 0
        self.path_index = 0
        self.animating = True
        self._set_controls(False)
        self.status.configure(text=self.t("searching", algorithm=self.algorithm.get()))
        self.metrics["length"].configure(text="…")
        self.metrics["expanded"].configure(text="0")
        self.metrics["time"].configure(text="…")
        self.progress.start(12)
        self.draw_grid()
        self.animation_id = self.root.after(12, self._animate_search)

    def _animate_search(self) -> None:
        if not self.animating:
            return
        end = min(self.animation_index + 8, len(self.animation_cells))
        self.animation_index = end
        self.metrics["expanded"].configure(text=str(end))
        self.draw_grid()
        if end < len(self.animation_cells):
            self.animation_id = self.root.after(18, self._animate_search)
        elif self.result and self.result.found and self.result.path:
            self.status.configure(text=self.t("found_anim"))
            self.animation_id = self.root.after(100, self._animate_path)
        else:
            self._finish_animation()

    def _animate_path(self) -> None:
        if not self.animating or not self.result:
            return
        self.path_index = min(self.path_index + 2, len(self.result.path))
        self.draw_grid()
        if self.path_index < len(self.result.path):
            self.animation_id = self.root.after(35, self._animate_path)
        else:
            self._finish_animation()

    def _finish_animation(self) -> None:
        self.animating = False
        if self.result:
            self.animation_index = len(self.result.explored_cells)
            self.path_index = len(self.result.path) if self.result.found else 0
        self.progress.stop()
        self._set_controls(True)
        if self.result and self.result.found:
            self.metrics["length"].configure(text=str(self.result.path_length))
            self.metrics["expanded"].configure(text=str(self.result.expanded_nodes))
            self.metrics["time"].configure(text=f"{self.result.elapsed_ms:.3f} ms")
            self.status.configure(text=self.t("done"))
        else:
            self.metrics["length"].configure(text=self.t("path_missing"))
            self.metrics["expanded"].configure(text=str(self.result.expanded_nodes if self.result else 0))
            self.metrics["time"].configure(text=f"{self.result.elapsed_ms:.3f} ms" if self.result else "—")
            self.status.configure(text=self.t("no_path"))
        self.draw_grid()

    def stop_animation(self) -> None:
        self.animating = False
        if self.animation_id is not None:
            self.root.after_cancel(self.animation_id)
            self.animation_id = None
        self.progress.stop()
        self._set_controls(True)
        self.status.configure(text=self.t("stopped"))
        self.draw_grid()

    def _set_controls(self, enabled: bool) -> None:
        state = "normal" if enabled else "disabled"
        self.new_button.configure(state=state)
        self.solve_button.configure(state=state)
        self.compare_button.configure(state=state)
        self.chooser.configure(state="readonly" if enabled else "disabled")
        self.density_scale.configure(state=state)
        self.seed_box.configure(state=state)
        self.stop_button.configure(state="disabled" if enabled else "normal")

    def compare(self) -> None:
        if self.animating:
            return
        results = []
        for name, heuristic in ALGORITHMS.items():
            result = search(self.blocked, self.size, (0, 0), (self.size - 1, self.size - 1), heuristic)
            results.append((name, result))
        self.comparison_results = results
        self._show_comparison()
        winner = min((r.expanded_nodes for _, r in results if r.found), default=None)
        if winner is not None:
            self.status.configure(text=self.t("compare_done"))
        self.algorithm.set("A* · Manhattan")
        self._algorithm_changed()
        self.solve()

    def _show_comparison(self) -> None:
        lines = []
        for name, result in self.comparison_results:
            length = str(result.path_length) if result.found else self.t("path_missing")
            lines.append(f"{name}\n  {self.t('length')}: {length} {self.t('steps_unit')}  |  {self.t('expanded')}: {result.expanded_nodes}")
        self._set_comparison("\n\n".join(lines))

    def _set_comparison(self, text: str) -> None:
        self.comparison.configure(state="normal")
        self.comparison.delete("1.0", "end")
        self.comparison.insert("1.0", text)
        self.comparison.configure(state="disabled")

    def draw_grid(self) -> None:
        if not hasattr(self, "canvas"):
            return
        width, height = max(self.canvas.winfo_width(), 100), max(self.canvas.winfo_height(), 100)
        cell = max(4, min((width - 2 * self.margin) // self.size,
                          (height - 2 * self.margin) // self.size))
        self.cell_size = cell
        used = cell * self.size
        x0, y0 = (width - used) // 2, (height - used) // 2
        explored = set(self.animation_cells[:self.animation_index])
        shown_path = set(self.result.path[:self.path_index]) if self.result and self.result.found else set()
        frontier = set(self.animation_cells[self.animation_index:self.animation_index + 8]) if self.animating else set()
        self.canvas.delete("all")
        for row in range(self.size):
            for col in range(self.size):
                point = (row, col)
                color = COLORS["blocked"] if point in self.blocked else COLORS["open"]
                if point in explored and point not in self.blocked:
                    color = COLORS["visited"]
                if point in frontier and point not in self.blocked:
                    color = COLORS["frontier"]
                if point in shown_path:
                    color = COLORS["path"]
                if point == (0, 0):
                    color = COLORS["start"]
                elif point == (self.size - 1, self.size - 1):
                    color = COLORS["goal"]
                x1, y1 = x0 + col * cell, y0 + row * cell
                self.canvas.create_rectangle(x1, y1, x1 + cell, y1 + cell,
                                             fill=color, outline="#e5ebf2", width=1)


def main() -> None:
    root = tk.Tk()
    PathfindingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
