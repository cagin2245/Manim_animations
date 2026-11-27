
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

RED = "#EF7777"
BLUE = "#56B4E9"
PURPLE = "#B58AE8"
YELLOW = "#F2C96D"
GREEN = "#65C99A"


class LSTMCellMechanism(Scene):

    def construct(self):

        self.camera.background_color = BG

        # -------------------------------------------------
        # HELPERS
        # -------------------------------------------------

        def gate_card(title, equation, color):

            box = RoundedRectangle(
                width=2.85,
                height=1.65,
                corner_radius=0.14,
                stroke_color=color,
                stroke_width=2.5,
                fill_color=color,
                fill_opacity=0.08,
            )

            heading = Text(
                title,
                font="Arial",
                font_size=21,
                weight=BOLD,
                color=color,
            )

            heading.scale_to_fit_width(2.55)

            formula = MathTex(
                equation,
                font_size=27,
                color=WHITE,
            )

            formula.scale_to_fit_width(2.55)

            content = VGroup(
                heading,
                formula,
            ).arrange(
                DOWN,
                buff=0.32,
            )

            content.move_to(box.get_center())

            return VGroup(box, content)

        # -------------------------------------------------
        # TITLE
        # -------------------------------------------------

        title = Text(
            "Inside the LSTM Cell",
            font="Arial",
            font_size=42,
            weight=BOLD,
            color=WHITE,
        ).move_to(UP * 3.45)

        subtitle = Text(
            "Gating Mechanisms and State Updates",
            font="Arial",
            font_size=22,
            color=GRAY,
        ).next_to(title, DOWN, buff=0.15)

        self.play(
            FadeIn(title, shift=DOWN * 0.2),
            FadeIn(subtitle),
            run_time=1.2,
        )

        # -------------------------------------------------
        # INPUT VECTOR
        # -------------------------------------------------

        input_label = Text(
            "Previous hidden state + current input",
            font="Arial",
            font_size=19,
            color=GRAY,
        ).move_to(UP * 2.15)

        input_formula = MathTex(
            r"z_t=[h_{t-1},x_t]",
            font_size=34,
            color=BLUE,
        ).next_to(input_label, DOWN, buff=0.12)

        self.play(
            FadeIn(input_label),
            Write(input_formula),
        )

        self.wait(0.5)

        # -------------------------------------------------
        # FOUR GATES
        # -------------------------------------------------

        forget_gate = gate_card(
            "FORGET GATE",
            r"f_t=\sigma(W_fz_t+b_f)",
            RED,
        )

        input_gate = gate_card(
            "INPUT GATE",
            r"i_t=\sigma(W_iz_t+b_i)",
            BLUE,
        )

        candidate_gate = gate_card(
            "CANDIDATE",
            r"\tilde c_t=\tanh(W_cz_t+b_c)",
            PURPLE,
        )

        output_gate = gate_card(
            "OUTPUT GATE",
            r"o_t=\sigma(W_oz_t+b_o)",
            YELLOW,
        )

        gates = VGroup(
            forget_gate,
            input_gate,
            candidate_gate,
            output_gate,
        )

        gates.arrange(
            RIGHT,
            buff=0.22,
        )

        gates.move_to(DOWN * 0.05)

        # -------------------------------------------------
        # GATE ANIMATIONS
        # -------------------------------------------------

        gate_descriptions = [
            ("What should we forget?", RED),
            ("What new information should enter?", BLUE),
            ("What candidate information is created?", PURPLE),
            ("What information should be exposed?", YELLOW),
        ]

        for gate, (description, color) in zip(
            gates,
            gate_descriptions,
        ):

            description_text = Text(
                description,
                font="Arial",
                font_size=18,
                color=color,
            ).move_to(DOWN * 1.35)

            self.play(
                FadeIn(gate, shift=UP * 0.2),
                FadeIn(description_text),
                run_time=0.8,
            )

            self.play(
                Indicate(
                    gate,
                    color=color,
                    scale_factor=1.04,
                ),
                run_time=0.65,
            )

            self.play(
                FadeOut(description_text),
                run_time=0.25,
            )

        self.wait(0.5)

        # -------------------------------------------------
        # CELL STATE UPDATE
        # -------------------------------------------------

        separator = Line(
            LEFT * 6.1 + DOWN * 1.35,
            RIGHT * 6.1 + DOWN * 1.35,
            color=GRAY,
            stroke_opacity=0.4,
        )

        cell_label = Text(
            "CELL STATE UPDATE",
            font="Arial",
            font_size=22,
            weight=BOLD,
            color=GREEN,
        ).move_to(DOWN * 1.75)

        cell_equation = MathTex(
            r"c_t=f_t\odot c_{t-1}"
            r"+i_t\odot\tilde c_t",
            font_size=39,
            color=WHITE,
        ).move_to(DOWN * 2.45)


        hadamard_note = Text(
            "⊙  Element-wise multiplication",
            font="Arial",
            font_size=17,
            color=GRAY,
        ).next_to(cell_equation, DOWN, buff=0.12)

        self.play(FadeIn(hadamard_note))

        
        self.play(
            Create(separator),
            FadeIn(cell_label),
        )

        self.play(
            Write(cell_equation),
            run_time=1.5,
        )

        self.play(
            Indicate(
                cell_equation,
                color=GREEN,
                scale_factor=1.05,
            ),
        )

        self.wait(0.5)

        # -------------------------------------------------
        # HIDDEN STATE
        # -------------------------------------------------

        hidden_label = Text(
            "HIDDEN STATE",
            font="Arial",
            font_size=21,
            weight=BOLD,
            color=YELLOW,
        ).move_to(DOWN * 3.25)

        hidden_equation = MathTex(
            r"h_t=o_t\odot\tanh(c_t)",
            font_size=35,
            color=YELLOW,
        ).next_to(hidden_label, RIGHT, buff=0.35)

        self.play(
            FadeIn(hidden_label),
            Write(hidden_equation),
            run_time=1.2,
        )

        self.wait(1.5)

        # -------------------------------------------------
        # FINAL EMPHASIS
        # -------------------------------------------------

        takeaway = Text(
            "The cell state carries information across time steps.",
            font="Arial",
            font_size=21,
            color=GREEN,
        ).to_edge(DOWN, buff=0.18)

        self.play(
            FadeIn(takeaway),
        )

        self.wait(3)
