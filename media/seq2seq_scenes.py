"""Technically explicit Manim scenes for the Seq2Seq LSTM presentation.

Render from the project root:
    python -m manim -pql manim/seq2seq_scenes.py EncoderScene

The scenes use Manim Text and vector objects only; no LaTeX installation is
required. The Results scene reads real CSV output from the notebook.
"""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List

from manim import *


# ---------------------------------------------------------------------------
# Theme and reusable helpers
# ---------------------------------------------------------------------------
BG = "#0B1020"
PANEL = "#151E33"
PANEL_2 = "#1B2942"
BLUE = "#6EA8FE"       # input / hidden state
CYAN = "#5DE0D2"       # LSTM modules
PURPLE = "#B69CFF"     # cell state / context
YELLOW = "#FFD166"     # decoder inputs
GREEN = "#78D6A3"      # predictions / target
RED = "#FF7B7B"        # EOS / stop
MUTED = "#A9B6CC"
WHITE = "#F4F7FB"

# Support both layouts:
#   project/manim/seq2seq_scenes.py
#   project/seq2seq_scenes.py (the layout shown in the user's VS Code screenshot)
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent if SCRIPT_DIR.name.lower() == "manim" else SCRIPT_DIR
RESULTS_DIR = PROJECT_ROOT / "results"


def heading(scene: Scene, title: str, subtitle: str | None = None) -> VGroup:
    title_mob = Text(title, font_size=32, weight=BOLD, color=WHITE)
    title_mob.to_edge(UP, buff=0.34)
    group = VGroup(title_mob)
    if subtitle:
        sub = Text(subtitle, font_size=17, color=MUTED)
        sub.next_to(title_mob, DOWN, buff=0.10)
        group.add(sub)
    scene.play(FadeIn(group, shift=DOWN * 0.12), run_time=0.55)
    return group


def token_card(
    text: str,
    center,
    color=BLUE,
    width: float = 1.35,
    height: float = 0.60,
    font_size: int = 20,
) -> VGroup:
    rect = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.11,
        stroke_color=color,
        stroke_width=2,
        fill_color=color,
        fill_opacity=0.13,
    )
    label = Text(text, font_size=font_size, color=WHITE)
    if label.width > width - 0.14:
        label.scale_to_fit_width(width - 0.14)
    label.move_to(rect.get_center())
    return VGroup(rect, label).move_to(center)


def lstm_cell(
    center,
    index: str,
    color=CYAN,
    width: float = 1.55,
    height: float = 0.98,
) -> VGroup:
    rect = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.13,
        stroke_color=color,
        stroke_width=2.1,
        fill_color=PANEL_2,
        fill_opacity=0.96,
    )
    name = Text("LSTM", font_size=21, weight=BOLD, color=WHITE)
    name.move_to(rect.get_center() + UP * 0.10)
    step = Text(index, font_size=14, color=MUTED)
    step.move_to(rect.get_center() + DOWN * 0.23)
    return VGroup(rect, name, step).move_to(center)


def arrow_between(start, end, color=MUTED, stroke_width=2.2, buff=0.08) -> Arrow:
    return Arrow(
        start,
        end,
        buff=buff,
        color=color,
        stroke_width=stroke_width,
        max_tip_length_to_length_ratio=0.16,
    )


def state_links(x_left: float, x_right: float, y: float, scale: float = 1.0) -> VGroup:
    """Two separate recurrent channels: hidden state h and cell state c."""
    h_y = y + 0.20 * scale
    c_y = y - 0.20 * scale
    h_arrow = arrow_between([x_left, h_y, 0], [x_right, h_y, 0], BLUE, 2.0, 0.06)
    c_arrow = arrow_between([x_left, c_y, 0], [x_right, c_y, 0], PURPLE, 2.0, 0.06)
    h_label = Text("h", font_size=14, color=BLUE).next_to(h_arrow, UP, buff=0.015)
    c_label = Text("c", font_size=14, color=PURPLE).next_to(c_arrow, DOWN, buff=0.015)
    return VGroup(h_arrow, c_arrow, h_label, c_label)


def footer_note(text: str, color=MUTED, y=-3.55, font_size=14) -> Text:
    note = Text(text, font_size=font_size, color=color)
    note.move_to([0, y, 0])
    if note.width > 12.8:
        note.scale_to_fit_width(12.8)
    return note


def read_csv_rows(path: Path) -> List[Dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


# ---------------------------------------------------------------------------
# Scene 1: high-level architecture
# ---------------------------------------------------------------------------
class ArchitectureOverviewScene(Scene):
    def construct(self):
        self.camera.background_color = BG
        heading(
            self,
            "Sequence-to-Sequence Learning",
            "A fixed-vector LSTM encoder–decoder without attention",
        )

        # Source sequence
        source_title = Text("SOURCE", font_size=17, weight=BOLD, color=BLUE)
        source_title.move_to([-5.55, 1.35, 0])
        source = VGroup(
            token_card("I", [-5.55, 0.62, 0], BLUE, 0.95),
            token_card("love", [-5.55, -0.12, 0], BLUE, 0.95),
            token_card("NLP", [-5.55, -0.86, 0], BLUE, 0.95),
        )

        encoder_box = RoundedRectangle(
            width=2.15, height=2.0, corner_radius=0.16,
            stroke_color=CYAN, stroke_width=2.2,
            fill_color=PANEL, fill_opacity=0.95,
        ).move_to([-2.65, 0.0, 0])
        encoder_title = Text("ENCODER", font_size=21, weight=BOLD, color=CYAN)
        encoder_title.move_to(encoder_box.get_center() + UP * 0.42)
        encoder_detail = Text("LSTM recurrence\n(hidden and cell state)", font_size=18, color=WHITE, line_spacing=1.2)
        encoder_detail.move_to(encoder_box.get_center() + DOWN * 0.30)

        context_box = RoundedRectangle(
            width=1.85, height=1.55, corner_radius=0.16,
            stroke_color=PURPLE, stroke_width=2.2,
            fill_color=PURPLE, fill_opacity=0.13,
        ).move_to([0.15, 0.0, 0])
        context_title = Text("CONTEXT", font_size=16, weight=BOLD, color=PURPLE)
        context_title.move_to(context_box.get_center() + UP * 0.38)
        context_value = Text("v = h_T", font_size=25, weight=BOLD, color=WHITE)
        context_value.move_to(context_box.get_center() + DOWN * 0.12)

        decoder_box = RoundedRectangle(
            width=2.15, height=2.0, corner_radius=0.16,
            stroke_color=YELLOW, stroke_width=2.2,
            fill_color=PANEL, fill_opacity=0.95,
        ).move_to([2.85, 0.0, 0])
        decoder_title = Text("DECODER", font_size=21, weight=BOLD, color=YELLOW)
        decoder_title.move_to(decoder_box.get_center() + UP * 0.42)
        decoder_detail = Text("LSTM recurrence\nP(y_t | v, y_<t)", font_size=17, color=WHITE, line_spacing=1.2)
        decoder_detail.move_to(decoder_box.get_center() + DOWN * 0.30)

        target_title = Text("TARGET", font_size=17, weight=BOLD, color=GREEN)
        target_title.move_to([5.65, 1.35, 0])
        target = VGroup(
            token_card("J'aime", [5.65, 0.62, 0], GREEN, 1.35),
            token_card("le", [5.65, -0.12, 0], GREEN, 1.05),
            token_card("NLP", [5.65, -0.86, 0], GREEN, 1.15),
        )

        self.play(FadeIn(source_title), LaggedStart(*[FadeIn(x) for x in source], lag_ratio=0.12))
        self.play(FadeIn(encoder_box), FadeIn(encoder_title), FadeIn(encoder_detail))
        self.play(Create(arrow_between([-4.95, 0.0, 0], [-3.75, 0.0, 0], BLUE)))
        self.play(FadeIn(context_box), FadeIn(context_title), FadeIn(context_value))
        self.play(Create(arrow_between([-1.55, 0.0, 0], [-0.80, 0.0, 0], PURPLE)))
        self.play(FadeIn(decoder_box), FadeIn(decoder_title), FadeIn(decoder_detail))
        self.play(Create(arrow_between([1.10, 0.0, 0], [1.77, 0.0, 0], PURPLE)))
        self.play(Create(arrow_between([3.93, 0.0, 0], [4.85, 0.0, 0], GREEN)))
        self.play(FadeIn(target_title), LaggedStart(*[FadeIn(x) for x in target], lag_ratio=0.12))

        note1 = footer_note(
            "The source sentence is compressed into one fixed-dimensional representation before decoding.",
            y=-2.35,
            font_size=16,
        )
        note2 = footer_note(
            "The paper defines v from the final encoder hidden state; this notebook also passes the final cell state.",
            y=-2.95,
            font_size=13,
            color=MUTED,
        )
        self.play(FadeIn(note1), FadeIn(note2))
        self.wait(2)


# ---------------------------------------------------------------------------
# Scene 2: encoder unrolled through time with separate h and c channels
# ---------------------------------------------------------------------------
class EncoderScene(Scene):
    def construct(self):
        self.camera.background_color = BG
        heading(
            self,
            "1. Encoder LSTM",
            "The encoder reads the source sequence one token at a time",
        )

        words = ["I", "love", "machine", "learning"]
        xs = [-4.65, -1.55, 1.55, 4.65]
        tokens = VGroup(*[
            token_card(word, [x, 2.45, 0], BLUE, width=1.75 if len(word) > 6 else 1.45)
            for word, x in zip(words, xs)
        ])
        embedding_labels = VGroup(*[
            Text(f"e{i+1}", font_size=15, color=BLUE).move_to([x, 1.78, 0])
            for i, x in enumerate(xs)
        ])
        cells = VGroup(*[
            lstm_cell([x, 0.42, 0], f"t = {i + 1}", CYAN, width=1.52, height=0.98)
            for i, x in enumerate(xs)
        ])
        input_arrows = VGroup(*[
            arrow_between([x, 1.54, 0], [x, 0.95, 0], BLUE, 1.9)
            for x in xs
        ])

        recurrent_links = VGroup()
        for i in range(3):
            recurrent_links.add(
                state_links(xs[i] + 0.80, xs[i + 1] - 0.80, 0.42, 0.72)
            )

        legend = VGroup(
            VGroup(Line(LEFT * 0.24, RIGHT * 0.24, color=BLUE, stroke_width=3),
                   Text("hidden state  h", font_size=14, color=BLUE)).arrange(RIGHT, buff=0.10),
            VGroup(Line(LEFT * 0.24, RIGHT * 0.24, color=PURPLE, stroke_width=3),
                   Text("cell state  c", font_size=14, color=PURPLE)).arrange(RIGHT, buff=0.10),
        ).arrange(RIGHT, buff=0.5).move_to([0, -0.72, 0])

        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.12) for t in tokens], lag_ratio=0.10))
        self.play(FadeIn(embedding_labels), LaggedStart(*[Create(a) for a in input_arrows], lag_ratio=0.08))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.10) for c in cells], lag_ratio=0.12))

        for link in recurrent_links:
            self.play(Create(link[0]), FadeIn(link[2]), run_time=0.35)
            self.play(Create(link[1]), FadeIn(link[3]), run_time=0.35)

        self.play(FadeIn(legend))

        for token, cell in zip(tokens, cells):
            self.play(Indicate(token, color=YELLOW, scale_factor=1.05), run_time=0.35)
            self.play(Indicate(cell, color=CYAN, scale_factor=1.04), run_time=0.45)

        final_state_box = RoundedRectangle(
            width=4.35, height=0.90, corner_radius=0.14,
            stroke_color=PURPLE, stroke_width=2.2,
            fill_color=PURPLE, fill_opacity=0.13,
        ).move_to([2.35, -1.83, 0])
        final_line_1 = Text("Final hidden state:  h_4", font_size=20, color=WHITE)
        final_line_1.move_to(final_state_box.get_center() + UP * 0.14)
        final_line_2 = Text("Context vector:  v = h_4", font_size=16, color=MUTED)
        final_line_2.move_to(final_state_box.get_center() + DOWN * 0.22)
        self.play(Create(arrow_between([4.65, -0.12, 0], [3.65, -1.32, 0], PURPLE)))
        self.play(FadeIn(final_state_box), Write(final_line_1), FadeIn(final_line_2))

        formula = footer_note(
            "(h_t, c_t) = LSTM(e_t, h_(t-1), c_(t-1))",
            y=-2.88,
            font_size=18,
            color=CYAN,
        )
        note = footer_note(
            "The final hidden state summarizes the source sequence.",
            y=-3.42,
            font_size=15,
        )
        self.play(FadeIn(formula), FadeIn(note))
        self.wait(2)


# ---------------------------------------------------------------------------
# Scene 3: decoder input/output shift, recurrence and EOS
# ---------------------------------------------------------------------------
class DecoderScene(Scene):
    def construct(self):
        self.camera.background_color = BG
        heading(
            self,
            "2. Decoder LSTM",
            "The previous target token is the next decoder input",
        )

        xs = [-3.75, -1.25, 1.25, 3.75]
        decoder_inputs = ["<SOS>", "J'aime", "le", "NLP"]
        predictions = ["J'aime", "le", "NLP", "<EOS>"]

        input_cards = VGroup(*[
            token_card(word, [x, 2.20, 0], YELLOW, width=1.58, font_size=18)
            for word, x in zip(decoder_inputs, xs)
        ])

        cells = VGroup(*[
            lstm_cell([x, 0.42, 0], f"step {i + 1}", YELLOW, width=1.55, height=0.98)
            for i, x in enumerate(xs)
        ])
        input_arrows = VGroup(*[
            arrow_between([x, 1.88, 0], [x, 0.95, 0], YELLOW, 1.9)
            for x in xs
        ])
        recurrent_links = VGroup(*[
            state_links(xs[i] + 0.80, xs[i + 1] - 0.80, 0.42, 0.72)
            for i in range(3)
        ])

        output_label = Text("PREDICTED NEXT TOKEN", font_size=16, weight=BOLD, color=GREEN)
        output_label.move_to([0, -2.00, 0])
        output_cards = VGroup(*[
            token_card(word, [x, -1.35, 0], RED if word == "<EOS>" else GREEN,
                       width=1.58, font_size=18)
            for word, x in zip(predictions, xs)
        ])
        output_arrows = VGroup(*[
            arrow_between([x, -0.10, 0], [x, -1.02, 0], GREEN, 1.8)
            for x in xs
        ])

        # The project implementation carries both final encoder states into the decoder.
        init_box = RoundedRectangle(
            width=1.78, height=1.18, corner_radius=0.13,
            stroke_color=PURPLE, stroke_width=2.0,
            fill_color=PURPLE, fill_opacity=0.13,
        ).move_to([-5.95, 0.42, 0])
        init_text = Text("decoder\ninitial state\n(h_T, c_T)", font_size=15, color=WHITE, line_spacing=0.95)
        init_text.move_to(init_box.get_center())
        init_arrow = arrow_between([-5.05, 0.42, 0], [-4.57, 0.42, 0], PURPLE, 2.0)
        init_caption = Text("from encoder", font_size=13, color=PURPLE)
        init_caption.next_to(init_box, DOWN, buff=0.12)

        self.play(FadeIn(init_box), FadeIn(init_text), FadeIn(init_caption), Create(init_arrow))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in input_cards], lag_ratio=0.10))
        self.play(LaggedStart(*[Create(a) for a in input_arrows], lag_ratio=0.08))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cells], lag_ratio=0.10))

        for link in recurrent_links:
            self.play(Create(link[0]), FadeIn(link[2]), run_time=0.30)
            self.play(Create(link[1]), FadeIn(link[3]), run_time=0.30)

        self.play(FadeIn(output_label), LaggedStart(*[Create(a) for a in output_arrows], lag_ratio=0.08))
        for card in output_cards:
            self.play(FadeIn(card, shift=DOWN * 0.10), run_time=0.28)

        # The shifted rows make the inference-time feedback relation explicit:
        # output at step t appears as input at step t+1.
        relation = Text("The predicted token becomes the next input",
                        font_size=15, color=GREEN)
        relation.move_to([0, -2.48, 0])
        training_note = Text(
            "During training, the decoder receives the previous reference token.",
            font_size=12, color=MUTED,
        ).move_to([0, -3.02, 0])
        self.play(FadeIn(relation), FadeIn(training_note), Circumscribe(output_cards[-1], color=RED))
        note = footer_note(
            "Generation stops when the decoder produces EOS.",
            y=-3.58,
            font_size=11,
        )
        self.play(FadeIn(note))
        self.wait(2)


# ---------------------------------------------------------------------------
# Scene 4: source reversal as a time-lag illustration
# ---------------------------------------------------------------------------
class SourceReversalScene(Scene):
    def construct(self):
        self.camera.background_color = BG
        heading(
            self,
            "3. Reversing the source sequence",
            "The source is read in reverse; the target order is unchanged",
        )

        xs = [-5.25, -3.15, -1.05, 1.05, 3.15, 5.25]
        time_labels_top = VGroup(*[
            Text(f"t={i + 1}", font_size=13, color=MUTED).move_to([x, 1.78, 0])
            for i, x in enumerate(xs)
        ])
        normal_source = [token_card(t, [x, 1.15, 0], BLUE, 1.05, 0.55, 20)
                         for t, x in zip(["a", "b", "c"], xs[:3])]
        normal_target = [token_card(t, [x, 1.15, 0], GREEN, 1.05, 0.55, 20)
                         for t, x in zip(["α", "β", "γ"], xs[3:])]
        normal_title = Text("NORMAL SOURCE ORDER", font_size=17, weight=BOLD, color=BLUE)
        normal_title.move_to([0, 2.25, 0])
        normal_separator = DashedLine([0, 0.73, 0], [0, 1.52, 0], color=MUTED, dash_length=0.08)
        normal_summary = Text(
            "Illustrative dependency gaps:   a → α = 3     b → β = 3     c → γ = 3",
            font_size=16, color=WHITE,
        ).move_to([0, 0.30, 0])
        normal_min = Text("minimum gap = 3 time steps", font_size=14, color=BLUE)
        normal_min.move_to([0, -0.10, 0])

        time_labels_bottom = VGroup(*[
            Text(f"t={i + 1}", font_size=13, color=MUTED).move_to([x, -1.20, 0])
            for i, x in enumerate(xs)
        ])
        reversed_source = [token_card(t, [x, -1.83, 0], CYAN, 1.05, 0.55, 20)
                           for t, x in zip(["c", "b", "a"], xs[:3])]
        reversed_target = [token_card(t, [x, -1.83, 0], GREEN, 1.05, 0.55, 20)
                           for t, x in zip(["α", "β", "γ"], xs[3:])]
        reversed_title = Text("REVERSED SOURCE ORDER", font_size=17, weight=BOLD, color=CYAN)
        reversed_title.move_to([0, -0.78, 0])
        reversed_separator = DashedLine([0, -2.25, 0], [0, -1.48, 0], color=MUTED, dash_length=0.08)
        reversed_summary = Text(
            "Illustrative dependency gaps:   c → γ = 5     b → β = 3     a → α = 1",
            font_size=16, color=WHITE,
        ).move_to([0, -2.62, 0])
        reversed_min = Text("minimum gap = 1 time step", font_size=14, color=YELLOW)
        reversed_min.move_to([0, -2.98, 0])

        self.play(FadeIn(normal_title), FadeIn(time_labels_top))
        self.play(LaggedStart(*[FadeIn(x) for x in normal_source + normal_target], lag_ratio=0.08))
        self.play(Create(normal_separator), FadeIn(normal_summary), FadeIn(normal_min))
        self.play(FadeIn(reversed_title), FadeIn(time_labels_bottom))
        self.play(LaggedStart(*[FadeIn(x) for x in reversed_source + reversed_target], lag_ratio=0.08))
        self.play(Create(reversed_separator), FadeIn(reversed_summary), FadeIn(reversed_min))

        # Emphasize the key example: the first source token a is read last
        # after reversal, immediately before the decoder starts generating α.
        self.play(Indicate(reversed_source[2], color=YELLOW), Indicate(reversed_target[0], color=YELLOW))
        takeaway = Text(
            "In this toy example: average gap stays 3, while the minimum gap falls from 3 to 1.",
            font_size=15, color=YELLOW,
        ).move_to([0, -3.48, 0])
        self.play(FadeIn(takeaway))
        self.wait(2)


# ---------------------------------------------------------------------------
# Scene 5: measured training results (render after running the notebook)
# ---------------------------------------------------------------------------
class ExperimentResultsScene(Scene):
    def construct(self):
        self.camera.background_color = BG
        heading(self, "4. Experimental comparison", "Validation loss and translation quality")

        history_path = RESULTS_DIR / "training_history.csv"
        metrics_path = RESULTS_DIR / "metrics_summary.csv"
        history = read_csv_rows(history_path)
        metrics = read_csv_rows(metrics_path)

        if not history or not metrics:
            message = VGroup(
                Text("Run the notebook first.", font_size=27, color=YELLOW),
                Text("It exports training_history.csv and metrics_summary.csv to /results.", font_size=18, color=WHITE),
            ).arrange(DOWN, buff=0.28)
            message.move_to(ORIGIN)
            self.play(FadeIn(message))
            self.wait(3)
            return

        normal = sorted([r for r in history if r.get("condition") == "normal"], key=lambda r: int(r["epoch"]))
        reversed_rows = sorted([r for r in history if r.get("condition") == "reversed"], key=lambda r: int(r["epoch"]))
        if not normal or not reversed_rows:
            warning = Text("CSV is missing normal or reversed training history.", font_size=22, color=RED)
            self.play(FadeIn(warning))
            self.wait(2)
            return

        normal_y = [float(r["valid_loss"]) for r in normal]
        reversed_y = [float(r["valid_loss"]) for r in reversed_rows]
        epochs = [int(r["epoch"]) for r in normal]
        all_y = normal_y + reversed_y
        ymin = min(all_y)
        ymax = max(all_y)
        pad = max((ymax - ymin) * 0.18, 0.05)
        y0 = max(0.0, ymin - pad)
        y1 = ymax + pad
        x0, x1 = min(epochs), max(epochs)
        if x0 == x1:
            x1 = x0 + 1

        axes = Axes(
            x_range=[x0, x1, 1],
            y_range=[y0, y1, max((y1 - y0) / 4, 0.05)],
            x_length=8.2,
            y_length=3.7,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 2},
        ).move_to([-0.5, -0.15, 0])
        x_label = Text("Epoch", font_size=17, color=MUTED).next_to(axes.x_axis, DOWN, buff=0.28)
        y_label = Text("Validation cross-entropy", font_size=16, color=MUTED)
        y_label.rotate(PI / 2).next_to(axes.y_axis, LEFT, buff=0.35)
        self.play(Create(axes), FadeIn(x_label), FadeIn(y_label))

        def line_for(values, color):
            points = [axes.c2p(e, v) for e, v in zip(epochs, values)]
            line = VMobject(color=color, stroke_width=4)
            line.set_points_as_corners(points)
            dots = VGroup(*[Dot(p, radius=0.055, color=color) for p in points])
            return line, dots

        normal_line, normal_dots = line_for(normal_y, BLUE)
        reverse_line, reverse_dots = line_for(reversed_y, YELLOW)
        self.play(Create(normal_line), FadeIn(normal_dots), run_time=1.3)
        self.play(Create(reverse_line), FadeIn(reverse_dots), run_time=1.3)

        legend = VGroup(
            VGroup(Dot(color=BLUE), Text("Normal source", font_size=17, color=WHITE)).arrange(RIGHT, buff=0.12),
            VGroup(Dot(color=YELLOW), Text("Reversed source", font_size=17, color=WHITE)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).to_corner(UR, buff=0.45)
        self.play(FadeIn(legend))

        by_condition = {m.get("condition"): m for m in metrics}
        summary_lines = []
        for key, label in [("normal", "Normal"), ("reversed", "Reversed")]:
            row = by_condition.get(key)
            if row:
                summary_lines.append(
                    f"{label}: PPL {float(row['final_validation_ppl']):.2f}  |  BLEU {float(row['test_bleu']):.2f}"
                )
        summary = Text("\n".join(summary_lines), font_size=17, color=WHITE, line_spacing=1.25)
        summary.to_corner(DR, buff=0.42)
        self.play(FadeIn(summary))
        note = footer_note(
            "Results from the two training runs",
            y=-3.65,
        )
        self.play(FadeIn(note))
        self.wait(3)
