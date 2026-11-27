
from manim import *

# ---------------------------------------------------------
# RENDER CONFIGURATION
# ---------------------------------------------------------

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30

BG = "#101827"
WHITE = "#F4F5F7"
GRAY = "#AAB4C3"

BLUE = "#56B4E9"
RED = "#EF7777"
GREEN = "#65C99A"
YELLOW = "#F2C96D"


class RNNvsLSTM(Scene):

    def construct(self):

        self.camera.background_color = BG

        # -------------------------------------------------
        # HELPERS
        # -------------------------------------------------

        def state_node(label, color):
            circle = Circle(
                radius=0.34,
                stroke_color=color,
                stroke_width=2.5,
                fill_color=color,
                fill_opacity=0.12,
            )

            text = MathTex(
                label,
                font_size=25,
                color=WHITE,
            )

            text.move_to(circle.get_center())

            return VGroup(circle, text)

        def state_chain(labels, color, y_position):
            nodes = VGroup(
                *[
                    state_node(label, color)
                    for label in labels
                ]
            )

            nodes.arrange(RIGHT, buff=0.65)
            nodes.move_to(y_position)

            arrows = VGroup()

            for first, second in zip(
                nodes[:-1], nodes[1:]
            ):
                arrow = Arrow(
                    first.get_right(),
                    second.get_left(),
                    buff=0.08,
                    color=color,
                    stroke_width=2.5,
                    max_tip_length_to_length_ratio=0.2,
                )
                arrows.add(arrow)

            return nodes, arrows

        # -------------------------------------------------
        # TITLE
        # -------------------------------------------------

        title = Text(
            "Why LSTM Instead of Vanilla RNN?",
            font="Arial",
            font_size=40,
            weight=BOLD,
            color=WHITE,
        ).move_to(UP * 3.45)

        subtitle = Text(
            "The Vanishing Gradient Problem and Long-Term Dependencies",
            font="Arial",
            font_size=21,
            color=GRAY,
        ).next_to(title, DOWN, buff=0.15)

        self.play(
            FadeIn(title, shift=DOWN * 0.2),
            FadeIn(subtitle),
            run_time=1.2,
        )

        # -------------------------------------------------
        # TWO PANELS
        # -------------------------------------------------

        left_panel = RoundedRectangle(
            width=6.1,
            height=4.65,
            corner_radius=0.16,
            stroke_color=RED,
            stroke_width=2.5,
            fill_color=RED,
            fill_opacity=0.055,
        ).move_to(LEFT * 3.25 + DOWN * 0.05)

        right_panel = RoundedRectangle(
            width=6.1,
            height=4.65,
            corner_radius=0.16,
            stroke_color=GREEN,
            stroke_width=2.5,
            fill_color=GREEN,
            fill_opacity=0.055,
        ).move_to(RIGHT * 3.25 + DOWN * 0.05)

        left_heading = Text(
            "VANILLA RNN",
            font="Arial",
            font_size=25,
            weight=BOLD,
            color=RED,
        ).next_to(left_panel, UP, buff=0.18)

        right_heading = Text(
            "LSTM",
            font="Arial",
            font_size=25,
            weight=BOLD,
            color=GREEN,
        ).next_to(right_panel, UP, buff=0.18)

        self.play(
            FadeIn(left_panel),
            FadeIn(right_panel),
            FadeIn(left_heading),
            FadeIn(right_heading),
        )

        # -------------------------------------------------
        # RNN STATE CHAIN
        # -------------------------------------------------

        rnn_nodes, rnn_arrows = state_chain(
            ["h_1", "h_2", "h_3", "h_T"],
            RED,
            LEFT * 3.25 + UP * 0.65,
        )

        rnn_label = Text(
            "Repeated hidden-state transformations",
            font="Arial",
            font_size=17,
            color=GRAY,
        ).move_to(LEFT * 3.25 + UP * 1.35)

        self.play(
            FadeIn(rnn_label),
            LaggedStart(
                *[
                    FadeIn(node, shift=UP * 0.15)
                    for node in rnn_nodes
                ],
                lag_ratio=0.2,
            ),
        )

        self.play(
            LaggedStart(
                *[
                    Create(arrow)
                    for arrow in rnn_arrows
                ],
                lag_ratio=0.25,
            ),
        )

        # Highlight repeated transformations
        for node in rnn_nodes:
            self.play(
                Indicate(node, color=RED),
                run_time=0.4,
            )

        # -------------------------------------------------
        # LSTM CELL STATE CHAIN
        # -------------------------------------------------

        lstm_nodes, lstm_arrows = state_chain(
            ["c_1", "c_2", "c_3", "c_T"],
            GREEN,
            RIGHT * 3.25 + UP * 0.65,
        )

        lstm_label = Text(
            "Gate-controlled cell-state pathway",
            font="Arial",
            font_size=17,
            color=GRAY,
        ).move_to(RIGHT * 3.25 + UP * 1.35)

        self.play(
            FadeIn(lstm_label),
            LaggedStart(
                *[
                    FadeIn(node, shift=UP * 0.15)
                    for node in lstm_nodes
                ],
                lag_ratio=0.2,
            ),
        )

        self.play(
            LaggedStart(
                *[
                    Create(arrow)
                    for arrow in lstm_arrows
                ],
                lag_ratio=0.25,
            ),
        )

        for node in lstm_nodes:
            self.play(
                Indicate(node, color=GREEN),
                run_time=0.4,
            )

        # -------------------------------------------------
        # RNN EQUATION
        # -------------------------------------------------

        rnn_equation = MathTex(
            r"h_t=\tanh(W_hh_{t-1}+W_xx_t+b)",
            font_size=27,
            color=WHITE,
        )

        rnn_equation.scale_to_fit_width(5.5)
        rnn_equation.move_to(LEFT * 3.25 + DOWN * 0.8)

        rnn_note = Text(
            "Repeated transformations can cause gradients to vanish.",
            font="Arial",
            font_size=15,
            color=RED,
        )

        rnn_note.scale_to_fit_width(5.5)
        rnn_note.next_to(rnn_equation, DOWN, buff=0.25)

        self.play(
            Write(rnn_equation),
            FadeIn(rnn_note),
            run_time=1.4,
        )

        self.wait(0.5)

       
        # -------------------------------------------------
        # LSTM EQUATION
        # -------------------------------------------------

        lstm_equation = MathTex(
            r"c_t=f_t\odot c_{t-1}"
            r"+i_t\odot\tilde c_t",
            font_size=27,
            color=WHITE,
        )

        lstm_equation.scale_to_fit_width(4.85)

        lstm_equation.move_to(
            RIGHT * 3.25 + DOWN * 0.65
        )

        self.play(
            Write(lstm_equation),
            run_time=1.4,
        )

        # Direct cell-state gradient pathway
        lstm_gradient = MathTex(
            r"\frac{\partial c_t}{\partial c_{t-k}}"
            r"\approx f_t f_{t-1}\cdots f_{t-k+1}",
            font_size=21,
            color=GREEN,
        )

        lstm_gradient.scale_to_fit_width(4.75)

        lstm_gradient.move_to(
            RIGHT * 3.25 + DOWN * 1.45
        )


        gradient_note = Text(
            "Direct cell-state path (gate values held fixed)",
            font="Arial",
            font_size=13,
            color=GRAY,
        )

        gradient_note.scale_to_fit_width(4.7)

        gradient_note.next_to(
            lstm_gradient,
            DOWN,
            buff=0.12
        )

        self.play(FadeIn(gradient_note))


        self.play(
            Write(lstm_gradient),
            run_time=1.4,
        )

        self.play(
            Indicate(lstm_equation, color=GREEN),
            Indicate(lstm_gradient, color=GREEN),
        )

        self.wait(0.8)


        # -------------------------------------------------
        # FINAL TAKEAWAY
        # -------------------------------------------------

        takeaway = Text(
            "LSTM facilitates the learning of long-term dependencies.",
            font="Arial",
            font_size=23,
            weight=BOLD,
            color=YELLOW,
        )

        takeaway.scale_to_fit_width(12.0)
        takeaway.to_edge(DOWN, buff=0.18)

        self.play(
            FadeIn(takeaway, shift=UP * 0.15),
            run_time=1,
        )

        self.wait(3)
