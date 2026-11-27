
from manim import *

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30

BG = "#101827"
BLUE = "#56B4E9"
GREEN = "#65C99A"
YELLOW = "#F2C96D"
WHITE = "#F4F5F7"
GRAY = "#AAB4C3"
RED = "#E98282"


class Seq2SeqArchitecture(Scene):

    def construct(self):
        self.camera.background_color = BG

        # ---------- Helpers ----------

        def make_card(title, description, color, width=2.15):
            card = RoundedRectangle(
                width=width,
                height=2.35,
                corner_radius=0.16,
                stroke_color=color,
                stroke_width=2.5,
                fill_color=color,
                fill_opacity=0.07,
            )

            heading = Text(
                title,
                font="Arial",
                font_size=23,
                weight=BOLD,
                color=color,
            )

            heading.scale_to_fit_width(width - 0.25)

            body = Text(
                description,
                font="Arial",
                font_size=18,
                color=WHITE,
                line_spacing=0.45,
            )

            body.scale_to_fit_width(width - 0.30)

            content = VGroup(heading, body).arrange(
                DOWN, buff=0.32
            )

            content.move_to(card.get_center())

            return VGroup(card, content)

        def make_arrow(start, end, color):
            return Arrow(
                start,
                end,
                buff=0.10,
                color=color,
                stroke_width=3,
                max_tip_length_to_length_ratio=0.2,
            )

        # ---------- Title ----------

        title = Text(
            "Sequence-to-Sequence Learning",
            font="Arial",
            font_size=42,
            weight=BOLD,
            color=WHITE,
        )

        title.move_to(UP * 3.15)

        subtitle = Text(
            "LSTM Encoder–Decoder Architecture",
            font="Arial",
            font_size=23,
            color=GRAY,
        )

        subtitle.next_to(title, DOWN, buff=0.18)

        # ---------- Five components ----------

        positions = [
            LEFT * 5.45,
            LEFT * 2.75,
            ORIGIN,
            RIGHT * 2.75,
            RIGHT * 5.45,
        ]

        source = make_card(
            "SOURCE",
            "I · love\nmachine · learning",
            BLUE,
            2.15,
        ).move_to(positions[0])

        encoder = make_card(
            "ENCODER",
            "LSTM\n2 layers\nHidden size: 512",
            BLUE,
            2.15,
        ).move_to(positions[1])

        context = make_card(
            "CONTEXT",
            "Layer 1: (h1, c1)\nLayer 2: (h2, c2)\nFixed-length states",
            GREEN,
            2.15,
        ).move_to(positions[2])

        decoder = make_card(
            "DECODER",
            "LSTM\n2 layers\nAutoregressive",
            BLUE,
            2.15,
        ).move_to(positions[3])

        target = make_card(
            "TARGET",
            "J'aime\nl'apprentissage\nautomatique",
            YELLOW,
            2.15,
        ).move_to(positions[4])

        # ---------- Arrows ----------

        arrows = VGroup(
            make_arrow(
                source.get_right(),
                encoder.get_left(),
                BLUE,
            ),
            make_arrow(
                encoder.get_right(),
                context.get_left(),
                GREEN,
            ),
            make_arrow(
                context.get_right(),
                decoder.get_left(),
                GREEN,
            ),
            make_arrow(
                decoder.get_right(),
                target.get_left(),
                YELLOW,
            ),
        )

        # ---------- Bottom explanation ----------

        separator = Line(
            LEFT * 6.2 + DOWN * 1.85,
            RIGHT * 6.2 + DOWN * 1.85,
            color=GRAY,
            stroke_opacity=0.35,
        )

        no_attention = Text(
            "NO ATTENTION MECHANISM",
            font="Arial",
            font_size=23,
            weight=BOLD,
            color=RED,
        )

        no_attention.move_to(DOWN * 2.35)

        explanation = Text(
            "Final hidden and cell states from both encoder layers initialize the decoder.",
            font="Arial",
            font_size=18,
            color=GRAY,
        )

        explanation.scale_to_fit_width(11.5)
        explanation.next_to(no_attention, DOWN, buff=0.22)

        
        # ---------- ANIMATION SEQUENCE ----------

        # 1. Title
        self.play(
            FadeIn(title, shift=DOWN * 0.2),
            FadeIn(subtitle),
            run_time=1.2,
        )

        self.wait(0.5)

        # 2. Source
        self.play(
            FadeIn(source, shift=RIGHT * 0.3),
            run_time=1,
        )

        self.wait(0.5)

        self.play(
            Indicate(source, color=BLUE, scale_factor=1.04),
            run_time=0.8,
        )

        # 3. Encoder
        self.play(
            Create(arrows[0]),
            FadeIn(encoder, shift=RIGHT * 0.2),
            run_time=1.2,
        )

        self.wait(0.4)

        self.play(
            Indicate(encoder[1][1], color=BLUE),
            run_time=0.8,
        )

        # 4. Context states
        self.play(
            Create(arrows[1]),
            FadeIn(context, shift=RIGHT * 0.2),
            run_time=1.2,
        )

        self.wait(0.4)

        self.play(
            Indicate(context[1], color=GREEN),
            run_time=1,
        )

        # 5. Decoder
        self.play(
            Create(arrows[2]),
            FadeIn(decoder, shift=RIGHT * 0.2),
            run_time=1.2,
        )

        self.wait(0.4)

        self.play(
            Indicate(decoder[1][1], color=BLUE),
            run_time=0.8,
        )

        # 6. Target sequence
        self.play(
            Create(arrows[3]),
            FadeIn(target, shift=RIGHT * 0.2),
            run_time=1,
        )

        self.wait(0.5)

        self.play(
            Indicate(target[1][1], color=YELLOW),
            run_time=1,
        )

        # 7. Complete architecture
        self.play(
            Create(separator),
            FadeIn(no_attention),
            FadeIn(explanation),
            run_time=1.2,
        )

        self.wait(3)
