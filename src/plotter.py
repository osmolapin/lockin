import matplotlib.pyplot as plt


class BlendshapePlotter:
    """
    Keeps a single matplotlib figure alive and updates the bar widths
    in place each frame, instead of opening a new blocking window
    every call. Create one instance and call .update(face_blendshapes)
    from inside your main loop.
    """

    def __init__(self):
        self.fig = None
        self.ax = None
        self.bar = None
        self.labels = None  # text labels showing the numeric score

    def _init_figure(self, names, scores):
        plt.ion()  # interactive mode: non-blocking
        self.fig, self.ax = plt.subplots(figsize=(10, 10))
        ranks = range(len(names))

        self.bar = self.ax.barh(ranks, scores)
        self.ax.set_yticks(list(ranks), names)
        self.ax.invert_yaxis()
        self.ax.set_xlim(0, 1)  # blendshape scores are 0-1
        self.ax.set_xlabel('Score')
        self.ax.set_title("Face Blendshapes")

        self.labels = [
            self.ax.text(patch.get_x() + patch.get_width(), patch.get_y(),
                         f"{score:.4f}", va="top")
            for score, patch in zip(scores, self.bar.patches)
        ]

        self.fig.tight_layout()
        self.fig.canvas.draw()
        self.fig.canvas.flush_events()

    def update(self, face_blendshapes):
        names = [c.category_name for c in face_blendshapes]
        scores = [c.score for c in face_blendshapes]

        # First call (or window was closed): (re)build the figure.
        if self.fig is None or not plt.fignum_exists(self.fig.number):
            self._init_figure(names, scores)
            return

        # Subsequent calls: just move the bars and update the labels.
        for patch, score, label in zip(self.bar.patches, scores, self.labels):
            patch.set_width(score)
            label.set_x(score)
            label.set_text(f"{score:.4f}")

        self.fig.canvas.draw_idle()
        self.fig.canvas.flush_events()
        plt.pause(0.001)  # yields briefly so the GUI event loop can process


def plot_face_blendshapes_bar_graph(face_blendshapes):
    """
    One-shot blocking version, kept for backwards compatibility /
    standalone use outside a loop (e.g. debugging a single frame).
    For live updates inside main.py's loop, use BlendshapePlotter instead.
    """
    face_blendshapes_names = [face_blendshapes_category.category_name for face_blendshapes_category in face_blendshapes]
    face_blendshapes_scores = [face_blendshapes_category.score for face_blendshapes_category in face_blendshapes]
    face_blendshapes_ranks = range(len(face_blendshapes_names))

    _fig, ax = plt.subplots(figsize=(12, 12))
    bar = ax.barh(face_blendshapes_ranks, face_blendshapes_scores, label=[str(x) for x in face_blendshapes_ranks])
    ax.set_yticks(face_blendshapes_ranks, face_blendshapes_names)
    ax.invert_yaxis()

    for score, patch in zip(face_blendshapes_scores, bar.patches):
        plt.text(patch.get_x() + patch.get_width(), patch.get_y(), f"{score:.4f}", va="top")

    ax.set_xlabel('Score')
    ax.set_title("Face Blendshapes")
    plt.tight_layout()
    plt.show()