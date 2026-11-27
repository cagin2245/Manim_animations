
from manim import *

# ---------------------------------------------------------
# CONFIGURATION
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


class SourceSequenceReversal(Scene):

    def construct(self):

        self.camera.background_color = BG

        # -------------------------------------------------
        # HELPERS
        # -------------------------------------------------

        def make_token(label, color, width=0.95):

            box = RoundedRectangle(
                width=width,
                height=0.58,
                corner_radius=0.10,
                stroke_color=color,
                stroke_width=2,
                fill_color=color,
                fill_opacity=0.10,
            )

            text = MathTex(
                label,
                font_size=29,
                color=WHITE,
            )

            text.move_to(box.get_center())

            return VGroup(box, text)

        def make_panel(y, color, title):

            panel = RoundedRectangle(
                width=12.65,
                height=2.15,
                corner_radius=0.16,
                stroke_color=color,
                stroke_width=2,
                fill_color=color,
                fill_opacity=0.035,
            )

            panel.move_to(UP * y)

            heading = Text(
                title,
                font="Arial",
                font_size=21,
                weight=BOLD,
                color=color,
            )

            heading.move_to(
                panel.get_left()
                + RIGHT * 1.05
                + UP * 0.82
            )

            return panel, heading

        # -------------------------------------------------
        # TITLE
        # -------------------------------------------------

        title = Text(
            "Source Sequence Reversal",
            font="Arial",
            font_size=42,
            weight=BOLD,
            color=WHITE,
        )

        title.move_to(UP * 3.35)

        subtitle = Text(
            "Original vs. Reversed Source Order",
            font="Arial",
            font_size=22,
            color=GRAY,
        )

        subtitle.next_to(title, DOWN, buff=0.15)

        self.play(
            FadeIn(title, shift=DOWN * 0.2),
            FadeIn(subtitle),
            run_time=1.2,
        )

        self.wait(0.5)

        # -------------------------------------------------
        # TIMELINE POSITIONS
        # -------------------------------------------------

        x_positions = [
            -5.35,
            -3.85,
            -2.35,
            -0.85,
            0.85,
            2.35,
            3.85,
            5.35,
        ]

        # -------------------------------------------------
        # ORIGINAL PANEL
        # -------------------------------------------------

        original_panel, original_heading = make_panel(
            1.15,
            RED,
            "ORIGINAL",
        )

        self.play(
            FadeIn(original_panel),
            FadeIn(original_heading),
        )

        original_encoder_label = Text(
            "ENCODER",
            font="Arial",
            font_size=16,
            color=BLUE,
            weight=BOLD,
        )

        original_decoder_label = Text(
            "DECODER",
            font="Arial",
            font_size=16,
            color=YELLOW,
            weight=BOLD,
        )

        original_encoder_label.move_to(
            LEFT * 3.1 + UP * 1.65
        )

        original_decoder_label.move_to(
            RIGHT * 3.1 + UP * 1.65
        )

        self.play(
            FadeIn(original_encoder_label),
            FadeIn(original_decoder_label),
        )

        # Source: x1, x2, x3, x4
        original_source = VGroup(
            *[
                make_token(
                    rf"x_{i}",
                    RED,
                )
                for i in range(1, 5)
            ]
        )

        for token, x in zip(
            original_source,
            x_positions[:4],
        ):
            token.move_to(
                RIGHT * x + UP * 1.05
            )

        # Target: y1, y2, y3, y4
        original_target = VGroup(
            *[
                make_token(
                    rf"y_{i}",
                    YELLOW,
                )
                for i in range(1, 5)
            ]
        )

        for token, x in zip(
            original_target,
            x_positions[4:],
        ):
            token.move_to(
                RIGHT * x + UP * 1.05
            )

        self.play(
            LaggedStart(
                *[
                    FadeIn(token, shift=UP * 0.15)
                    for token in original_source
                ],
                lag_ratio=0.15,
            ),
            run_time=1.2,
        )

        self.play(
            LaggedStart(
                *[
                    FadeIn(token, shift=UP * 0.15)
                    for token in original_target
                ],
                lag_ratio=0.15,
            ),
            run_time=1.2,
        )

        # Divider between encoder and decoder
        divider_original = DashedLine(
            UP * 0.25,
            UP * 2.05,
            color=GRAY,
            stroke_opacity=0.65,
        )

        self.play(Create(divider_original))

        # Highlight first source token
        self.play(
            Indicate(
                original_source[0],
                color=RED,
                scale_factor=1.12,
            )
        )

        # Long dependency path: x1 -> y1
        original_dependency = CurvedArrow(
            original_source[0].get_bottom(),
            original_target[0].get_bottom(),
            angle=-PI / 2.2,
            color=RED,
            stroke_width=3,
            tip_length=0.18,
        )

        original_path_label = Text(
            "LONGER TEMPORAL DISTANCE",
            font="Arial",
            font_size=15,
            weight=BOLD,
            color=RED,
        )

        original_path_label.move_to(
            DOWN * 0.02
        )

        self.play(
            Create(original_dependency),
            FadeIn(original_path_label),
            run_time=1.5,
        )

        self.wait(1)

        # -------------------------------------------------
        # REVERSED PANEL
        # -------------------------------------------------

        reversed_panel, reversed_heading = make_panel(
            -1.25,
            GREEN,
            "REVERSED",
        )

        self.play(
            FadeIn(reversed_panel),
            FadeIn(reversed_heading),
        )

        reversed_encoder_label = Text(
            "ENCODER",
            font="Arial",
            font_size=16,
            color=BLUE,
            weight=BOLD,
        )

        reversed_decoder_label = Text(
            "DECODER",
            font="Arial",
            font_size=16,
            color=YELLOW,
            weight=BOLD,
        )

        reversed_encoder_label.move_to(
            LEFT * 3.1 + DOWN * 0.75
        )

        reversed_decoder_label.move_to(
            RIGHT * 3.1 + DOWN * 0.75
        )

        self.play(
            FadeIn(reversed_encoder_label),
            FadeIn(reversed_decoder_label),
        )

        # Source: x4, x3, x2, x1
        reversed_source = VGroup(
            *[
                make_token(
                    rf"x_{i}",
                    GREEN,
                )
                for i in range(4, 0, -1)
            ]
        )

        for token, x in zip(
            reversed_source,
            x_positions[:4],
        ):
            token.move_to(
                RIGHT * x + DOWN * 1.35
            )

        # Target remains unchanged
        reversed_target = VGroup(
            *[
                make_token(
                    rf"y_{i}",
                    YELLOW,
                )
                for i in range(1, 5)
            ]
        )

        for token, x in zip(
            reversed_target,
            x_positions[4:],
        ):
            token.move_to(
                RIGHT * x + DOWN * 1.35
            )

        self.play(
            LaggedStart(
                *[
                    FadeIn(token, shift=UP * 0.15)
                    for token in reversed_source
                ],
                lag_ratio=0.15,
            ),
            run_time=1.2,
        )

        self.play(
            LaggedStart(
                *[
                    FadeIn(token, shift=UP * 0.15)
                    for token in reversed_target
                ],
                lag_ratio=0.15,
            ),
            run_time=1.2,
        )

        divider_reversed = DashedLine(
            DOWN * 2.15,
            DOWN * 0.35,
            color=GRAY,
            stroke_opacity=0.65,
        )

        self.play(Create(divider_reversed))

        # x1 is now the last encoder token
        self.play(
            Indicate(
                reversed_source[3],
                color=GREEN,
                scale_factor=1.12,
            )
        )

        # Short dependency path: x1 -> y1
        reversed_dependency = CurvedArrow(
            reversed_source[3].get_bottom(),
            reversed_target[0].get_bottom(),
            angle=-PI / 2.2,
            color=GREEN,
            stroke_width=3,
            tip_length=0.18,
        )

        reversed_path_label = Text(
            "SHORTER TEMPORAL DISTANCE",
            font="Arial",
            font_size=15,
            weight=BOLD,
            color=GREEN,
        )

        reversed_path_label.move_to(
            DOWN * 2.55
        )

        self.play(
            Create(reversed_dependency),
            FadeIn(reversed_path_label),
            run_time=1.5,
        )

        self.wait(1)

        # -------------------------------------------------
        # FINAL EXPLANATION
        # -------------------------------------------------

        takeaway = Text(
            "Reversal brings early source words closer to early target words.",
            font="Arial",
            font_size=22,
            weight=BOLD,
            color=WHITE,
        )

        takeaway.scale_to_fit_width(12.2)

        takeaway.to_edge(DOWN, buff=0.20)

        self.play(
            FadeIn(takeaway, shift=UP * 0.15),
            run_time=1.2,
        )

        self.wait(3)
